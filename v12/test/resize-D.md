# New fight pages of 30 December 2026, batch D

Foes pass through each other (`OPT = {}` in `dev/sim/mapsim.py`, checked before starting). 4 heroes. Check numbers are heroes down in a mission for the party expected at the step, 3,000 missions a setting. Minutes are computer time on two cores, with the two pages sharing the cores.

| Map | Hero level | Campaign step | Raise | Check at 600 / 1000 / 1450 (target 0.5 / 1.5 / 3.0) | Plain check | Sizing factors (F1, F2, F3) | Minutes |
|---|---|---|---|---|---|---|---|
| The Hollow Moon Circus (circus) | 2 | 2.1 | -5 | 0.58 / 1.42 / 2.96 | 0.63 / 1.47 / 3.06 | 2.654, 2.268, 3.445 | 16 |
| The Hollow Moon Circus (circus) | 3 | 2.3 | 285 | 0.89 / 1.63 / 3.01 | 0.48 / 1.60 / 3.18 | 2.841, 2.025, 3.445 | 16 |

Candidates tried (raise: check at 600 / 1000 / 1450).

- circus, hero level 2, step 2.1: 20 ("Normal 1000", 19, rounded to 5): 0.62 / 1.71 / 2.96. 30 (average of Normal 900 to 1100, 29, rounded to 5): 0.62 / 1.71 / 2.96. Neither was within 0.2, so two more tries 25 either side of 20: -5: 0.58 / 1.42 / 2.96. 45: 0.65 / 1.71 / 3.09. Kept -5.
- circus, hero level 3, step 2.3: 285 ("Normal 1000"): 0.89 / 1.63 / 3.01. 310 (average of Normal 900 to 1100, 309, rounded to 5): 0.89 / 1.63 / 3.39. Kept 285.

Both pages are done: `v12/maps/hollow-moon-circus-rating-2-4.md` and `v12/maps/hollow-moon-circus-rating-3-4.md`.

## Odd or wrong

- **Hero level 2 has a raise below nothing (-5).** The first two candidates both checked at 1.71, outside the 0.2 allowed, and so did 45. Only -5 came inside (1.42). So the party expected at step 2.1 does slightly worse on this map than the simulator's plain party, and the page is the plain page shifted 5 easier. The page header says "the plain row for 5 less" where the standard wording says "for R more", because "-5 more" reads badly. Change it if the exact wording matters.
- **Hero level 3, a tie on the middle number.** Both candidates gave 1.63, so "nearer 1.5" could not choose. I kept 285, the "Normal 1000" figure, which also has the better number at 1450 (3.01 against 3.39).
- **Hero level 3, Easy is high:** 0.89 against 0.5, the same at both raises. It is inside the 0.5 the guide accepts, but only just. The plain page checks at 0.48 there, so it is the step 2.3 party at low ratings that suffers, not the plain sizing.
- **The optional fight's factor is 3.445 at both hero levels.** The search for it starts from the hero level 4 value (3.154) and halves a fixed range six times, so two hero levels can land on the same grid point. It is real, but only good to about 0.05. `fastsize.py` was run exactly as the instructions give it (`F3X=5 H=4`, without `NOWARM3`).
- **Bruno is very large on both pages,** as he is on the hero level 4 page: at hero level 2 he runs from 80 hit points and 1d6+8 (rating 450) to 156 hit points and 2d6+15; at hero level 3 from 133 hit points and 2d6+9 to 216 hit points and 2d6+19. That is what `F3X=5` asks for (about two and a half heroes down at rating 1000).
- Rows are not always in order of toughness within a fight: on the hero level 2 page, F1 at rating 915 has fewer hit points a foe than the 888 row because it adds a fourth monkey. It is how the page maker works.
- **Two sentences in the map file are now out of date and were left alone,** because step 5b allows no other change: "For 3 heroes, and at other hero levels, this map is not sized yet" (Party rating) and "Only hero level 4 with 4 heroes is sized" (Part 4). The header still says "Campaign step 2.6" for the same reason. The header now reads "Hero levels 2 to 4, 4 heroes".
- `maplint.py` on `hollow-moon-circus.md`: ok, 0 errors, 1 warning, the same warning as before my edits (A5: only one Way on row).
- No script errors. `cal2.json`, `curves2.json` and `steptest/` are not in the commit; each page's entries are in `dev/sim/resize30/circus@<hero level>.json`.
