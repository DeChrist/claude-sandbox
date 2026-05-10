"""Tests for src.utils retry_with_backoff decorator."""

from __future__ import annotations

import pytest

from src.utils import retry_with_backoff


class _TransientError(Exception):
    pass


def test_succeeds_on_first_attempt() -> None:
    calls: list[int] = []

    @retry_with_backoff(max_retries=3, base_delay=0)
    def func() -> str:
        calls.append(1)
        return "ok"

    assert func() == "ok"
    assert len(calls) == 1


def test_retries_then_succeeds() -> None:
    call_count = 0

    @retry_with_backoff(max_retries=3, base_delay=0, retryable_exceptions=(_TransientError,))
    def flaky() -> str:
        nonlocal call_count
        call_count += 1
        if call_count < 3:
            raise _TransientError("transient")
        return "recovered"

    assert flaky() == "recovered"
    assert call_count == 3


def test_raises_after_exhausting_retries() -> None:
    @retry_with_backoff(max_retries=2, base_delay=0, retryable_exceptions=(_TransientError,))
    def always_fails() -> None:
        raise _TransientError("always")

    with pytest.raises(RuntimeError, match="always_fails"):
        always_fails()


def test_non_retryable_exception_propagates_immediately() -> None:
    call_count = 0

    @retry_with_backoff(max_retries=5, base_delay=0, retryable_exceptions=(_TransientError,))
    def raises_value_error() -> None:
        nonlocal call_count
        call_count += 1
        raise ValueError("non-retryable")

    with pytest.raises(ValueError, match="non-retryable"):
        raises_value_error()

    assert call_count == 1  # must NOT retry non-retryable exceptions
