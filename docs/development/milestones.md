# Development Roadmap and Milestones

Last updated: 2026-12-28
Status per phase: PLANNED | IN PROGRESS | IMPLEMENTED | TESTED | VERIFIED | COMPLETED

| Phase | Title | Status |
|---|---|---|
| 0 | Project Planning | IN PROGRESS (Step 0.1) |
| 1 | Development Environment | PLANNED |
| 2 | Engine Foundation | PLANNED |
| 3 | Character Prototype | PLANNED |
| 4 | Environment Prototype | PLANNED |
| 5 | Vehicle Prototype | PLANNED |
| 6 | Core Gameplay Integration | PLANNED |
| 7 | First Playable Mission | PLANNED |
| 8 | Traffic AI | PLANNED |
| 9 | Pedestrian AI | PLANNED |
| 9.5 | Vertical Slice Completion (basic HUD, basic audio, save/load) — approved 2026-12-28 | PLANNED |
| 10 | Combat | PLANNED |
| 11 | Police System | PLANNED |
| 12 | Multiple Protagonists | PLANNED |
| 13 | Mission Expansion | PLANNED |
| 14 | World Expansion | PLANNED |
| 15 | Advanced Vehicles | PLANNED |
| 16 | World Simulation | PLANNED |
| 17 | Heist Gameplay | PLANNED |
| 18 | Story Campaign | PLANNED |
| 19 | Economy and Progression (full) | PLANNED |
| 20 | Advanced UI/UX (full) | PLANNED |
| 21 | Audio and Presentation (full) | PLANNED |
| 22 | Optimization | PLANNED |
| 23 | Quality Assurance | PLANNED |
| 24 | Packaging and Release | PLANNED |

## Milestones and acceptance criteria

### M0 — Foundation (end of Phase 2)
- Panda3D window opens on the RTX 2050 (GPU name logged).
- Fixed 60 Hz step runs; frame dt clamped.
- Input actions, config loading and logging work.
- pytest, Ruff, mypy pass locally and in GitHub Actions.
- App exits cleanly.

### M1 — Core feel (end of Phase 6)
- Capsule character walks, runs, sprints, jumps on test terrain with collision.
- Third-person camera follows without passing through walls (ordinary play).
- One car drives, steers, brakes; player enters and exits it.

### M2 — Vertical slice "First Delivery" (end of Phase 9.5)
- Starts with no unhandled exceptions.
- Movement and camera work; car drivable; enter/exit works.
- >= 5 traffic vehicles follow predefined routes.
- >= 10 pedestrians wander.
- Mission completable end to end.
- HUD shows objective, money, speed.
- Save -> quit -> load restores money and mission state.
- Automated tests, Ruff, mypy pass.
- FPS/frame time measured and recorded vs. 60 FPS target (30 minimum).
- Large-scale world work does NOT start before M2 is verified.

### M3 — Action loop (end of Phase 13)
### M4 — Living world (end of Phase 16)
### M5 — Campaign complete (end of Phase 19)
### M6 — Release builds (end of Phase 24)
(Acceptance criteria for M3–M6 are written when their phases begin.)
