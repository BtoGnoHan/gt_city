# Risk Register

Last updated: 2026-12-28
Likelihood/Impact: L (low) | M (medium) | H (high)

| ID | Risk | L | I | Mitigation | Review at |
|---|---|---|---|---|---|
| R01 | Content volume (3 protagonists, 5 acts, city, cutscenes) exceeds solo capacity | H | H | Vertical slice first; placeholders; scope each act before building | Every milestone |
| R02 | Skinned character animation from Blender does not import correctly via glTF/Actor | M | H | Dedicated pipeline spike with one rigged test character before real art | Phase 3 |
| R03 | Python per-entity cost limits traffic/pedestrian counts | M | H | Simulation tiers, update throttling, pooling, profile first | Phases 8, 9, 22 |
| R04 | Draw-call count hurts FPS in dense city | M | M | Merge static geometry, LOD, measure with PStats | Phases 4, 14 |
| R05 | RTX 2050 has 4 GB VRAM | M | M | VRAM budget (<= 2 GB for slice), texture size limits, measure | Phases 4, 22 |
| R06 | Game accidentally runs on Intel iGPU, invalidating benchmarks | M | M | Launcher script with PRIME offload; log GPU renderer at startup | Phase 2 |
| R07 | Mouse capture/relative mouse unreliable under Wayland/XWayland | M | M | Test in Phase 2; fallback: "Ubuntu on Xorg" session | Phase 2 |
| R08 | Bullet built-in character controller insufficient | M | M | ADR in Phase 3; custom kinematic capsule if needed | Phase 3 |
| R09 | Bullet raycast vehicle feels unrealistic | M | M | Separate drivetrain model; data-driven tuning; manual test checklist | Phase 5 |
| R10 | PyInstaller packaging problems with Panda3D | M | M | ADR-0001 spike after Phase 2 | Phase 2 / 24 |
| R11 | Windows build/installer needs a Windows environment | H | L | Windows CI runner or Windows machine; plan in ADR-0001 | Phase 24 |
| R12 | Python upgraded to 3.15 before Panda3D supports it | L | H | Pin Python 3.14 in pyproject; venv from /usr/bin/python3.14 | Phase 1 |
| R13 | IP contamination (copying GTA V content) | L | H | Original-content rule in GDD; asset license metadata | Ongoing |
| R14 | Save corruption / schema changes break old saves | M | H | Transactions, schema versioning, SQLite backup API, migration tests | Phase 9.5+ |
| R15 | Architecture drift / monolithic classes | M | H | Layer rules in TDD, ADRs, code review per step | Ongoing |
