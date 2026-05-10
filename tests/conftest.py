"""Shared pytest fixtures."""

from __future__ import annotations

import pytest

from src.config import Config


@pytest.fixture()
def valid_config() -> Config:
    """A Config instance with a placeholder test API key."""
    return Config(api_key="sk-ant-test-0000000000000000000000000000000000")
