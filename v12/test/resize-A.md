# Re-size of 29 December 2026, batch A

Five fight pages re-sized with foes passing through each other (`OPT = {}` in `dev/sim/mapsim.py`, checked before the run). All five are done. Hero level 4, 4 heroes throughout. Checks are heroes down in a mission for the party expected at the step, 3,000 missions a setting.

| Map | Hero level | Campaign step | Old raise | New raise | Check at 600 / 1000 / 1450 (target 0.5 / 1.5 / 3.0) | Plain check | Sizing factors (main, climax, optional) | Minutes |
|---|---|---|---|---|---|---|---|---|
| The Stargazer's Tower (`stargazer`) | 4 | 2.5 | 295 | 355 | 0.99 / 1.51 / 2.89 | 0.63 / 1.47 / 3.01 | 4.138, 1.810, 3.140 | 18 |
| The Hollow Moon Circus (`circus`) | 4 | 2.6 | 355 | 260 | 0.75 / 1.50 / 2.65 | 0.64 / 1.52 / 2.98 | 2.985, 2.597, 3.154 | 17 |
| The Clockwork Informant (`clockwork`) | 4 | 2.5 | 410 | 295 | 0.75 / 1.52 / 2.62 | 0.65 / 1.25 / 2.97 | 3.599, 1.751, 3.529 | 20 |
| The Talking Map Shop (`mapshop`) | 4 | 2.5 | 390 | 375 | 1.03 / 1.67 / 2.92 | 0.68 / 1.51 / 2.85 | 4.126, 2.621, 3.462 | 13 |
| The Library of Lost Things (`library`) | 4 | 2.5 | 265 | 270 | 0.83 / 1.50 / 2.77 | 0.62 / 1.52 / 3.33 | 3.453, 2.953, 3.534 | 12 |

Candidates tried (raise: 600 / 1000 / 1450). The first is the Normal 1000 figure rounded to 5, the second the average of the Normal rows from 900 to 1100 rounded to 5.

| Map | Normal 1000 candidate | Average candidate | Kept |
|---|---|---|---|
| stargazer | 290: 0.80 / 1.48 / 2.15 | 355: 0.99 / 1.51 / 2.89 | 355 |
| circus | 200: 0.61 / 1.51 / 2.60 | 260: 0.75 / 1.50 / 2.65 | 260 |
| clockwork | 295: 0.75 / 1.52 / 2.62 | 365: 0.79 / 1.63 / 2.69 | 295 |
| mapshop | 340: 1.03 / 1.67 / 2.82 | 375: 1.03 / 1.67 / 2.92 | 375 |
| library | 250: 0.83 / 1.53 / 2.77 | 270: 0.83 / 1.50 / 2.77 | 270 |

Minutes are computer time for the map: factors, curve, step curve, raise checks and plain check. The factors and curves ran two maps at a time, so the whole batch took about 65 minutes.

## Went wrong or looked odd

- **No middle number missed by more than 0.2**, so no extra raises were tried on any map.
- **mapshop, the middle is the furthest off: 1.67.** Both candidates gave the same middle number (1.67) and the same 600 number (1.03), so the rule did not separate them. I kept 375 because its 1450 number is nearer 3.0 (2.92 against 2.82). A lower raise might bring the middle nearer 1.5, but 1.67 is inside the 0.2 limit, so the method did not call for more tries. Its 600 number, 1.03, is 0.53 over target, just outside the "within 0.5" that make-a-map.md step 5 calls acceptable.
- **stargazer, the two candidates were nearly tied in the middle** (1.48 and 1.51). 355 was kept as the nearer by 0.01; it is also much nearer at 1450 (2.89 against 2.15) but worse at 600 (0.99 against 0.80). The raise went up from 295 to 355 although the fights got easier to move in, because the Normal rows jump: 292 at 1000 and 447 at 1050.
- **clockwork, the plain check is low in the middle: 1.25** against a target of 1.5 (the simulator's own party, no raise). The step party check is fine (1.52).
- **library, the plain check is high at 1450: 3.33.** The step party check at 1450 is 2.77.
- **Easy runs high everywhere** (0.75 to 1.03 against 0.5), as expected, because Easy uses the Normal raise.
- **circus, the raise hardly matters in the middle:** 200 and 260 check at 1.51 and 1.50.
- **Foe counts:** nothing strange seen. Followers go from 3 or 4 up to 5 with rating; mapshop has 5 followers in every row of F1 and F2, and clockwork has 5 tin soldiers in every row of F1.
- **maplint:** `stargazers-tower.md`, `hollow-moon-circus.md` and `clockwork-informant.md` pass with warnings only. `talking-map-shop.md` and `library-lost-things.md` fail on older errors (traps on starting squares, a furnishing on a blocked square, the library's header line). No line from any of the five mentions a hero level 4, 4 hero rating page.
- **Script errors:** none.
- The Part 4 "Combat difficulty" sections of `stargazers-tower.md` and `hollow-moon-circus.md` now carry the new numbers and say foes pass through each other. Nothing else in those two files was changed.
- Not committed, as instructed: `dev/sim/cal2.json`, `dev/sim/curves2.json`, `dev/sim/steptest/`. The new entries are in `dev/sim/resize29/<name>@4.json`.
