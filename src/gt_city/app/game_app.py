"""Panda3D application shell: window, frame loop, quit handling.

Wiring only. Gameplay logic must never be added to this class.
"""

from __future__ import annotations

import logging
from typing import Final

from direct.showbase.ShowBase import ShowBase
from direct.task import Task
from panda3d.core import loadPrcFileData

from gt_city.app.graphics_info import read_graphics_info
from gt_city.app.window_settings import WindowSettings

logger = logging.getLogger(__name__)

BACKGROUND_RGBA: Final = (0.10, 0.20, 0.35, 1.0)
GPU_LOG_DELAY_S: Final = 0.5
PRC_SOURCE_NAME: Final = "gt_city-window-settings"


class GameApp(ShowBase):
    """Owns the Panda3D window and frame loop."""

    def __init__(self, settings: WindowSettings, smoke_frames: int = 0) -> None:
        # PRC config must be loaded BEFORE ShowBase opens the window.
        for line in settings.to_prc_lines():
            loadPrcFileData(PRC_SOURCE_NAME, line)

        super().__init__()
        if self.win is None:
            raise RuntimeError("Panda3D could not open a window (is a display available?)")

        self.disableMouse()  # stop Panda3D's default trackball camera
        self.setBackgroundColor(*BACKGROUND_RGBA)
        self.accept("escape", self.request_quit)

        self._smoke_frames = smoke_frames
        self._frames_rendered = 0
        self._gpu_logged = False

        self.taskMgr.doMethodLater(GPU_LOG_DELAY_S, self._log_graphics_info, "gt_city-log-gpu")
        if smoke_frames > 0:
            self.taskMgr.add(self._count_smoke_frames, "gt_city-smoke-frames")

        logger.info("Window opened: %s", settings.describe())

    def request_quit(self) -> None:
        """Stop the frame loop; run() then returns to the caller."""
        logger.info("Quit requested")
        self.taskMgr.stop()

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
            logger.info("Smoke test: %d frames rendered, exiting", self._frames_rendered)
            self.request_quit()
            return int(Task.done)
        return int(Task.cont)
