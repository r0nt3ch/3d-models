# Two-in-one sit-to-stand aid with rotating footplate: non-electric version (concept model)

Model: `sit_to_stand_aid.sculta` (millimetres). Pose values are at the top of the file. An earlier powered version is not included in this repo.

| Pose | LIFT | TILT | ARM | ARMX | LEGX | PLATE | KNEE | TURN |
|---|---|---|---|---|---|---|---|---|
| Chair, seated | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Chair, raised (1.62 m user) | 150 | 22 | 0 | 0 | 0 | 0 | 0 | 0 |
| Lift, start | 220 | 22 | 0 | 170 | 240 | 480 | 68 | 0 |
| Lift, standing | 220 | 22 | 54 | 170 | 240 | 480 | 68 | 0 |
| Turning, halfway | 220 | 22 | 0 | 170 | 240 | 480 | 0 | 90 |
| Seated, feet on footplate | 0 | 0 | 0 | 0 | 240 | 480 | 0 | 180 |

Rebuild: `npx sculta-3d eval --scene --smooth 35 --out out.glb,out.stl sit_to_stand_aid.sculta`

## What replaced the electrics
| Was | Now |
|---|---|
| Seat tilt motor | Two lockable gas springs under the seat |
| Column lift motors | One lockable gas spring behind each column, plus a pull pin for height |
| Arm motors | Two small hydraulic rams, fed by one foot pedal with two equal pistons so both arms rise together |
| Armrest buttons | Green squeeze lever under the right grip. Let go and the seat locks at that height |
| Caretaker's remote | Pump pedal, and a green lowering lever on the push handle. Let go and lowering stops |
| Battery, charger, control box, emergency stop | Removed |

## Safety rules, now mechanical
| Rule | How | In the model? |
|---|---|---|
| Seat tilts before it lifts | A cam on the seat hinge frees the column springs only past 10 degrees of tilt | Motion only, cam not drawn |
| No lifting unless the base legs are out | A valve at each leg end lets the oil bypass until both legs are fully out, so the pedal does nothing | Valve boxes drawn |
| Legs cannot retract with someone up | Oil pressure in the rams holds a lock pin in each leg | Not drawn |
| No lifting unless the wheels are braked | A guard on the rear brake bar covers the pump pedal until the brakes are on | Bar drawn, guard not drawn |
| Footplate stays locked until the knee pads are away and the arms are down | Slotted cams on the knee pad posts, and a cable from the arm hinges, block the lock lever | Cams drawn, cable not drawn |
| Carriage cannot drop in lift mode | Pull pins through both columns | Drawn |

## Gas spring sizes
Springs must match the user's weight. These take about 70% of body weight, and the person supplies the rest with arms and legs.

| User | Each seat spring | Each column spring |
|---|---|---|
| 50 kg | 230 N | 260 N |
| 75 kg | 340 N | 350 N |
| 100 kg | 450 N | 430 N |
| 125 kg | 570 N | 520 N |
| 150 kg | 680 N | 600 N |

- Springs that are too strong will not let a light person sit down. Springs that are too weak will not help a heavy one.
- An empty raised seat is hard to push down by hand. It goes down when the person sits on it.

## First-pass numbers (static, level floor, 150 kg user, 42 kg assumed device weight)
| Check | Result |
|---|---|
| Lifting from bed, legs out | at least 16 deg from tipping forward, 19 deg sideways |
| Turning, legs out | at least 21 deg forward, 19 deg sideways |
| Lifting from bed, legs not out | tips forward |
| Chair mode, raised | 16 deg forward, 22 deg sideways |
| Each arm ram | up to 2.0 kN, about 40 bar in a 25 mm bore |
| Pump strokes, bed to standing | about 23 at 250 N (25 kg) pedal force, if the arms carry the whole weight |
| Body clearance through the turn | 12 mm or more, checked every 15 degrees for one 1.62 m figure (torso, legs and shoes) |

These are not a stress analysis, and no part has been sized for strength.

## Who should not use it
- Alone: anyone who cannot supply about 30% of the effort, or cannot squeeze the lever.
- The turn: anyone who cannot stand steadily holding a rail. Nothing holds the person up during the turn.

## Before anyone uses a prototype
Structural analysis, a check against the full ISO 10535 text (patient hoists), load and leak testing with weights, a check of every interlock, and review by a physiotherapist.

The sling is shown only in the previews, not in the GLB, STL or source file.
