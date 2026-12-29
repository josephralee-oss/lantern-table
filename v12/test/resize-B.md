# Re-size of 29 December 2026, batch B

Foes pass through each other (`OPT = {}` in `dev/sim/mapsim.py`, checked before sizing). 4 heroes. Check numbers are heroes down a mission over 3,000 missions a setting, for the party expected at the step, against targets 0.5 / 1.5 / 3.0. The plain check is the simulator's own party on the page with no raise.

| Map | Hero level | Campaign step | Old raise | New raise | Check at 600 / 1000 / 1450 | Plain check | Sizing factors | Minutes |
|---|---|---|---|---|---|---|---|---|
| The Giant's Pantry (pantrymap@4) | 4 | 2.6 (page serves 2.4b and 2.6) | 310 | 325 | 0.96 / 1.44 / 2.98 | 0.57 / 1.43 / 3.16 | 4.16, 2.96, 3.45 | 18 |
| The Mole King's Mine (mine@4) | 4 | 2.6 (page serves 2.4b and 2.6) | 305 | 380 | 1.11 / 1.47 / 3.10 | 0.58 / 1.58 / 2.76 | 5.46, 2.60, 3.29 | 14 |
| The Giant's Pantry (pantrymap@3) | 3 | 2.3 | 220 | 210 | 0.79 / 1.49 / 2.68 | 0.69 / 1.92 / 3.02 | 4.03, 2.03, 3.85 | 13 |
| The Mole King's Mine (mine@3) | 3 | 2.3 | 250 | 230 | 0.58 / 1.63 / 2.98 | 0.64 / 1.52 / 2.90 | 5.50, 1.84, 3.81 | 14 |
| The Talking Map Shop (mapshop@3) | 3 | 2.2 | 90 | 70 | 0.75 / 1.45 / 3.03 | 0.53 / 1.53 / 2.91 | 4.37, 2.05, 3.77 | 13 |

Minutes are computer time a map; the maps ran two at a time and the whole batch took 46 minutes. All five maps are done. Candidates tried and the raise curves are in `dev/sim/resize29/<name>@<hero level>.json`.

Candidates tried (raise: check at 600 / 1000 / 1450):

- pantrymap@4: 365: 1.07 / 1.44 / 3.09. 325: 0.96 / 1.44 / 2.98.
- mine@4: 370: 1.11 / 1.37 / 3.10. 380: 1.11 / 1.47 / 3.10.
- pantrymap@3: 210: 0.79 / 1.49 / 2.68. 165: 0.72 / 1.39 / 2.59.
- mine@3: 230: 0.58 / 1.63 / 2.98. 245: 0.58 / 1.67 / 2.98.
- mapshop@3: 70: 0.75 / 1.45 / 3.03 (both candidates rounded to 70, so one check).

Went wrong or looked odd:

- **Easy runs high at hero level 4.** The Mole King's Mine at 600 costs 1.11 heroes down, 0.61 over the target and outside the 0.5 allowed in make-a-map step 5. The Giant's Pantry at 600 costs 0.96, just inside. Both plain checks at 600 are fine (0.58 and 0.57), so it is the Normal raise being used for Easy, not the sizing.
- **The Giant's Pantry at hero level 4: the two candidates tied.** 365 and 325 gave the same middle number to every decimal place (1.4353), because both land on the same flat stretch of the curve. I kept 325 because its outer numbers are nearer the targets.
- **The Giant's Pantry at hero level 3: the plain check at 1000 is 1.92,** 0.42 over. The step check at 1000 is 1.49, so the page is right for the step-2.3 party, but the plain curve has a flat stretch there (plain ratings 800 to 1100 all map to almost the same fight).
- **The Mole King's Mine at hero level 3: the middle number is 1.63,** within 0.2 but the furthest off of the five.
- **The Mole King's Mine at hero level 4 did not get lighter.** Its raise went up from 305 to 380, and Old Slurp at rating 1000 goes from 199 to 222 hit points. Old Clatter's fight is slightly lighter. The Giant's Pantry at hero level 4 did get lighter, as expected.
- No map needed the extra tries 25 either side.
- `maplint.py`: giants-pantry.md ok, mole-kings-mine.md ok, talking-map-shop.md fails with 3 errors, none about the rating page (a furnishing on a Blocked square in A2, and two traps on starting squares).
- No script errors.
