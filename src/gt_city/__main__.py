"""Entry point for `python -m gt_city` and the `gt-city` command.

The Panda3D application is created in Phase 2. Until then this entry point
only reports the version, so packaging and imports can be verified.
"""

from __future__ import annotations

import sys

from gt_city import __version__


def main() -> int:
    """Run the game. Returns a process exit code."""
    print(f"gt_city {__version__}")
    print("Engine not implemented yet (starts in Phase 2).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
