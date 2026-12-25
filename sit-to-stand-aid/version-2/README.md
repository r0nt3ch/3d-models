# Sit-to-stand aid, version 2: side pump pedal (concept model)

Two-in-one chair and standing lift with a rotating footplate, non-electric.

**Maximum user weight: 100 kg.**

Model: `sit_to_stand_aid.sculta` (millimetres). Pose values are at the top of the file. Version 1, with the pump pedal at the rear, is in `../version-1/`. `PEDAL` (10 up, -15 pressed) and `FOLD` (90 folded, 0 out) pose the pump pedal.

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
| Caretaker's remote | Fold-away pump pedal beside the right base leg, and a green lowering lever on the right column. Let go and lowering stops |
| Battery, charger, control box, emergency stop | Removed |

## Safety rules, now mechanical
| Rule | How | In the model? |
|---|---|---|
| Seat tilts before it lifts | A cam on the seat hinge frees the column springs only past 10 degrees of tilt | Motion only, cam not drawn |
| No lifting unless the base legs are out | A valve at each leg end lets the oil bypass until both legs are fully out, so the pedal does nothing | Valve boxes drawn |
| Legs cannot retract with someone up | Oil pressure in the rams holds a lock pin in each leg | Not drawn |
| No lifting unless the wheels are braked | A cable from the rear brake bar holds the pump's bypass open until the brakes are on | Bar drawn, cable not drawn |
| Footplate stays locked until the knee pads are away and the arms are down | Slotted cams on the knee pad posts, and a cable from the arm hinges, block the lock lever | Cams drawn, cable not drawn |
| Carriage cannot drop in lift mode | Pull pins through both columns | Drawn |

## Gas spring sets
The springs must suit the user's weight. Three sets cover 40 to 100 kg.

| User | Each seat spring | Each column spring | Share of body weight carried |
|---|---|---|---|
| 40 to 55 kg | 210 N | 330 N | 80% down to 58% |
| 55 to 75 kg | 280 N | 390 N | 80% down to 59% |
| 75 to 100 kg | 390 N | 470 N | 80% down to 60% |

- The lightest person in each band gets the most help. The rest comes from arms and legs, 20% to 42% of body weight.
- A set that is too strong will not let a light person sit down. A set that is too weak will not help a heavy one.
- The column springs also carry the moving seat and arms, about 35 kg.
- An empty raised seat is hard to push down by hand. It goes down when the person sits on it.

## First strength check (100 kg user, mild steel, 235 MPa yield)
"One side" means the whole 100 kg lands on one arm, rail or hook. The margin is yield strength divided by stress. Target: at least 3 in normal use and 2 for one side.

| Part | Section | Margin, normal | Margin, one side |
|---|---|---|---|
| Lifting arm, outer beam | 34 x 40 x 3 tube | 7.4 | 3.7 |
| Lifting arm, sliding extension | 26 x 32 x 3 tube | 6.6 | 3.3 |
| Sling hook | 16 mm rod | 4.8 | 2.4 |
| Column | 70 x 40 x 3 tube | 12.1 | 6.1 |
| Column sleeve | 60 x 92 x 3 tube, plastic liners | not checked | not checked |
| Base leg at the column | 40 x 40 x 3 tube | 4.7 | 2.3 |
| Base leg extension | 32 x 32 x 3 tube | 7.4 | 3.7 |
| Seat carriage rail | 26 x 40 x 2 tube | 7.5 | 3.8 |
| Spring cross bar | 28 x 26 x 3 tube | 3.3 | 3.3 |
| Seat hinge bar | 22 mm rod | 4.2 | 4.2 |
| Knee pad post (300 N per knee assumed) | 30 x 4 round tube | 4.1 | 2.0 |
| Footplate carrier | 8 mm plate | 8.7 | 5.4 |
| Backrest tubes | 26 x 3 round tube | 4.4 | 2.2 |
| Pump pedal lever (one side = a 100 kg caretaker standing on it) | 14 x 32 bar | 7.9 | 2.0 |

The lifting arms and hooks were too thin before this check and were made bigger. These are hand formulas (`tools/strength.py`). Welds, pin holes, fatigue, castors and sudden drops are not covered. The model draws tubes as solid bars, so take wall thickness from this table.

## Other first-pass numbers (static, level floor, 100 kg user)
| Check | Result |
|---|---|
| Device weight in steel | about 76 kg, estimated part by part with 10% for welds and bolts |
| Lifting from bed, legs out | at least 30 deg from tipping forward, 22 deg sideways |
| Lifting from bed, legs not out | 9 deg from tipping forward: too little, so the pump must stay blocked |
| Turning, legs out | at least 31 deg forward, 22 deg sideways |
| Chair mode, raised | 24 deg forward, 26 deg sideways |
| Each arm ram | 1.2 kN normal (25 bar in a 25 mm bore), 2.4 kN one side |
| Pump strokes, bed to standing | about 15 at 250 N (25 kg) pedal force, if the arms carry the whole weight |
| Body clearance through the turn | 12 mm or more, checked every 15 degrees for one 1.62 m figure (torso, legs and shoes) |

## One caretaker: pump and steady
The pedal sits beside the right base leg, next to the person. Folded, it adds nothing to the 71 cm width. Out, it sticks out 7 cm more.

Checked with a 1.62 m caretaker figure, left foot on the pedal and both hands on the person's upper back:
- They can reach through the whole lift. At the start they have to lean about 28 degrees with arms almost straight. From halfway up it is an easier 12 degree lean.
- Their left forearm passes about 1 cm from the rising handrail partway up, so they need to keep that hand high.
- The pedal is on the right side only, so the device needs about 60 cm of free floor on that side.

## Who should not use it
- Anyone over 100 kg.
- Alone: anyone who cannot supply 20% to 42% of the effort, or cannot squeeze the lever.
- The turn: anyone who cannot stand steadily holding a rail. Nothing holds the person up during the turn.

## Before anyone uses a prototype
A full structural analysis including welds, a check against the full ISO 10535 text (patient hoists), load and leak testing with weights, a check of every interlock, and review by a physiotherapist.

The sling is shown only in the previews and video, not in the GLB, STL or source file.
