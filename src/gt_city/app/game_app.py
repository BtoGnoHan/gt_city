"""Panda3D application shell: window, frame loop, quit handling.

Wiring only. Gameplay logic must never be added to this class.
"""

from __future__ import annotations

import logging
from typing import Final

from direct.showbase.ShowBase import ShowBase
from direct.task import Task
from panda3d.core import ClockObject, loadPrcFileData

from gt_city.app.graphics_info import read_graphics_info
from gt_city.app.window_settings import WindowSettings
from gt_city.core.clock import FixedStepClock
from gt_city.physics.service import PhysicsService

logger = logging.getLogger(__name__)

BACKGROUND_RGBA: Final = (0.10, 0.20, 0.35, 1.0)
GPU_LOG_DELAY_S: Final = 0.5
PRC_SOURCE_NAME: Final = "gt_city-window-settings"


class GameApp(ShowBase):
    """Owns the Panda3D window and frame loop; drives the fixed-step simulation."""

    def __init__(
        self,
        settings: WindowSettings,
        clock: FixedStepClock,
        physics: PhysicsService,
        smoke_frames: int = 0,
    ) -> None:
        # PRC config must be loaded BEFORE ShowBase opens the window.
        for line in settings.to_prc_lines():
            loadPrcFileData(PRC_SOURCE_NAME, line)

        super().__init__()
        if self.win is None:
            raise RuntimeError("Panda3D could not open a window (is a display available?)")

        self.disableMouse()  # stop Panda3D's default trackball camera
        self.setBackgroundColor(*BACKGROUND_RGBA)
        self.accept("escape", self.request_quit)

        self._clock = clock
        self._physics = physics
        self._frame_clock = ClockObject.get_global_clock()
        self._reported_dropped_steps = 0

        self._smoke_frames = smoke_frames
        self._frames_rendered = 0
        self._gpu_logged = False

        self.taskMgr.add(self._frame_update, "gt_city-frame-update")
        self.taskMgr.doMethodLater(GPU_LOG_DELAY_S, self._log_graphics_info, "gt_city-log-gpu")
        if smoke_frames > 0:
            self.taskMgr.add(self._count_smoke_frames, "gt_city-smoke-frames")

        logger.info("Window opened: %s", settings.describe())

    def request_quit(self) -> None:
        """Stop the frame loop; run() then returns to the caller."""
        logger.info("Quit requested")
        self.taskMgr.stop()

    def _frame_update(self, task: object) -> int:
        frame_dt = float(self._frame_clock.get_dt())
        steps = self._clock.advance(frame_dt)
        for _ in range(steps):
            self._physics.step()
            # Gameplay systems will be stepped here, in a fixed order (later steps).

        if self._clock.dropped_steps > self._reported_dropped_steps:
            logger.warning(
                "Simulation fell behind: %d fixed steps dropped so far (frame dt %.3f s)",
                self._clock.dropped_steps,
                frame_dt,
            )
            self._reported_dropped_steps = self._clock.dropped_steps
        return int(Task.cont)

    def _log_graphics_info(self, task: object) -> int:
        info = read_graphics_info(self.win.get_gsg())
        logger.info(
            "GPU vendor: %s | renderer: %s | driver: %s",
            info.vendor,
            info.renderer,
            info.version,
        )
        if not info.is_nvidia:
            logger.warning(
                "Not rendering on the NVIDIA GPU; use scripts/run_nvidia.sh "
                "for performance measurements"
            )
        self._gpu_logged = True
        return int(Task.done)

    def _count_smoke_frames(self, task: object) -> int:
        self._frames_rendered += 1
        if self._frames_rendered >= self._smoke_frames and self._gpu_logged:
            logger.info(
                "Smoke test: %d frames, %d physics steps, %.3f s simulated, %d dropped",
                self._frames_rendered,
                self._physics.step_count,
                self._clock.simulated_time,
                self._clock.dropped_steps,
            )
            self.request_quit()
            return int(Task.done)
        return int(Task.cont)
