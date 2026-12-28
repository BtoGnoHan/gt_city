# gt_city — Architecture Overview (Vertical Slice)

Version: 0.1 | Last updated: 2026-12-28
Companion to: technical-design-document.md

## 1. Building blocks
- Entity: an integer ID that owns a set of components. No behavior.
- Component: focused data (e.g. TransformComponent, HealthComponent).
- System: behavior that runs on entities having specific components.
- Service: long-lived infrastructure (PhysicsService, EventBus, ConfigLoader,
  SaveService) created once by app/ and passed to whoever needs it.
- Event: frozen dataclass describing something that happened.

## 2. Layers and import rule
app -> ui -> systems -> engine -> domain -> core ; persistence -> domain.
A layer may import layers to its right only. domain/ and core/ never import
panda3d. Violations are treated as bugs.

## 3. Module responsibilities (vertical slice)
| Module | Responsibility | Panda3D? |
|---|---|---|
| core/clock.py | Fixed 60 Hz step, accumulator, dt clamp | No |
| core/events.py | Typed EventBus: queue during step, dispatch at defined point | No |
| core/config.py | Load YAML safely, validate with Pydantic | No |
| core/logging_setup.py | Configure Python logging | No |
| entities/ + components/ | Entity registry and component data classes | No |
| missions/ | Mission definitions, objective types, lifecycle FSM | No |
| physics/service.py | Bullet world, step, raycasts, body registry, layers | Yes |
| engine input | Keys/mouse -> abstract actions (MOVE_FORWARD, INTERACT) | Yes |
| systems/player_control.py | Actions -> character movement | Yes (via physics) |
| systems/camera.py | Third-person / vehicle chase camera, collision avoidance | Yes |
| systems/vehicle.py | Drivetrain + Bullet vehicle, enter/exit | Yes |
| systems/traffic.py | Cars follow predefined routes | Yes |
| systems/pedestrian.py | Wander FSM | Yes |
| systems/interaction.py | Prompts and interaction triggers | Yes |
| systems/mission.py | Feeds gameplay events into mission rules | Partly |
| ui/hud.py | Show objective, money, speed; read-only on state | Yes |
| persistence/ | SQLAlchemy models, SaveService (transactions) | No |
| app/ | Build services, wire systems, own ShowBase, run loop | Yes |

## 4. One frame (sequence)
1. Panda3D task fires; app reads frame dt and clamps it.
2. Input adapter converts raw keys/mouse to action states.
3. While accumulator >= 1/60:
   a. Systems update in fixed order: PlayerControl, Vehicle, Traffic,
      Pedestrian, Interaction, Mission.
   b. PhysicsService steps Bullet one fixed step.
   c. EventBus dispatches queued events (e.g. VehicleEntered -> Mission).
4. Camera and HUD update once per rendered frame.
5. Panda3D renders.

## 5. Vertical-slice events (initial payloads)
| Event | Payload |
|---|---|
| VehicleEntered | entity_id, vehicle_id, seat |
| VehicleExited | entity_id, vehicle_id |
| InteractionTriggered | entity_id, target_id, interaction_id |
| LocationReached | entity_id, location_id |
| MissionStarted | mission_id |
| ObjectiveCompleted | mission_id, objective_id |
| MissionCompleted | mission_id, rewards |
| MissionFailed | mission_id, reason |
| MoneyChanged | character_id, old_amount, new_amount, reason |
| GameSaved | slot_id, timestamp |
Payload fields are finalized when each event is implemented.

## 6. Example: "enter the car" end to end
Player presses F near the car ->
InteractionSystem sees an InteractionComponent in range ->
VehicleSystem seats the player, switches control ->
EventBus emits VehicleEntered ->
MissionSystem marks objective "enter_vehicle" complete ->
EventBus emits ObjectiveCompleted -> HUD shows the next objective.
No system calls another system directly; they communicate via events.

## 7. Testability map
Headless (CI): core/, entities/, components/, missions/, persistence/, config.
Local only: physics, rendering, input, camera, HUD (manual checklists +
integration tests where an offscreen mode works).
