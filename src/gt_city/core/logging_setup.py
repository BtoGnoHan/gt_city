"""Logging configuration for gt_city: console output plus a rotating log file."""

from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import Final

LOG_FORMAT: Final = "%(asctime)s %(levelname)-8s %(name)s: %(message)s"
LOG_FILE_NAME: Final = "gt_city.log"
MAX_LOG_BYTES: Final = 1_000_000
LOG_BACKUP_COUNT: Final = 3
VALID_LEVELS: Final = ("DEBUG", "INFO", "WARNING", "ERROR")


def configure_logging(level: str = "INFO", log_dir: Path | None = None) -> Path | None:
    """Configure the root logger. Returns the log file path, or None if console-only.

    Safe to call more than once: existing root handlers are replaced.
    """
    level_name = level.upper()
    if level_name not in VALID_LEVELS:
        raise ValueError(f"Invalid log level {level!r}; expected one of {VALID_LEVELS}")

    handlers: list[logging.Handler] = [logging.StreamHandler()]
    log_file: Path | None = None
    if log_dir is not None:
        log_dir.mkdir(parents=True, exist_ok=True)
        log_file = log_dir / LOG_FILE_NAME
        handlers.append(
            RotatingFileHandler(
                log_file,
                maxBytes=MAX_LOG_BYTES,
                backupCount=LOG_BACKUP_COUNT,
                encoding="utf-8",
            )
        )

    logging.basicConfig(level=level_name, format=LOG_FORMAT, handlers=handlers, force=True)
    return log_file
