"""Diagnostic: open a Panda3D window, report versions and GPU, then exit.

Run:  scripts/run_nvidia.sh python tools/gpu_check.py
"""

from __future__ import annotations

import sys

from direct.showbase.ShowBase import ShowBase
from direct.task import Task
from panda3d.core import PandaSystem, loadPrcFileData

loadPrcFileData("", "window-title gt_city GPU check")
loadPrcFileData("", "win-size 1280 720")

REPORT_DELAY_S = 1.0
QUIT_DELAY_S = 1.0


class GpuCheckApp(ShowBase):
    """Minimal app: waits for the first frames, prints driver info, quits."""

    def __init__(self) -> None:
        super().__init__()
        if self.win is None:
            print("ERROR: Panda3D could not open a window.", file=sys.stderr)
            sys.exit(1)
        self.setBackgroundColor(0.10, 0.20, 0.35, 1.0)
        self.taskMgr.doMethodLater(REPORT_DELAY_S, self._report, "report-gpu")

    def _report(self, task: object) -> int:
        gsg = self.win.get_gsg()
        print(f"Panda3D version : {PandaSystem.get_version_string()}")
        print(f"Python version  : {sys.version.split()[0]}")
        print(f"GPU vendor      : {gsg.get_driver_vendor()}")
        print(f"GPU renderer    : {gsg.get_driver_renderer()}")
        print(f"Driver version  : {gsg.get_driver_version()}")
        self.taskMgr.doMethodLater(QUIT_DELAY_S, self._quit, "quit")
        return Task.done

    def _quit(self, task: object) -> int:
        self.userExit()
        return Task.done


if __name__ == "__main__":
    GpuCheckApp().run()
