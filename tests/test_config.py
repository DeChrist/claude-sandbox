"""Tests for src.config."""

from __future__ import annotations

import pytest

from src.config import Config


def test_valid_config_accepts_key() -> None:
    config = Config(api_key="sk-ant-test-1234567890")
    assert config.api_key == "sk-ant-test-1234567890"


def test_default_model_is_set() -> None:
    config = Config(api_key="sk-ant-test-1234567890")
    assert config.model == "claude-3-5-sonnet-20241022"


def test_default_max_tokens() -> None:
    config = Config(api_key="sk-ant-test-1234567890")
    assert config.max_tokens == 1024


def test_model_can_be_overridden() -> None:
    config = Config(api_key="sk-ant-test", model="claude-3-haiku-20240307")
    assert config.model == "claude-3-haiku-20240307"


def test_empty_api_key_raises() -> None:
    with pytest.raises(Exception, match="ANTHROPIC_API_KEY"):
        Config(api_key="")


def test_max_tokens_lower_bound() -> None:
    with pytest.raises(Exception):
        Config(api_key="sk-ant-test", max_tokens=0)


def test_max_tokens_upper_bound() -> None:
    with pytest.raises(Exception):
        Config(api_key="sk-ant-test", max_tokens=9999)
