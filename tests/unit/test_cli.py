"""Command-line tests that never open a window."""

from __future__ import annotations

from pathlib import Path

import pytest

from gt_city.__main__ import main


def test_negative_smoke_frames_is_rejected() -> None:
    with pytest.raises(SystemExit) as exc_info:
        main(["--smoke-frames", "-1"])
    assert exc_info.value.code == 2


def test_invalid_log_level_is_rejected() -> None:
    with pytest.raises(SystemExit) as exc_info:
        main(["--log-level", "LOUD"])
    assert exc_info.value.code == 2


def test_game_app_module_imports_headless() -> None:
    # Importing must not open a window; only constructing GameApp does.
    from gt_city.app import game_app

    assert hasattr(game_app, "GameApp")


def test_invalid_config_exits_before_opening_a_window(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    bad = tmp_path / "bad.yaml"
    bad.write_text("window:\n  width: 10\n", encoding="utf-8")
    assert main(["--config", str(bad)]) == 2
    assert "window.width" in capsys.readouterr().err
