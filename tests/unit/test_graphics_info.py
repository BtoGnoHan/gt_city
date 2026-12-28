"""Tests for app.graphics_info using a fake driver-info source."""

from __future__ import annotations

from dataclasses import dataclass

from gt_city.app.graphics_info import read_graphics_info


@dataclass
class FakeGsg:
    vendor: str
    renderer: str
    version: str

    def get_driver_vendor(self) -> str:
        return self.vendor

    def get_driver_renderer(self) -> str:
        return self.renderer

    def get_driver_version(self) -> str:
        return self.version


def test_nvidia_is_detected() -> None:
    info = read_graphics_info(
        FakeGsg("NVIDIA Corporation", "NVIDIA GeForce RTX 2050/PCIe/SSE2", "4.6.0 NVIDIA")
    )
    assert info.is_nvidia


def test_intel_is_not_nvidia() -> None:
    info = read_graphics_info(FakeGsg("Intel", "Mesa Intel(R) Graphics (ADL GT2)", "4.6 Mesa"))
    assert not info.is_nvidia


def test_empty_values_become_unknown() -> None:
    info = read_graphics_info(FakeGsg("", "  ", ""))
    assert (info.vendor, info.renderer, info.version) == ("unknown", "unknown", "unknown")
