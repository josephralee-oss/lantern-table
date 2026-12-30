# Sizing of 30 December 2026, batch E

Two new fight pages for hero level 3, 4 heroes, both sized for campaign step 2.2, with foes passing through each other (`OPT = {}` in `dev/sim/mapsim.py`, checked before the run). Both are done. Checks are heroes down in a mission for the party expected at the step, 3,000 missions a setting.

| Map | Hero level | Campaign step | Raise | Check at 600 / 1000 / 1450 (target 0.5 / 1.5 / 3.0) | Plain check | Sizing factors (main, climax, optional) | Minutes |
|---|---|---|---|---|---|---|---|
| The Stargazer's Tower (`stargazer`) | 3 | 2.2 | 150 | 0.73 / 1.56 / 3.11 | 0.64 / 1.50 / 3.13 | 4.714, 1.411, 3.430 | 22 |
| The Clockwork Informant (`clockwork`) | 3 | 2.2 | 60 | 0.64 / 1.33 / 2.79 | 0.67 / 1.42 / 3.07 | 4.043, 1.338, 3.799 | 24 |

Candidates tried (raise: 600 / 1000 / 1450). The first is the Normal 1000 figure rounded to 5, the second the average of the Normal rows from 900 to 1100 rounded to 5.

| Map | Normal 1000 candidate | Average candidate | Kept |
|---|---|---|---|
| stargazer | 130: 0.78 / 1.42 / 3.11 | 150: 0.73 / 1.56 / 3.11 | 150 |
| clockwork | 65: 0.68 / 1.33 / 2.79 | 60: 0.64 / 1.33 / 2.79 | 60 |

Minutes are computer time for the map: factors, curve, step curve, raise checks and plain check. The factors and curves ran two maps at a time, so the whole batch took about 40 minutes.

New pages: `v12/maps/stargazers-tower-rating-3-4.md` and `v12/maps/clockwork-informant-rating-3-4.md`. Results: `dev/sim/resize30/stargazer@3.json` and `dev/sim/resize30/clockwork@3.json`.

## Went wrong or looked odd

- **No middle number missed by more than 0.2**, so no extra raises were tried.
- **clockwork, the middle is low: 1.33**, 0.17 under target and only just inside the limit. Both candidates gave the same middle number (1.33) and the same 1450 number (2.79), so the rule did not separate them. I kept 60 because its 600 number is nearer 0.5 (0.64 against 0.68). A raise of 85 or so might bring the middle nearer 1.5, but the method did not call for more tries. The plain check is also a little low in the middle (1.42).
- **clockwork, the Normal rows jump about:** 107 at 900, 100 at 950, 63 at 1000, 30 at 1050 and -3 at 1100. The raise is small either way.
- **Both map files now contradict themselves in one line I was not allowed to change.** In Party rating, `stargazers-tower.md` still says "For 3 heroes, and at other hero levels, this map is not sized yet" and `clockwork-informant.md` still says "For 3 heroes, and at hero levels 3 and 5, this map is not sized yet", directly under a table that now lists a hero level 3 page. The same goes for "Only hero level 4 with 4 heroes is sized" in Part 4 of both. Lantern reads the Party rating line in play, so it wants correcting by hand.
- **stargazer header:** it still says "Campaign step 2.5" beside "Hero levels 3 and 4, 4 heroes". The step words were left alone, as instructed.
- **clockwork, step 5b (ii) needed no change:** the Opponent numbers table already had hero level 3 rows for all five opponents, and they match the plain base in `map-guide.md` section 3. Stargazer got five new rows.
- **The optional fights are very large beside the plain base.** At rating 1000 Ursa has 166 hit points and hits for 2d6+13 twice a turn (plain base for a beast at hero level 3: 54 hit points, 1d6+3); the Rust Beetle runs from 118 to 216 hit points down its page. The hero level 4 pages look the same (Ursa 187 hit points at 450), so this is how `F3X=5` sizes an optional fight, not something new.
- **Damage on the pages is often above the hero level 3 base** (1d6+4 or more against 1d6+3), in F1 on both maps from the lowest rows. That is the sizing at work.
- **Foe counts:** nothing strange. Stargazer F1 has 4 gargoyles in the first row and 5 after; F2 has 3 smudges up to rating 1060, then 4, then 5 from 1860. Clockwork F1 has 3, 4 then 5 tin soldiers; F2 has 3 hounds in the rows looked at.
- **Easy runs a little high on both** (0.73 and 0.64 against 0.5), as expected, because Easy uses the Normal raise.
- **maplint:** both map files say ok, 0 errors, with the same two older warnings each (A4 and A5 have only one Way on row).
- **Script errors:** none. Step 2.2 loads at hero level 3.
- **The instructions call this "batch of two" in one place and speak of "three batches" in another.** It made no difference to the work.
- Not committed, as instructed: `dev/sim/cal2.json`, `dev/sim/curves2.json`, `dev/sim/steptest/`.
