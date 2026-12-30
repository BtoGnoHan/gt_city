"""PhysicsService: the single owner of the Bullet world.

Engine layer: imports Panda3D. Nothing else in gt_city creates a BulletWorld.
"""

from __future__ import annotations

import logging
from typing import Final

from panda3d.bullet import BulletWorld
from panda3d.core import Vec3

from gt_city.core.clock import FIXED_TIMESTEP

logger = logging.getLogger(__name__)

STANDARD_GRAVITY_Z: Final = -9.81  # m/s^2, +Z is up


class PhysicsService:
    """Creates, steps and gives access to the Bullet physics world."""

    def __init__(
        self,
        fixed_dt: float = FIXED_TIMESTEP,
        gravity_z: float = STANDARD_GRAVITY_Z,
    ) -> None:
        if fixed_dt <= 0.0:
            raise ValueError("fixed_dt must be positive")
        self._fixed_dt = fixed_dt
        self._world = BulletWorld()
        self._world.set_gravity(Vec3(0.0, 0.0, gravity_z))
        self._step_count = 0
        logger.info(
            "Physics world created: gravity z=%.2f m/s^2, fixed step %.5f s",
            gravity_z,
            fixed_dt,
        )

    @property
    def world(self) -> BulletWorld:
        return self._world

    @property
    def step_count(self) -> int:
        return self._step_count

    def attach(self, node: object) -> None:
        """Add a Bullet node (rigid body, ghost, character...) to the world."""
        self._world.attach(node)

    def remove(self, node: object) -> None:
        """Remove a previously attached Bullet node."""
        self._world.remove(node)

    def step(self) -> None:
        """Advance the world by exactly one fixed step.

        max_substeps=0 tells Bullet to take one step of exactly fixed_dt and not
        use its own internal accumulator (FixedStepClock already does that).
        """
        self._world.do_physics(self._fixed_dt, 0, self._fixed_dt)
        self._step_count += 1
