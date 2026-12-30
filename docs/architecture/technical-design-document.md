# gt_city — Technical Design Document (TDD)

Version: 0.1 | Status: Draft | Last updated: 2026-12-28

## 1. Platform and toolchain
| Item | Choice |
|---|---|
| Language | Python 3.14.4 (do NOT move to 3.15: no Panda3D wheels yet) |
| Engine | Panda3D 1.10.16 (latest stable at time of writing) |
| Physics | Panda3D Bullet integration |
| Assets | Blender 4.5.18 -> glTF 2.0/GLB -> panda3d-gltf loader (BAM cache) |
| Persistence | SQLite + SQLAlchemy |
| Config/content | YAML/JSON validated by Pydantic |
| Quality | pytest, Ruff, mypy, GitHub Actions |
| Dev machine | bgh-Pongo-725, Ubuntu 26.04.1, i7-12650H, 14 GiB RAM |
| Game GPU | NVIDIA RTX 2050 (4 GB VRAM) via PRIME render offload |
| Display | 1920x1080 @ ~144 Hz, Wayland session (Panda3D runs via XWayland) |

## 2. Architectural style
OOP + component-based entities + typed events + explicit dependency injection.

Layers (higher may import lower, never the reverse):

    app          bootstrap: constructs and wires all services; owns the loop
    ui           HUD/menus: reads state, emits UI events, no gameplay rules
    systems      behavior: PlayerControl, Camera, Vehicle, Traffic, Pedestrian,
                 Interaction, Mission
    engine       Panda3D adapters: rendering, input, audio, PhysicsService
    domain       PURE Python: components, entities, events, FSM, mission rules,
                 economy, config models  (no panda3d imports)
    core         clock, event bus, config loader, logging

Rules:
- domain/ and core/ must not import panda3d -> testable headless in CI.
- Only app/ creates ShowBase. No other module creates engine instances.
- No hidden global singletons; services are passed in via constructors.
- ShowBase subclass contains wiring only, no gameplay logic.

## 3. Main loop and timing
- Fixed simulation step: FIXED_TIMESTEP = 1/60 s (60 Hz).
- Accumulator pattern: frame dt is added to an accumulator; while
  accumulator >= FIXED_TIMESTEP, run one gameplay + physics step.
- Clamp frame dt (initial value 0.25 s) to prevent a "spiral of death".
- Rendering runs at whatever rate the GPU allows; camera/visuals may
  interpolate between physics states.
- Order per fixed step: input actions -> gameplay systems -> physics step ->
  event dispatch.
- Bullet stepping (decided Step 2.2): do_physics(fixed_dt, 0, fixed_dt) = exactly one step per fixed update; FixedStepClock owns the accumulator (cap 0.25 s, max 8 steps/frame).

## 4. Event architecture
- Events are frozen dataclasses with typed payloads (e.g. VehicleEntered(entity_id, vehicle_id, seat)).
- EventBus queues events during a step and dispatches them at a defined point,
  so execution order stays predictable.
- Subscribers register explicitly during bootstrap.

## 5. Coordinate conventions (decision)
| Convention | Value |
|---|---|
| World unit | 1 unit = 1 meter |
| Up axis | +Z |
| Forward axis | +Y |
| Right axis | +X (right-handed) |
| Rotation | Panda3D HPR in degrees; heading rotates about +Z |
| Model facing | Characters and vehicles face +Y in-game |
| Import | glTF is Y-up; panda3d-gltf converts axes by default. The exact Blender export settings that produce "+Z up, faces +Y" are VERIFIED with a test asset in Phase 4 before any real asset is made. |
| Scale | Apply all transforms in Blender before export; scale 1.0 in-game |

## 6. Collision layers (initial)
| Bit | Layer |
|---|---|
| 0 | WORLD (static geometry) |
| 1 | PLAYER |
| 2 | NPC |
| 3 | VEHICLE |
| 4 | PROJECTILE |
| 5 | TRIGGER (interaction volumes) |
| 6 | SENSOR (AI perception) |

Collision matrix (x = collides/detects):

|            | WORLD | PLAYER | NPC | VEHICLE | PROJECTILE | TRIGGER | SENSOR |
|------------|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| WORLD      |   | x | x | x | x |   |   |
| PLAYER     | x | - | x | x | x | x | x |
| NPC        | x | x | x | x | x | x | x |
| VEHICLE    | x | x | x | x | x | x | x |
| PROJECTILE | x | x | x | x |   |   |   |
| TRIGGER    |   | x | x | x |   |   |   |
| SENSOR     |   | x | x | x |   |   |   |

Revised when Phase 3 (character) and Phase 10 (projectiles) are designed.

## 7. Data separation
- Static content (content/): vehicle, mission, NPC definitions — YAML, validated.
- Runtime state: in memory only (health, positions, active physics).
- Persistent state (SQLite): progress, money, ownership, mission records.
  Never written every frame; written at save points inside transactions.

## 8. Persistence
- SQLAlchemy models, one DB file per save profile (details Phase 9.5).
- Purchases/rewards in single transactions; no negative balances unless a rule allows it.
- Backups via SQLite's supported backup API, never by copying an open DB file.
- Schema version stored in the DB; migrations designed before the first schema change.

## 9. Asset pipeline (summary)
Blender -> apply transforms -> export GLB -> load via panda3d-gltf -> verify
scale/orientation/materials/collision -> register in content data.
Animated characters are a separate pipeline validated in Phase 3/4.
Placeholders (capsules, boxes) until gameplay is validated.
Every asset records: id, filename, scale, license, source .blend path.

## 10. Testing strategy
- Unit (headless, CI): domain/ and core/ — config validation, FSMs, mission
  rules, economy, events, save/load against a temporary SQLite file.
- Integration (local): Panda3D + Bullet using an offscreen/no-window mode where possible.
- Manual: documented checklists for movement, camera, driving, missions.
- Graphical tests are reported as passed ONLY when actually executed.

## 11. Performance budget (initial, unmeasured)
| Item | Target |
|---|---|
| Frame rate | 60 FPS at 1080p (minimum playable 30) on RTX 2050 |
| Physics | fixed 60 Hz |
| Active pedestrians | 10–20 |
| Active traffic | 5–10 |
| VRAM budget, vertical slice | <= 2 GB of the 4 GB (leaves headroom) — to be measured |
| Tools | PStats, cProfile, frame-time logging; log which GPU is in use |

## 12. Security
- YAML loaded only with safe loading; all content validated by Pydantic.
- No pickle/eval on content or save data.

## 13. Open technical decisions
- ADR-0001 packaging tool (PyInstaller vs. Panda3D build_apps) — awaiting decision.
- Character controller: Bullet built-in vs. custom kinematic capsule — Phase 3 ADR.
