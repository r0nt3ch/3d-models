"""First-pass strength, weight, spring and tipping check for the sit-to-stand aid.

Hand formulas (beam bending, torsion, buckling), mild steel with 235 MPa yield.
"Normal": 100 kg user, load shared by both sides.
"One side": the whole 100 kg lands on one arm, one rail or one hook.
Not a finite element analysis: welds, holes, fatigue and local buckling are not covered.
"""
import math

G, USER, YIELD, E = 9.81, 100, 235, 210e3
W = USER * G


def box_z(b, h, t):
    """Section modulus (mm3) of a rectangular tube, bending over height h."""
    return (b * h**3 - (b - 2 * t) * (h - 2 * t) ** 3) / (6 * h)


def tube_z(d, t):
    return math.pi * (d**4 - (d - 2 * t) ** 4) / (32 * d)


def rod_z(d):
    return math.pi * d**3 / 32


def stress(m_nmm, z, torque=0.0, zp=1.0):
    return math.hypot(m_nmm / z, math.sqrt(3) * torque / zp)


rows = []


def add(name, section, normal, one_side):
    rows.append((name, section, normal, one_side))


# Lifting arm: hinge at 0, ram at 190 mm, outer beam ends at 292 mm, sling hook at 465 mm
half, hook = W / 2, 480
for label, z, at in (("Lifting arm, outer beam", box_z(34, 40, 3), 190), ("Lifting arm, sliding extension", box_z(26, 32, 3), 292)):
    m = half * (hook - at)
    add(label, "34 x 40 x 3 tube" if at == 190 else "26 x 32 x 3 tube", m / z, 2 * m / z)
old = [2 * half * (hook - 190) / box_z(34, 24, 2), 2 * half * (hook - 292) / (24 * 16**2 / 6)]
# Sling hook: 16 mm rod, load up to 40 mm off the stem
add("Sling hook", "16 mm rod", half * 40 / rod_z(16), W * 40 / rod_z(16))
# Column: sling load acts 452 mm in front of it
add("Column", "70 x 40 x 3 tube", half * 452 / box_z(40, 70, 3), W * 452 / box_z(40, 70, 3))
# Base leg, lift mode: axles at x = -322 and 658, load at x = 432, column at x = -20
r_front = half * (432 + 322) / 980
add("Base leg at the column", "40 x 40 x 3 tube", r_front * 678 / box_z(40, 40, 3), 2 * r_front * 678 / box_z(40, 40, 3))
add("Base leg extension", "32 x 32 x 3 tube", r_front * 258 / box_z(32, 32, 3), 2 * r_front * 258 / box_z(32, 32, 3))
# Carriage rail: person perched on the seat front edge
add("Seat carriage rail", "26 x 40 x 2 tube", half * 169 / box_z(26, 40, 2), W * 169 / box_z(26, 40, 2))
# Cross bar holding the seat springs: springs locked, whole weight on the seat
f = W * 250 / 190
m, t = 0.83 * f * 474 / 4, 0.56 * f * 184 / 2
s = stress(m, box_z(28, 26, 3), t, 2 * 25 * 23 * 3)
add("Spring cross bar", "28 x 26 x 3 tube", s, s)
add("Seat hinge bar", "22 mm rod", W * 474 / 8 / rod_z(22), W * 474 / 8 / rod_z(22))
# Knee post: assumed 300 N per knee, 330 mm up, 167 mm out
zp = tube_z(30, 4)
add("Knee pad post", "30 x 4 round tube", stress(300 * 330, zp, 300 * 167, 2 * zp), stress(600 * 330, zp, 600 * 167, 2 * zp))
# Footplate carrier plate, 8 mm, spanning between the base legs
z = 260 * 8**2 / 6
add("Footplate carrier", "8 mm plate", half * 153 / z, half * 153 * 1.6 / z)
add("Backrest tubes", "26 x 3 round tube", 100 * 600 / tube_z(26, 3), 200 * 600 / tube_z(26, 3))

# Pump pedal lever: 250 N pumping, or a 100 kg caretaker standing on it
z = 14 * 32**2 / 6
add("Pump pedal lever", "14 x 32 bar", 250 * 284 / z, W * 284 / z)

