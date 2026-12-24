# Stair-climbing standing electric wheelchair, version 3 (concept model)

Source: `stair_climbing_wheelchair.sculta` (millimetres). Pose values are at the top of the file.
Rebuild: `npx sculta-3d eval --scene --smooth 35 --out out.glb,out.stl stair_climbing_wheelchair.sculta`

Designed for straight stairs with large landings. Plan: https://claude.ai/artifact/M8xwdNTqYKJQuEZfdFFvkA
Two earlier versions are not included in this repo: version 1 (split tracks, big wheels in front) and version 2 (thin wheel arms, weight not yet added up).

## What changed from version 2
- The rear wheel arms are now 14 x 70 mm alloy steel. The 11 x 52 mm arms would have been stressed right up to the strength of that steel.
- Each arm has its own lever and linear actuator, set into slots in the base.
- The track motors, batteries and electronics are placed at the back of the base.
- The seat leans back 20 degrees on stairs instead of 15.
- The chair is 694 mm wide instead of 684 mm.

## Poses (values not listed stay at their defaults)
| Pose | Values | File |
|---|---|---|
| Driving, seated | all defaults | `chair_drive.glb`, `.stl` |
| Standing | SEAT 80, BACK 2, FOOT 20, KNEE 42 | `chair_standing.glb` |
| Lifting from bed | FOOT 2, TURN 180, KNEE 42, ARM 32, ARMX 280 | `chair_bed_lift.glb` |
| Seat raised to meet the person | SEAT 22, LIFT 85, FOOT -83 | `chair_seat_raised.glb` |
| On a 37 degree stair | SHIFT 200, LEAN 20, FOOT 135, LIFT 75, WHEEL -12, CASTOR 90, PITCH 37.23 | `chair_stairs.glb` |

## Going up
1. Reverse to the first step. The footplate and seat rise and the front castors lift.
2. The rear wheel arms push down, which raises the back of the tracks above the first step.
3. Reverse until the tracks are over the step. The wheel arms lift and the tracks take the weight.
4. Climb backwards, facing down. The base tilts to the stair angle and the seat stays leaned back.
5. Near the top the rear wheels swing down to the landing, then lower the chair as it rocks over the top edge.
6. Roll back onto the landing. The castors come down.

## Rules the control system must enforce
- Seat raised 75 mm and slid back no more than 100 mm until the base is tilted: otherwise the seat frame or footplate hits the base.
- Wheels stay down until the tracks rest on the first step, and reach the landing before the chair rocks over the top edge.
- No bed lift unless the footplate is pressed on the floor.
- No standing or turning on stairs.

## Weight, part by part
| Part | kg | Basis |
|---|---|---|
| Track side plates and spacers | 8.2 | 5 mm aluminium plates cut to the model outline |
| Track belts and lugs | 4.8 | model volume, rubber |
| Track sprockets, rollers, bearings | 5 | estimate |
| Track motors, gearboxes and brakes | 12 | two motors, each able to hold alone |
| Rear wheels and tyres | 7 | estimate |
| Rear wheel motors with brakes | 6.2 | 3.1 kg each, wheelchair motor listing |
| Rear wheel arms and pivots | 11 | 70 x 14 mm alloy steel arm plus shaft, lever, bearings |
| Rear wheel arm actuators | 10 | two 10 kN actuators, 5 kg each assumed |
| Front castors, posts and lifts | 8.5 | model volume plus two small actuators |
| Base frame and covers | 14 | 3 mm aluminium shell plus ribs |
| Batteries, two | 12.5 | two separate 24 V packs, about 45 Ah in all, assumed |
| Lift column, slide and tilt drives | 18 | estimate |
| Seat frame, pan and cushion | 8.5 | model volume, hollow sections |
| Standing actuators | 8 | estimate |
| Backrest and headrest | 9 | model volume, hollow sections, foam |
| Lifting arms and actuators | 12.5 | estimate, two actuators |
| Footplate and turntable | 10 | aluminium disc and carrier, lock, lift |
| Knee pads and arms | 3 | model volume |
| Controls, wiring, sensors | 9 | estimate |
| Step-edge catch, not modelled | 6 | allowance |
| Sum | 183 | |
| With a 15% allowance for what is missing | 211 | used in the numbers below |

Most rows are estimates, so the total could easily be 20 kg off.

## Rear wheel arms, 150 kg user
| Item | Value |
|---|---|
| Most the rear wheels carry | 2,470 N, while lifting the back at the first step |
| Torque on both arms together | 872 Nm |
| Design case | one arm carries everything, with 1.5 times the load for jolts and a side push of 30% |
| Stress in the 14 x 70 mm arm | about 296 MPa; needs steel of about 650 MPa yield, such as quenched and tempered 4140, for a factor of 2.2 |
| Pivot shaft, 48 mm | about 60 MPa in torsion |
| Lever and actuator travel | 90 mm lever, 115 mm of travel |
| Actuator force if one arm carries everything | 9.8 kN without jolts, about half that when both work |

A 10 kN actuator such as the LINAK LA36 fits on paper: its data sheet gives 10 kN push, at least 13 kN self-locking and about 7 mm/s at full load. With jolts the one-arm case reaches 14.7 kN, more than it can hold. So a mechanical lock pin must take the load while driving, and the arms may move only at slow speed. If one arm fails, the chair leans to that side until the track lands.

## Tipping margins (degrees before it tips, standing still on level floor or a 37 degree stair)
211 kg chair, 120 kg user (150 kg in brackets).
| Situation | Margin |
|---|---|
| Driving, seated, forward | 45 (43) |
| Driving, seated, backward | 35 (35) |
| Standing, forward | 30 (27) |
| Standing, sideways | 27 (25) |
| Lifting from bed, footplate on the floor | 43 (38) |
| Lifting from bed, footplate off the floor | 24 (18) |
| First step and tilting, down the stairs | 27 (26) |
| Climbing, down the stairs | 15 (14) |
| Climbing, user leaning 150 mm forward | 10 |
| Climbing, up the stairs | 14 (13) |
| Rocking over the top edge, down the stairs | 14 (14) |
| Rocking over the top edge, user leaning 150 mm forward | 10 |

These replace the version 2 numbers (16 climbing, 17 at the top edge), which used rough lumped weights and were too kind. They are still hand calculations with estimated weights. They leave out braking, bumps, track slip and worn steps.

## Collision check
60 moments of each sequence (bed, standing, stairs) were checked. No chair part hits another part, the stairs or the furniture. Joined neighbouring parts are not compared. The mannequin does press into the knee pads, cushions and armrests, because it is a rigid shape. The rear wheels pass the first step with only about 10 mm to spare, so the stopping distance needs a sensor.

## Not done
- Only the rear wheel arms, their pivot shaft and actuators have a first hand calculation. There is no fatigue, weld, bearing or computer strength analysis, and the tracks, frame, motors and brakes are not sized.
- The safety catch that grips the step edge if a track fails is in the plan but not in this model.
- Wiring, covers, battery detail and the drive inside the tracks are not modelled.
- Person, sling, chest strap, bed, shelf and stairs appear only in the previews.
- Not for use by a person. It needs analysis, dummy-weight tests with a safety line, ISO 7176-28 testing and clinical review first.
