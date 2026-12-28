# Dependency Compatibility Matrix

Last updated: 2026-12-28
Status legend: VERIFIED (evidence recorded) | TO VERIFY (planned check) | DEFERRED

| Component | Version / target | Python 3.14 | Ubuntu 26.04 | License | Status | Evidence / check |
|---|---|---|---|---|---|---|
| Python | 3.14.4 | — | /usr/bin/python3.14 | PSF | VERIFIED | `python3.14 --version` on bgh-Pongo-725 |
| Panda3D | 1.10.16 | cp314 wheel installed | manylinux2014 wheel | Modified BSD | VERIFIED | pip install + import, 2026-12-28 |
| Panda3D Bullet | bundled with Panda3D 1.10.16 | yes | yes | zlib (Bullet) | VERIFIED | BulletWorld created and stepped, 2026-12-28 |
| panda3d-gltf | 1.3.0 | TO VERIFY | — | BSD-3-Clause | TO VERIFY | install + load test GLB in Phase 4 |
| panda3d-simplepbr | — | TO VERIFY | — | TO VERIFY | DEFERRED | only if PBR materials needed |
| Blender | 4.5.18 LTS | n/a | ~/.local/bin/blender | GPL (tool only) | VERIFIED | `blender --version`, 2026-12-28 |
| NumPy | — | TO VERIFY | — | BSD | TO VERIFY | Phase 1 install |
| SQLAlchemy | — | TO VERIFY | — | MIT | TO VERIFY | Phase 1 install |
| Pydantic | v2 | TO VERIFY | — | MIT | TO VERIFY | Phase 1 install |
| PyYAML | — | TO VERIFY | — | MIT | TO VERIFY | Phase 1 install |
| pytest | 9.2.0 | yes | yes | MIT | VERIFIED | installed via pip install -e ".[dev]", 2026-12-28 |
| Ruff | 0.17.8 | n/a (binary) | yes | MIT | VERIFIED | installed via pip, 2026-12-28 |
| mypy | 2.5.0 | cp314 wheel | yes | MIT | VERIFIED | installed via pip, 2026-12-28 |
| pyarrow (Parquet) | — | — | — | Apache-2.0 | DEFERRED | only when a dataset needs it |
| PyInstaller | — | TO VERIFY | — | GPL w/ bootloader exception | DEFERRED | ADR-0001 |
| Inno Setup | — | n/a | Windows only | Inno Setup license | DEFERRED | ADR-0001 |

Hardware/driver
| Item | Value | Status |
|---|---|---|
| OpenGL (Intel iGPU) | 4.6 core, Mesa 26.2.4 | VERIFIED |
| OpenGL (NVIDIA via PRIME offload) | NVIDIA GeForce RTX 2050 renderer | VERIFIED |
| NVIDIA driver | nvidia-driver-620-open 620.73.04, PRIME on-demand | VERIFIED |
| Session | Wayland (XWayland, glxGraphicsPipe); "XFree86-DGA missing" notice | VERIFIED; mouse capture TO VERIFY in Phase 2 |

Rule: every "—" version is filled in with the exact installed version in Phase 1.