print(f"{'part':32}{'section':20}{'normal':>12}{'one side':>16}")
for n, sec, a, b in rows:
    print(f"{n:32}{sec:20}{a:5.0f} MPa x{YIELD / a:4.1f}{b:6.0f} MPa x{YIELD / b:4.1f}")
print("before this change, one side: outer beam %.0f MPa, extension %.0f MPa" % tuple(old))

# Arm rams through the travel
PX, PZ, BX, BZ = -50, 640, 55, 381
peak, work, prev = 0, 0, None
for i in range(0, 55):
    a = math.radians(i)
    qx, qz = PX + 190 * math.cos(a) + 32 * math.sin(a), PZ + 190 * math.sin(a) - 32 * math.cos(a)
    length = math.hypot(qx - BX, qz - BZ)
    ux, uz = (qx - BX) / length, (qz - BZ) / length
    lever = abs((BX - PX) * uz - (BZ - PZ) * ux)
    force = half * (465 * math.cos(a) - 52 * math.sin(a)) / lever
    if i in (0, 54):
        print(f"ram at {i} deg: length {length:.0f}, lever {lever:.0f}")
    peak = max(peak, force)
    if prev:
        work += (force + prev[1]) * (length - prev[0]) / 1000
    prev = (length, force)
print(f"arm ram {peak:.0f} N normal ({peak / 491 * 10:.0f} bar), {2 * peak:.0f} N one side")
print(f"rod buckling load {math.pi**2 * E * math.pi * 16**4 / 64 / 389**2:.0f} N")
print(f"pump strokes {work / (250 * 0.12 * 0.8):.0f} at 250 N, 120 mm")

# Weight, steel at 7.85e-6 kg/mm3: (name, volume mm3, moves with seat)
RHO = 7.85e-6


def area(b, h, t):
    return b * h - (b - 2 * t) * (h - 2 * t)


def rarea(d, t):
    return math.pi * (d**2 - (d - 2 * t) ** 2) / 4


steel = [
    ("base legs and rear bar", (2 * 730 + 544) * area(40, 40, 3), 0), ("leg extensions", 920 * area(32, 32, 3), 0),
    ("columns", 880 * area(40, 70, 3), 0), ("column plates", 2 * 150 * 44 * 14, 0),
    ("sleeves", 806 * area(60, 92, 3), 1), ("carriage rails", 960 * area(26, 40, 2), 1),
    ("cross bars", 948 * area(28, 26, 3), 1), ("hinge bar", 500 * math.pi * 11**2, 1),
    ("spring hanger", 2 * 58 * 188 * 8, 1), ("arm beams", 568 * area(34, 40, 3), 1), ("arm extensions", 472 * area(26, 32, 3), 1),
    ("rear arm brackets and cheeks", 280 * area(34, 34, 3) + 4 * 46 * 68 * 6, 1), ("back tubes, handle", 2 * 620 * rarea(26, 3) + 400 * rarea(32, 2), 1),
    ("knee posts and arms", 700 * rarea(30, 4) + 320 * 16 * 26, 0), ("footplate carrier", 260 * 452 * 8 * 0.6, 0),
    ("footplate hangers", 2 * 60 * (126 + 52) * 6, 0),
]
other = [("footplate disc, 10 mm aluminium", math.pi * 208**2 * 10 * 2.7e-6, 0), ("bearing and lock", 1.2, 0), ("castors, 4", 3.6, 0),
         ("pump, oil, hoses, pedal", 5.0, 0), ("arm rams, 2", 2.4, 1), ("gas springs, 4", 1.6, 1), ("seat pan (plywood) and cushions", 5.0, 1),
         ("grips, levers, pins, pads, guards", 3.5, 1)]
total = moving = 0
for n, v, mv in [(n, v * RHO, mv) for n, v, mv in steel] + other:
    total += v
    moving += v * mv
    print(f"  {n:36}{v:5.1f} kg")
print(f"weight {total:.0f} kg, with 10% for welds and bolts {total * 1.1:.0f} kg; moves with the seat {moving * 1.1:.0f} kg")

print("spring sets: user range, carried kg, seat spring each N, column spring each N, share carried at light and heavy end")
for lo, hi in ((40, 55), (55, 75), (75, 100)):
    c = 0.8 * lo
    print(lo, hi, round(c), round(c * G * 250 / 190 / 2, -1), round((c + moving * 1.1) * G / 2, -1), f"{c / lo:.0%} {c / hi:.0%}")
