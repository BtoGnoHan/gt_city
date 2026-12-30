"""PhysicsService with real Bullet (headless: no window needed)."""

from __future__ import annotations

import pytest
from panda3d.bullet import BulletRigidBodyNode, BulletSphereShape
from panda3d.core import NodePath

from gt_city.physics.service import PhysicsService

FIXED_DT = 1.0 / 60.0


def test_step_count_increments() -> None:
    physics = PhysicsService(fixed_dt=FIXED_DT)
    for _ in range(10):
        physics.step()
    assert physics.step_count == 10


def test_ball_falls_as_expected_in_one_second() -> None:
    physics = PhysicsService(fixed_dt=FIXED_DT)
    body = BulletRigidBodyNode("test_ball")
    body.set_mass(1.0)
    body.add_shape(BulletSphereShape(0.5))
    ball = NodePath(body)
    ball.set_pos(0.0, 0.0, 10.0)
    physics.attach(body)

    for _ in range(60):
        physics.step()

    # Semi-implicit Euler: drop = g * dt^2 * N(N+1)/2 = 9.81 * (1/60)^2 * 1830 ~= 4.987 m
    expected_z = 10.0 - 9.81 * FIXED_DT**2 * (60 * 61 / 2)
    assert ball.get_z() == pytest.approx(expected_z, abs=0.05)


def test_invalid_fixed_dt_is_rejected() -> None:
    with pytest.raises(ValueError):
        PhysicsService(fixed_dt=0.0)
