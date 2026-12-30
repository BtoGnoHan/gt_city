"""Entry point for `python -m gt_city` and the `gt-city` command."""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path
from typing import Final

from gt_city import __version__
from gt_city.core.config import ConfigError
from gt_city.core.logging_setup import VALID_LEVELS, configure_logging
from gt_city.data.config_models import load_game_config

ArgList = list[str]

LOG_DIR: Final = Path("logs")
DEFAULT_CONFIG_PATH: Final = Path("config/game.yaml")
EXIT_CONFIG_ERROR: Final = 2
logger = logging.getLogger("gt_city")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="gt_city", description="gt_city open-world game")
    parser.add_argument("--version", action="store_true", help="print version and exit")
    parser.add_argument(
        "--config",
        type=Path,
        default=DEFAULT_CONFIG_PATH,
        metavar="PATH",
        help=f"game configuration file (default: {DEFAULT_CONFIG_PATH})",
    )
    parser.add_argument(
        "--smoke-frames",
        type=int,
        default=0,
        metavar="N",
        help="render N frames, then exit (0 = run until closed)",
    )
    parser.add_argument(
        "--log-level",
        type=str.upper,
        default=None,
        choices=VALID_LEVELS,
        help="logging level (overrides logging.level in the config file)",
    )
    return parser


def main(argv: ArgList | None = None) -> int:
    """Run the game. Returns a process exit code."""
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.version:
        print(f"gt_city {__version__}")
        return 0

    smoke_frames = int(args.smoke_frames)
    if smoke_frames < 0:
        parser.error("--smoke-frames must be >= 0")

    config_path = Path(args.config)
    try:
        config = load_game_config(config_path)
    except ConfigError as exc:
        print(f"Configuration error:\n{exc}", file=sys.stderr)
        return EXIT_CONFIG_ERROR

    log_level = str(args.log_level) if args.log_level else config.logging.level
    log_file = configure_logging(log_level, LOG_DIR)
    logger.info("Starting gt_city %s (log file: %s)", __version__, log_file)
    logger.info("Configuration loaded from %s", config_path)

    # Imported here so `--version` and headless tests never load the window system.
    from gt_city.app.game_app import GameApp
    from gt_city.app.window_settings import WindowSettings
    from gt_city.core.clock import FixedStepClock
    from gt_city.physics.service import PhysicsService

    clock = FixedStepClock(
        fixed_dt=config.simulation.fixed_dt,
        max_frame_dt=config.simulation.max_frame_dt_s,
        max_steps_per_frame=config.simulation.max_steps_per_frame,
    )
    physics = PhysicsService(fixed_dt=clock.fixed_dt, gravity_z=config.physics.gravity_z)
    window = WindowSettings(**config.window.model_dump())

    try:
        app = GameApp(window, clock=clock, physics=physics, smoke_frames=smoke_frames)
    except RuntimeError:
        logger.exception("Failed to start the game window")
        return 1

    app.run()
    app.destroy()
    logger.info("gt_city exited cleanly")
    return 0


if __name__ == "__main__":
    sys.exit(main())
