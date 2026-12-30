"""Tests for core.config and data.config_models (headless, pure Python)."""

from __future__ import annotations

from pathlib import Path

import pytest

from gt_city.core.config import ConfigError, load_yaml_mapping
from gt_city.data.config_models import GameConfig, load_game_config

REPO_CONFIG = Path(__file__).resolve().parents[2] / "config" / "game.yaml"


def write(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "game.yaml"
    path.write_text(text, encoding="utf-8")
    return path


def test_repository_config_is_valid() -> None:
    config = load_game_config(REPO_CONFIG)
    assert config.window.width == 1280
    assert config.simulation.fixed_timestep_hz == 60


def test_empty_file_gives_defaults(tmp_path: Path) -> None:
    assert load_game_config(write(tmp_path, "")) == GameConfig()


def test_fixed_dt_is_derived_from_hz() -> None:
    assert GameConfig().simulation.fixed_dt == pytest.approx(1.0 / 60.0)


def test_unknown_key_is_rejected(tmp_path: Path) -> None:
    path = write(tmp_path, "window:\n  widht: 1920\n")
    with pytest.raises(ConfigError, match=r"window\.widht"):
        load_game_config(path)


def test_out_of_range_value_names_the_field(tmp_path: Path) -> None:
    path = write(tmp_path, "window:\n  width: 100\n")
    with pytest.raises(ConfigError, match=r"window\.width"):
        load_game_config(path)


def test_frame_cap_shorter_than_one_step_is_rejected(tmp_path: Path) -> None:
    path = write(tmp_path, "simulation:\n  fixed_timestep_hz: 10\n  max_frame_dt_s: 0.05\n")
    with pytest.raises(ConfigError, match="max_frame_dt_s"):
        load_game_config(path)


def test_missing_file_is_reported(tmp_path: Path) -> None:
    with pytest.raises(ConfigError, match="not found"):
        load_game_config(tmp_path / "missing.yaml")


def test_broken_yaml_is_reported(tmp_path: Path) -> None:
    with pytest.raises(ConfigError, match="Invalid YAML"):
        load_yaml_mapping(write(tmp_path, "window: [unclosed\n"))


def test_top_level_list_is_rejected(tmp_path: Path) -> None:
    with pytest.raises(ConfigError, match="must be a mapping"):
        load_yaml_mapping(write(tmp_path, "- a\n- b\n"))


def test_python_object_tags_are_refused(tmp_path: Path) -> None:
    # safe_load must refuse tags that would construct Python objects or run code.
    path = write(tmp_path, "window: !!python/object/apply:os.system ['echo unsafe']\n")
    with pytest.raises(ConfigError, match="Invalid YAML"):
        load_yaml_mapping(path)
