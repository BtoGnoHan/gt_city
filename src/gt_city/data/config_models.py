"""Pydantic models for config/game.yaml.

Domain layer: imports pydantic and core only, never panda3d.
"""

from __future__ import annotations

from pathlib import Path
from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

from gt_city.core.config import load_model

LogLevel = Literal["DEBUG", "INFO", "WARNING", "ERROR"]


class _StrictModel(BaseModel):
    """Base: unknown keys are errors (typo protection); instances are immutable."""

    model_config = ConfigDict(extra="forbid", frozen=True)


class WindowConfig(_StrictModel):
    title: str = Field(default="gt_city", min_length=1)
    width: int = Field(default=1280, ge=320)
    height: int = Field(default=720, ge=240)
    fullscreen: bool = False
    vsync: bool = True


class SimulationConfig(_StrictModel):
    fixed_timestep_hz: int = Field(default=60, ge=10, le=240)
    max_frame_dt_s: float = Field(default=0.25, gt=0.0, le=1.0)
    max_steps_per_frame: int = Field(default=8, ge=1, le=32)

    @property
    def fixed_dt(self) -> float:
        """Length of one simulation step in seconds."""
        return 1.0 / self.fixed_timestep_hz

    @model_validator(mode="after")
    def _frame_cap_holds_one_step(self) -> Self:
        if self.max_frame_dt_s < self.fixed_dt:
            raise ValueError("max_frame_dt_s must be at least one fixed step (1/fixed_timestep_hz)")
        return self


class PhysicsConfig(_StrictModel):
    gravity_z: float = Field(default=-9.81, ge=-100.0, le=0.0)


class LoggingConfig(_StrictModel):
    level: LogLevel = "INFO"


class GameConfig(_StrictModel):
    window: WindowConfig = Field(default_factory=WindowConfig)
    simulation: SimulationConfig = Field(default_factory=SimulationConfig)
    physics: PhysicsConfig = Field(default_factory=PhysicsConfig)
    logging: LoggingConfig = Field(default_factory=LoggingConfig)


def load_game_config(path: Path) -> GameConfig:
    """Load and validate config/game.yaml (raises core.config.ConfigError)."""
    return load_model(path, GameConfig)
