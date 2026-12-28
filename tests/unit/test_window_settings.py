"""Tests for app.window_settings (pure Python)."""

from __future__ import annotations

import pytest

from gt_city.app.window_settings import WindowSettings


def test_defaults_produce_expected_prc_lines() -> None:
    lines = WindowSettings().to_prc_lines()
    assert lines == [
        "window-title gt_city",
        "win-size 1280 720",
        "fullscreen #f",
        "sync-video #t",
    ]


def test_custom_values_are_reflected() -> None:
    settings = WindowSettings(title="Test", width=1920, height=1080, fullscreen=True, vsync=False)
    assert "win-size 1920 1080" in settings.to_prc_lines()
    assert "fullscreen #t" in settings.to_prc_lines()
    assert "sync-video #f" in settings.to_prc_lines()


@pytest.mark.parametrize(("width", "height"), [(100, 720), (1280, 100), (0, 0)])
def test_too_small_window_is_rejected(width: int, height: int) -> None:
    with pytest.raises(ValueError, match="below the minimum"):
        WindowSettings(width=width, height=height)


def test_empty_title_is_rejected() -> None:
    with pytest.raises(ValueError, match="title"):
        WindowSettings(title="   ")
