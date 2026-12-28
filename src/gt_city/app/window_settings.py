"""Validated window settings and their conversion to Panda3D PRC config lines.

Pure Python: no Panda3D import, so it is testable headless.
Values become configurable from YAML in Step 2.3.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Final

PrcLines = list[str]

MIN_WIDTH: Final = 320
MIN_HEIGHT: Final = 240


def _prc_bool(value: bool) -> str:
    return "#t" if value else "#f"


@dataclass(frozen=True)
class WindowSettings:
    """Settings applied before the Panda3D window opens."""

    title: str = "gt_city"
    width: int = 1280
    height: int = 720
    fullscreen: bool = False
    vsync: bool = True

    def __post_init__(self) -> None:
        if not self.title.strip():
            raise ValueError("Window title must not be empty")
        if self.width < MIN_WIDTH or self.height < MIN_HEIGHT:
            raise ValueError(
                f"Window size {self.width}x{self.height} is below the minimum "
                f"{MIN_WIDTH}x{MIN_HEIGHT}"
            )

    def to_prc_lines(self) -> PrcLines:
        """Return Panda3D config lines for these settings."""
        return [
            f"window-title {self.title}",
            f"win-size {self.width} {self.height}",
            f"fullscreen {_prc_bool(self.fullscreen)}",
            f"sync-video {_prc_bool(self.vsync)}",
        ]

    def describe(self) -> str:
        """Short human-readable summary for logs."""
        return (
            f"{self.width}x{self.height}, fullscreen={self.fullscreen}, vsync={self.vsync}"
        )
