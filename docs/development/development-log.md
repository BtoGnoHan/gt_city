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
