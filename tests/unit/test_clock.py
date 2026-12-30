"""Tests for core.clock.FixedStepClock (pure Python)."""

from __future__ import annotations

import pytest

from gt_city.core.clock import FixedStepClock


def run_frames(clock: FixedStepClock, frame_dt: float, count: int) -> int:
    return sum(clock.advance(frame_dt) for _ in range(count))


@pytest.mark.parametrize("fps", [30, 60, 144])
def test_one_second_gives_sixty_steps(fps: int) -> None:
    clock = FixedStepClock()
    assert run_frames(clock, 1.0 / fps, fps) == 60
    assert clock.simulated_time == pytest.approx(1.0)


def test_short_frame_runs_no_step_and_sets_alpha() -> None:
    clock = FixedStepClock()
    assert clock.advance(1.0 / 120.0) == 0
    assert clock.alpha == pytest.approx(0.5)


def test_long_frame_is_clamped_and_excess_dropped() -> None:
    clock = FixedStepClock()  # max 0.25 s per frame -> 15 steps, cap 8
    assert clock.advance(5.0) == 8
    assert clock.dropped_steps == 7
    assert clock.alpha < 1.0


def test_zero_frame_time_runs_nothing() -> None:
    clock = FixedStepClock()
    assert clock.advance(0.0) == 0
    assert clock.total_steps == 0


def test_negative_frame_time_is_rejected() -> None:
    with pytest.raises(ValueError, match="negative"):
        FixedStepClock().advance(-0.01)


@pytest.mark.parametrize(
    ("fixed_dt", "max_frame_dt", "max_steps"),
    [(0.0, 0.25, 8), (1 / 60, 0.001, 8), (1 / 60, 0.25, 0)],
)
def test_invalid_configuration_is_rejected(
    fixed_dt: float, max_frame_dt: float, max_steps: int
) -> None:
    with pytest.raises(ValueError):
        FixedStepClock(fixed_dt, max_frame_dt, max_steps)
