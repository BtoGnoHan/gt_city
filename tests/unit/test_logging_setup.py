"""Tests for core.logging_setup."""

from __future__ import annotations

import logging
from pathlib import Path

import pytest

from gt_city.core.logging_setup import LOG_FILE_NAME, configure_logging


def test_creates_log_file_and_writes_messages(tmp_path: Path) -> None:
    log_file = configure_logging("DEBUG", tmp_path / "logs")
    logging.getLogger("gt_city.test").info("hello log")
    for handler in logging.getLogger().handlers:
        handler.flush()

    assert log_file == tmp_path / "logs" / LOG_FILE_NAME
    assert log_file.exists()
    assert "hello log" in log_file.read_text(encoding="utf-8")
    configure_logging("WARNING", None)  # release the file handle


def test_console_only_returns_none() -> None:
    assert configure_logging("info", None) is None


def test_invalid_level_raises() -> None:
    with pytest.raises(ValueError, match="Invalid log level"):
        configure_logging("LOUD", None)
