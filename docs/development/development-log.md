# Development Log

## 2026-12-28 — Phase 0, Step 0.1: Project Specification and Technical Feasibility
- Files created:
  - docs/gameplay/game-design-document.md
  - docs/architecture/technical-design-document.md
  - docs/architecture/adr/0001-packaging-tool.md
  - docs/development/compatibility-matrix.md
  - docs/development/milestones.md
  - docs/development/risk-register.md
  - docs/development/development-log.md
- Features implemented: none (documentation step).
- Decisions: Python 3.14.4; native Ubuntu on bgh-Pongo-725; RTX 2050 via PRIME
  offload; Phase 9.5 approved; coordinate conventions (meters, +Z up, +Y forward).
- Environment verified: Ubuntu 26.04.1, i7-12650H, 14 GiB RAM, OpenGL 4.6 on
  Intel and on NVIDIA RTX 2050 (offload), Wayland session, Blender 4.5.18 in ~/apps.
- Tests performed: file existence check (see Step 0.1 section G).
- Results: VERIFIED 2026-12-28 — 7 files present, 416 lines total, none empty.
- Known limitations: ADR-0001 pending; reference video footage not reviewed
  (description only).
- Next step: Phase 0, Step 0.2 (pending confirmation).

## 2026-12-28 — Phase 0, Step 0.2: Architecture Overview and Step Checklist Template
Status: COMPLETED
- New: docs/architecture/architecture-overview.md,
  docs/development/step-checklist-template.md
- Modified: docs/architecture/adr/0001-packaging-tool.md (ACCEPTED, Option C)
- Decision: packaging spike after Phase 2; PyInstaller remains default until then.
- Quality gates: pytest/ruff/mypy N/A (no code or tooling before Phase 1).
- Results: VERIFIED 2026-12-28 — 9 files present, ADR-0001 ACCEPTED (Option C), 2 log entries.
- Next step: Phase 1, Step 1.1 — Git repository, venv, Panda3D install.

## 2026-12-28 — Phase 1, Step 1.1: Git Repository, Virtual Environment and Panda3D
Status: COMPLETED
- New: .gitignore, scripts/run_nvidia.sh, tools/gpu_check.py
- Environment: .venv from /usr/bin/python3.14 (3.14.4); pip 26.3.1; panda3d 1.10.16
- Evidence:
  - Panda3D import: "Panda3D 1.10.16"
  - Bullet: BulletWorld stepped, gravity LVector3f(0, 0, -9.81)
  - run_nvidia.sh: "NVIDIA GeForce RTX 2050/PCIe/SSE2", "4.6.0 NVIDIA 620.73.04"
  - default: "Mesa Intel(R) Graphics (ADL GT2)", OpenGL 4.6 Mesa 26.2.4
  - Display pipe: glxGraphicsPipe via XWayland
- Quality gates: pytest/ruff/mypy N/A (tooling arrives in Step 1.2)
- Git: 5d08aa9 "chore: initialize repository with planning docs and environment checks"
- Known limitations: "XFree86-DGA missing" notice; relative mouse mode untested (R07)
- Next step: Phase 1, Step 1.2

## 2026-12-28 — Phase 1, Step 1.2: Package Layout and Quality Tooling
Status: COMPLETED
- New: pyproject.toml, README.md, .vscode/settings.json, .vscode/extensions.json,
  src/gt_city/__init__.py, src/gt_city/__main__.py, tests/unit/test_package.py
- Installed: pytest 9.2.0, ruff 0.17.8, mypy 2.5.0 (panda3d 1.10.16 unchanged)
- Quality gates:
  - pytest -q -> 5 passed in 0.03s
  - ruff check . -> All checks passed!
  - ruff format --check . -> 14 files already formatted
  - mypy -> Success: no issues found in 3 source files
  - python -m gt_city / gt-city -> prints "gt_city 0.1.0"
- Git: c44b086 "build: add pyproject, src package and quality tooling"
- Known limitations: entry point prints version only (engine starts Phase 2)
- Next step: Phase 1, Step 1.3

## 2026-12-28 — Phase 1, Step 1.3: GitHub Repository, CI and Blender on PATH
Status: COMPLETED
- New: .github/workflows/ci.yml; ~/.local/bin/blender symlink (outside repo)
- Remote: https://github.com/BtoGnoHan/gt_city (private), main tracks origin/main
- Blender: /home/bgh/.local/bin/blender -> "Blender 4.5.18 LTS"
- Auth: GitHub CLI (gh), HTTPS, credentials in system keyring
- Quality gates (CI, ubuntu-latest, Python 3.14):
  - run 52333871833 -> success in 31s (ruff, ruff format, mypy, pytest, smoke)
- Git: 32b659a "ci: add GitHub Actions workflow for ruff, mypy and pytest"
- Known limitations: CI is headless; graphical checks remain local/manual
- Phase 1 COMPLETED. Next step: Phase 2, Step 2.1 — Initialize the Panda3D Application

## 2026-12-28 — Phase 2, Step 2.1: Initialize the Panda3D Application
Status: COMPLETED
- New: core/logging_setup.py, app/window_settings.py, app/graphics_info.py,
  app/game_app.py, tests (logging, window settings, graphics info, CLI)
- Modified: __main__.py (CLI: --version, --smoke-frames, --log-level),
  tests/unit/test_package.py, pyproject.toml (mypy override), ci.yml (headless smoke)
- Quality gates: pytest 20 passed; ruff check OK; ruff format OK (after fix); mypy OK (13 files)
- Runtime evidence:
  - NVIDIA smoke (120 frames): renderer "NVIDIA GeForce RTX 2050/PCIe/SSE2", exit 0
  - Intel smoke (120 frames): non-NVIDIA warning logged, exit 0
  - Esc: "Quit requested" + "exited cleanly", exit 0
  - Window close button: exits with code 0 (Panda3D handles exit; no clean-exit log line)
  - logs/gt_city.log written and git-ignored
- Git: PR #1 (aab292f, merge 9300d64) + formatting fix if needed
- Lessons: run `ruff format .` before committing; merge only after all PR checks pass
- Next step: Phase 2, Step 2.2 — Fixed timestep (GameClock) and PhysicsService

## 2026-12-30 — Phase 2, Step 2.2: Fixed Timestep and PhysicsService
Status: COMPLETED
- New: core/clock.py (FixedStepClock), physics/service.py (PhysicsService),
  tests/unit/test_clock.py, tests/integration/test_physics_service.py
- Modified: app/game_app.py (frame-update task, smoke statistics),
  __main__.py (constructs clock + physics), TDD (Bullet stepping decision)
- Quality gates: pytest 33 passed; ruff format/check OK; mypy OK (18 files)
- Runtime evidence (RTX 2050, vsync, 144 Hz display):
  - Smoke 288 frames: 125 physics steps, 2.083 s simulated (60 Hz confirmed)
  - Falling-ball test: Bullet takes exactly one 1/60 s step per step()
  - Esc: "Quit requested" + "exited cleanly", exit 0 (also verifies Step 2.1)
- Known limitations: first frame dt includes window creation (0.5–2.9 s),
  so 7 steps are dropped and a warning is logged at every startup.
  Planned fix: ignore the startup frame (Step 2.5, scene manager).
- Next step: Phase 2, Step 2.3 — Configuration manager (YAML + Pydantic)
