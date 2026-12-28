# gt_city — Game Design Document (GDD)

Version: 0.1 (outline) | Status: Draft | Last updated: 2026-12-28

## 1. Concept
Single-player, open-world, third-person action-adventure / crime thriller
set in the fictional coastal region of Horizon State and its metropolis,
Port Meridian. Three original protagonists become entangled in a conspiracy
around an international smuggling operation and a stolen financial database.

Perspective: third-person (default), optional first-person.
Platforms: Linux desktop (primary), Windows desktop (secondary).
Input: keyboard + mouse first; gamepad later.

## 2. Design pillars
1. Freedom — the world is playable outside missions.
2. Living world — traffic, pedestrians and time of day make the city feel active.
3. Three perspectives — each protagonist plays differently.
4. Consequences — choices change the world state and the ending.
5. Readable systems — the player always understands why something happened
   (wanted level, mission failure, damage).

## 3. Reference analysis and provenance
Reference: Grand Theft Auto V (Rockstar North / Rockstar Games), video
"GTA 5 Gameplay Walkthrough FULL GAME [4K 60FPS] - No Commentary" by MKIceAndFire.
Limitation: the footage was NOT watched; only the video page description was read.

| Mechanic | Provenance |
|---|---|
| Three protagonists in the single-player story | Verified (video description) |
| Switching between protagonists during and outside missions | Verified (video description) |
| Third-person and first-person perspectives | Verified (video description) |
| World traversed on foot and by vehicle; city plus countryside | Verified (video description) |
| Wanted levels, police pursuit, traffic, pedestrians, heists | Inspired by the reference (not verified from footage) |
| Wanted levels 0–5 driven by validated crime events | New design for gt_city |
| Simulation tiers for NPCs/traffic | New design for gt_city |
| Abilities: Tactical Focus, Precision Drive, Analytical Vision | New design for gt_city |
| Three endings: Exposure, Control, Severance | New design for gt_city |

## 4. Intellectual-property rules
GTA V is a design reference only. No copying of story, missions, characters,
map layout, logos, dialogue, music, textures, models, animations or extracted
assets. All content in gt_city is original or appropriately licensed.

## 5. Setting — Horizon State
Port Meridian (urban core, business district, residential suburbs, industrial
port, warehouses), highways, mountain roads, farmland, small towns, desert,
forest, beaches, airport, military zone, underground facilities.
Every district needs a recognizable identity, a connected road network and
gameplay purpose.
Vertical slice scope: ONE small district (~500 x 500 m) containing a garage
and a delivery point.

## 6. Protagonists
| Character | Background | Specialization | Ability | Motivation |
|---|---|---|---|---|
| Adrian Vale | Ex-private security contractor | Firearms, tactics, stealth | Tactical Focus | Find who destroyed his team |
| Marcus Reed | Mechanic and street racer | Driving, vehicle mods, pursuits | Precision Drive | Build a legitimate business, protect his family |
| Elena Cross | Ex-intelligence analyst | Investigation, surveillance, infiltration | Analytical Vision | Expose the conspiracy and survive |

Character switching: independent position, inventory, finances, mission
progress, abilities, progression; availability controlled by story progress;
inactive characters use lightweight simulation. (Phase 12)

## 7. Core gameplay loops
- Moment-to-moment: move / drive / fight / evade.
- Mission loop: receive -> travel -> objectives -> success/failure -> reward -> save.
- Open-world loop: explore -> side activity -> money/progression -> spend.
- Law loop: crime event -> witness/report -> wanted level -> pursuit -> escape/arrest.

## 8. Systems overview (target vs. vertical slice)
| System | Full-game target | In vertical slice? |
|---|---|---|
| Player movement | Walk/run/sprint/jump/crouch/climb/swim | Walk/run/sprint/jump |
| Camera | 7 modes incl. cinematic | Third-person + vehicle chase |
| Vehicles | 11 ground categories, damage, customization | One car, enter/exit, drive |
| Traffic | Lanes, lights, avoidance, density | 5+ cars on predefined routes |
| Pedestrians | Schedules, reactions | 10+ wandering pedestrians |
| Combat | Melee, firearms, cover | No |
| Police | Wanted 0–5, pursuit, search | No |
| Missions | Data-driven, branching, heists | One linear mission |
| HUD | Full HUD, minimap, map | Objective, money, speed (basic) |
| Audio | Full soundscape, music | Basic engine/footstep/UI sounds |
| Save/load | Slots, autosave, versioning, migrations | One slot: money + mission state |
| Economy/progression | Shops, property, attributes | Mission reward only |
| Day/night, weather | Full | No |

## 9. Vertical-slice mission — "First Delivery"
1. Player spawns near a garage. 2. Mission notification appears.
3. Player walks to the car. 4. Enters it. 5. Drives to the marked destination
while traffic operates. 6. Arrives. 7. Exits. 8. Interacts with the delivery
point. 9. Completion is shown. 10. Reward is recorded. 11. Progress is saved.

## 10. Campaign structure (summary)
Act I Separate Lives (Broken Contract / Midnight Run / Digital Ghost) ->
Act II Collision -> Act III The Network -> Act IV Breaking Point ->
Act V gt_city (multi-stage finale) -> Endings: Exposure, Control, Severance,
each with distinct objectives, consequences, cutscenes, persistent completion
record and post-campaign free roam. Details are written in Phase 18.

## 11. UI/UX (summary)
Main menu, HUD, pause menu, map/minimap, settings. Presentation is separated
from gameplay logic. Details: Phase 20 (basic HUD in Phase 9.5).

## 12. Open design questions
- Character visual style (realistic vs. stylized) — affects asset cost. Decide before Phase 3 art.
- Fuel mechanic on/off — decide in Phase 15.
