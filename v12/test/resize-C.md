# Re-size of 29 December 2026, batch C

Foes pass through each other (`OPT = {}` in `dev/sim/mapsim.py`, checked before starting). 4 heroes. Check numbers are heroes down in a mission for the party expected at the step, 3,000 missions a setting. Minutes are computer time on two cores, with the maps sharing the cores.

| Map | Hero level | Campaign step | Old raise | New raise | Check at 600 / 1000 / 1450 (target 0.5 / 1.5 / 3.0) | Plain check | Sizing factors (F1, F2, F3) | Minutes |
|---|---|---|---|---|---|---|---|---|
| The Library of Lost Things (library) | 3 | 2.2 | 90 | 80 | 0.78 / 1.54 / 2.75 | 0.56 / 1.65 / 3.05 | 4.028, 2.612, 4.079 | 21 |
| The Giant's Pantry (pantrymap) | 2 | 2.1 | 80 | 30 | 0.56 / 1.64 / 2.73 | 0.56 / 1.45 / 3.01 | 3.564, 2.294, 3.708 | 16 |
| The Mole King's Mine (mine) | 2 | 2.1 | 60 | 30 | 0.59 / 1.65 / 2.87 | 0.58 / 1.37 / 3.08 | 4.877, 1.887, 3.751 | 14 |
| The Valley Road (valley) | 2 | 1.3 | 25 | 70 | 0.72 / 1.46 / 3.20 | 0.61 / 1.42 / 3.14 | 2.938, 1.572, 3.463 | 12 |
| The Ridge (ridge) | 2 | 1.3 | 10 | 40 | 0.56 / 1.48 / 2.89 | 0.58 / 1.54 / 2.99 | 3.576, 2.300, 2.020 | 23 |

Candidates tried (raise: check at 600 / 1000 / 1450). The first of each pair is "Normal 1000" rounded to 5, the second the average of Normal 900 to 1100 rounded to 5.

- library, step 2.2: 105: 0.78 / 1.61 / 3.08. 80: 0.78 / 1.54 / 2.75. Kept 80.
- pantrymap, step 2.1: 30: 0.56 / 1.64 / 2.73. 50: 0.56 / 1.64 / 3.23. Kept 30.
- mine, step 2.1: 30: 0.59 / 1.65 / 2.87. 40: 0.58 / 1.65 / 2.87. Kept 30.
- valley, step 1.3: 70: 0.72 / 1.46 / 3.20. 50: 0.67 / 1.42 / 3.13. Kept 70.
- ridge, step 1.3: 40: 0.56 / 1.48 / 2.89. 20: 0.59 / 1.48 / 2.95. Kept 40.

All five maps are done. No extra raises were needed: every middle number was within 0.2 of 1.5 on the first two candidates.

## Odd or wrong

- **These pages did not get easier.** The old pages in this batch were dated 17 December, before the spell of foes blocking, so they were already sized with foes passing. The sizing factors hardly moved for four maps (library F1 4.034 to 4.028, valley F1 2.943 to 2.938, mine F1 4.885 to 4.877; pantrymap F1 fell from 3.940 to 3.564). The Ridge moved the other way: F1 3.139 to 3.576, F3 1.824 to 2.020, and with the raise going from 10 to 40 its page is now noticeably harder (a fifth rock-hurler arrives at rating 862, where the old page had it at 1060). The Valley Road page is also harder than before (raise 25 to 70). Worth a look before trusting these two.
- **Three ties.** For pantrymap, mine and ridge both candidates gave the same middle number (1.64, 1.65, 1.48), so the rule "nearer 1.5" could not choose. I kept the "Normal 1000" candidate each time, as the guide says to start with it.
- **Pantrymap and mine sit at the edge:** middle numbers 1.64 and 1.65, inside the 0.2 allowed but only just, and the same at both raises. Their plain checks are 1.45 and 1.37, so the step party is being hit harder than the raise curve said.
- **Library:** Easy is high (0.78 against 0.5, the same at both raises) and Hard low (2.75). Both are inside the 0.5 the guide accepts. Its plain check middle number is 1.65, which is high for a plain page.
- The raise curves jump about a good deal from one rating to the next (mine Normal: 95 at 900, 28 at 1000, -2 at 1050), so the raises here are good to about 25 either way.
- Rows are not always in order of toughness within a foe count: on The Ridge F1 the 623 row has fewer hit points a foe than the 587 row because it adds a fourth rock-hurler. The old page did the same; it is how the page maker works.
- `maplint.py`: no errors mention the new pages. One warning does: `the-ridge-rating-2-4.md`: F2 is titled "The shard-hunters in the notch" on the page and "The shard-hunters" in the map. The page title comes from the simulator and I did not change it. The other errors shown (library 3, valley 1, ridge 6; pantry and mine pass) are about the map files, not the pages.
- No script errors. `fastsize.py` was run exactly as the instructions give it (`F3X=5 H=4`, without `NOWARM3`).
- `cal2.json`, `curves2.json` and `steptest/` are not in the commit; each map's entries are in `dev/sim/resize29/<name>@<hero level>.json`.
