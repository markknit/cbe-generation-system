# phys_1_1 Pressure (Physics_Pressure_v1) - coverage audit

Codes: M1 amount/depth, M2 downwards only, M3 density ignored, M4 air no weight, M5 suction pulls, M6 air pressure vs height, M7 pressure used up, M8 force=pressure/equal force, SF, calc.
Note: Teacher Guide cites L4-L9 (unit had 9 lessons then); current module has 7 lessons. The lesson column below uses current L1-L7; the guide's lesson refs are stale.

| Lesson | Big idea(s) | Status | Code(s) / item(s) | Note |
|---|---|---|---|---|
| L1 What is pressure, P=F/A (knives, brick) | Same force on a smaller area gives greater pressure; pressure is not force | UNCOVERED (M8 partial) | M8 only in piston context (Q6) | No item on area effect (sharp vs blunt, snowshoe, camel foot). M8 tests "pressure = force" only for pistons |
| L2 Liquid pressure and depth (dam wall) | Pressure increases with depth | COVERED | M1, M2; Q1a-c, Q7 | Strong |
| L3 Depth, density, direction | Density raises pressure; same in all directions; not container shape/amount | COVERED | M1, M2, M3; Q2a-c, Q1a iii, Q7 | Container shape part covered only through Q7 (amount, not shape) |
| L4 P = rho g h | Apply formula; area cancels so width is irrelevant | COVERED (calc) / M1 | calc; Q3a,b; M1 Q7 | calc codes name g, cm->m, divide-by-h errors |
| L5 Atmospheric pressure | Air has weight, pushes in all directions; not suction; decreases with height | COVERED | M4, M5, M6; Q4, Q5 | Good |
| L6 Pascal's principle | Pressure transmitted equally; force scales with area | COVERED | M7, M8; Q6a-c | Good |
| L7 Applications, final explanation | Siphon/pump (air pushes), knife final explanation | UNCOVERED (peripheral) | SF is generic | Knife idea = L1 gap; siphon/pump are applications of M5 |

## Uncovered ideas worth a code
- Pressure depends on area as well as force: learner thinks same force always gives same effect, or a sharp knife cuts only because it is "harder/stronger" (central to the unit's anchoring phenomenon).
- Pressure is the same thing as force (only half-captured by M8 inside the piston item).
- Not worth a code: siphon, pump, area unit conversion cm2->m2 (calc names it but no item has area).

## Codes with no item
None. (calc item names cm2->m2 in the guide but no question has an area conversion.)

## Items per code (option/line count)
M1 12, M2 5, M3 4, M4 3, M5 4, M6 5, M7 4, M8 4, SF 9, calc 6.

## Judgement
1 NEW code needed (M9: pressure ignores area / same force = same pressure). Carry it by replacing Q3 (calc, 2 points, single skill) or merging into Q6 or Q7: e.g. rewrite Q6's pressure-vs-force line, or turn Q3a/b into a "same force, two contact areas" item. Everything else is adequately covered.
