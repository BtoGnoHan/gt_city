"""Fixed-timestep accumulator clock (pure Python, no Panda3D).

Turns variable frame times into a whole number of fixed simulation steps.
"""

from __future__ import annotations

from typing import Final

FIXED_TIMESTEP: Final = 1.0 / 60.0
MAX_FRAME_DT: Final = 0.25
MAX_STEPS_PER_FRAME: Final = 8
_EPSILON: Final = 1e-9  # absorbs floating-point rounding when comparing times


class FixedStepClock:
    """Accumulates frame time and reports how many fixed steps to simulate."""

    def __init__(
        self,
        fixed_dt: float = FIXED_TIMESTEP,
        max_frame_dt: float = MAX_FRAME_DT,
        max_steps_per_frame: int = MAX_STEPS_PER_FRAME,
    ) -> None:
        if fixed_dt <= 0.0:
            raise ValueError("fixed_dt must be positive")
        if max_frame_dt < fixed_dt:
            raise ValueError("max_frame_dt must be >= fixed_dt")
        if max_steps_per_frame < 1:
            raise ValueError("max_steps_per_frame must be >= 1")
        self.fixed_dt = fixed_dt
        self.max_frame_dt = max_frame_dt
        self.max_steps_per_frame = max_steps_per_frame
        self._accumulator = 0.0
        self._total_steps = 0
        self._dropped_steps = 0

    def advance(self, frame_dt: float) -> int:
        """Add one frame's elapsed time; return the number of fixed steps to run now."""
        if frame_dt < 0.0:
            raise ValueError("frame_dt must not be negative")

        self._accumulator += min(frame_dt, self.max_frame_dt)
        steps = 0
        while self._accumulator + _EPSILON >= self.fixed_dt:
            if steps == self.max_steps_per_frame:
                dropped = int((self._accumulator + _EPSILON) // self.fixed_dt)
                self._dropped_steps += dropped
                self._accumulator -= dropped * self.fixed_dt
                break
            self._accumulator -= self.fixed_dt
            steps += 1

        self._accumulator = max(self._accumulator, 0.0)
        self._total_steps += steps
        return steps

    @property
    def total_steps(self) -> int:
        return self._total_steps

    @property
    def dropped_steps(self) -> int:
        """Steps skipped to avoid a catch-up spiral (should stay 0 in normal play)."""
        return self._dropped_steps

    @property
    def simulated_time(self) -> float:
        return self._total_steps * self.fixed_dt

    @property
    def alpha(self) -> float:
        """Leftover time as a fraction of one step (0..1), for render interpolation."""
        return min(self._accumulator / self.fixed_dt, 1.0)
