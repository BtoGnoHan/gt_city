"""Package and environment tests. Headless: no window is opened."""

from __future__ import annotations

import sys
from importlib.metadata import version

import pytest

import gt_city
from gt_city.__main__ import main


def test_version_matches_installed_metadata() -> None:
    assert version("gt_city") == gt_city.__version__


def test_version_flag_returns_zero_and_prints_version(
    capsys: pytest.CaptureFixture[str],
) -> None:
    exit_code = main(["--version"])
    captured = capsys.readouterr()
    assert exit_code == 0
    assert f"gt_city {gt_city.__version__}" in captured.out


def test_python_is_3_14() -> None:
    assert sys.version_info[:2] == (3, 14)


def test_panda3d_version_is_pinned() -> None:
    from panda3d.core import PandaSystem

    assert PandaSystem.get_version_string() == "1.10.16"


def test_bullet_world_steps_with_gravity() -> None:
    from panda3d.bullet import BulletWorld
    from panda3d.core import Vec3

    world = BulletWorld()
    world.set_gravity(Vec3(0, 0, -9.81))
    world.do_physics(1.0 / 60.0)
    assert world.get_gravity().z == pytest.approx(-9.81)
