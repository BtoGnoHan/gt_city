"""Read and interpret GPU driver information.

Uses a Protocol so tests can pass a fake object instead of a real Panda3D
GraphicsStateGuardian.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class DriverInfoSource(Protocol):
    """Anything that reports driver vendor, renderer and version (e.g. a Panda3D GSG)."""

    def get_driver_vendor(self) -> str: ...

    def get_driver_renderer(self) -> str: ...

    def get_driver_version(self) -> str: ...


@dataclass(frozen=True)
class GraphicsInfo:
    """GPU driver details captured at startup."""

    vendor: str
    renderer: str
    version: str

    @property
    def is_nvidia(self) -> bool:
        return "nvidia" in f"{self.vendor} {self.renderer}".lower()


def _clean(value: object) -> str:
    text = str(value).strip()
    return text if text else "unknown"


def read_graphics_info(source: DriverInfoSource) -> GraphicsInfo:
    """Build GraphicsInfo from a driver-info source; empty values become 'unknown'."""
    return GraphicsInfo(
        vendor=_clean(source.get_driver_vendor()),
        renderer=_clean(source.get_driver_renderer()),
        version=_clean(source.get_driver_version()),
    )
