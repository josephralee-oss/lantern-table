# Simulator change log

Dated history of the fight simulator. How to use it: `dev/GUIDE.md`.

# The fight simulator

The code that sizes every fight (map guide section 6). A copy of Claude's working folder, kept here so it is never lost.

- `mapsim.py`: plays a mission (fights, heroes' and foes' turns, Sleep, traps) by the SRD 5.2 rules and the DM file.
- `calib.py`, `plainmap.py`: the plain foe base per level and how a fight's followers are built.
- `resize.py MAP`: finds each map's sizing factors (written to `cal2.json`).
- `pages_one.py MAP`: the rating curves (`curves2.json`); `pages2.py pages MAP...`: writes the rating pages to /tmp/newpages and prints the check.
- `retable.py SLUG LEADER`: writes the Easy, Normal and Hard tables and the worked example into a map file.
- `resize_all.sh`: all six level 1 openings in one go.
- One module per map (`goblin.py`, `cake.py`, ...): boards, starting squares, foe kinds, traps.

Options in `mapsim.OPT` turn back older rules for comparison: `autocrit`, `sleeperslast`, `oldincap`, `sleeponce`, `nosleep`, `notraps`, `oldsleep`, `noheight`.

## 25 December 2026: the mirror checks, and the plain 4-hero re-size

The simulator was checked against the real play tests (batches C, D and E, 140 fights) fight by fight and turn by turn:

- `mirror.py`: each real fight restarted in the simulator from its exact start (squares by hero name, HP, slots, potions, spent abilities, weapon upgrades, Hunter's Mark, the real turn order). The C and D batches use the tables they really played (commit c1d2004, found by `pickcommit.py`; `oldtab.py` reads any commit's rating rows), E the pinned `cal2_before_ds1.json`.
- `lockstep.py`: walks each real fight turn by turn; before each real turn it asks the simulator what it would do on the identical board, then plays the real turn.
- `missionX.py`: whole real missions from the first fight's party. `rounds_hp.py`, `burst.py`, `rulecheck.py`, `dicecheck.py`: the detailed checks.

Bugs fixed in `mapsim.py` and the replays: Tamsin and Pip were placed on each other's starting squares when the record listed them in the other order; Sereth's step-away rule let her walk through foes and drew free swings when she did not move (now real paths, only backwards, swings only if she moves); leaders were only recognised in the turn order as M4 or B1; five D5 fights with no end record were counted as no drops. Carry-over between fights: traps go off about half the time with a DEX save and rolled damage; Goodberries, Divine Spark and potions at half HP between fights.

Result after the fixes: single fights 0.88 drops in the simulator against 0.91 real; whole missions 2.13 against 2.03. The Mole King's Mine remains high in the simulator (round 1 of the Cinder fight; mostly cold real dice, about a third the simulator's foes landing more swings); to be settled by new Mine games.

Switches tested and left off: `rescue` (Tamsin raising downed friends), `greedy` and `lock` (foe movement), `pipthird`, `notank` and `straight` (Hilda's first move).

Re-size (4 heroes only, `NOWARM3=1 DSCALE=1 F1X=F2X=1`): main fights at the plain target; optional fights sized on their own, on top of the mission: 2.5 drops at rating 1000 Normal when they guard a reward (`F3X=5`), 1 drop when not (`F3X=2`, the Duck Pond's Mangle).

## 26 December 2026: hero level 4, expected kit, and the mirror fixes

How to use it all: `dev/GUIDE.md`.

- **Mirror fixes:** potions, the one-letter turn order, and the chain letter. A record's chain picks the printed page it is checked against, so set `MI.PLAYED[letter]` to the commit the test read (the K6 check uses `Z` = `0305a8d`, in `k6mirror.py`).
- **New switches, left off:** `save` and `hwlate` (Pip's healing timing), `incapsafe` (foes ignore a downed hero), plus Pip's counters.
- **Hero level 4 party** in `mapsim.LV[4]`: hero level 3 plus `rules/level-up.md`, the same kit, hero level 4 picks not modelled.
- **Hero level 4 calibration** (`fastsize.py`, warm-started from `@3`): Pantry, Map Shop, Library and Mine. Plain check at 600, 1000 and 1450 within about a tenth of 0.5, 1.5 and 3.
- **Expected kit:** `kitpages.py MOD HEROLEVEL KIT` builds the pages for the step's expected kit (the one kit figure, GUIDE section 5). Inside, it tops the simulator's party up as rating (43 for each 75 gold, from `kitstudy.py`). `off=N` rebuilds the 26 December pages exactly (Pantry L3 262, hero level 4 415 and 485).
- **The L1 Mine fight test** (`l1sim.py`, `l1k.py`): the simulator reaches all three real outcomes; Sereth's Sleep concentration breaks in round 1 in 79% of simulated runs. No map bug.
- `plainmap.py` rewrites `sys.argv` when it builds a fight, so scripts that import it must read their arguments first (as `kitpages.py` does).

## 27 December 2026: the step raise

- `loadout.py`: the expected party for each campaign step, item by item, from the standard test loadout. `bare()` lists the kit the simulator's parties already carry (more than thought: most of the expected kit from hero level 2).
- `stepcurve.py`, `stepraise.py`, `steptable.py`, `stepcheck.py`: measure the step raise (GUIDE section 5.2). 25 map and step pairs in about 2 hours; results in `steptest/`, summary in `steptest/RESULTS.md`.
- `mapsim.py`: Pip's Sacred Flame save DC can be set (`fdc`, default 13) for the Spell focus.
- Replaces the kit formula and offsets of 26 December; `kitpages.py` is now only for plain pages (KIT 0).
- `clockwork.py`: The Clockwork Informant (locate, hero level 4, 4 heroes), the end-to-end check of route 1. Calibrated cold for F3 (`NOWARM3=1 F3X=5 H=4 fastsize.py clockwork:4`, warm start from `mapshop@4` with a rough climax factor): [2.574, 1.062, 2.593]. Plain check 0.63, 1.50, 2.94 (Easy on a step in the climax's damage: 1d6+2 to 2d4+1 on three pack hunters). The F2 bell (a reach challenge, deadline round 2) fails 7%, 14% and 22% at the plain rows. Page built as the step 2.5 pages are today, `kitpages.py clockwork 4 0 off=415`. The beetle is 2.43 drops at rating 1000 but 3.2 on the page, which reads F3 through the main fights' curve (s(1000) = 1175; the Map Shop's is 1.7 the same way). `cal2_before_clockwork.json` and `curves2_before_clockwork.json` are the backups.

## 27 December 2026, evening: the save's party (hero levels 2 to 4)

The simulator's party now matches the standard test saves (the K6M path, which every K table followed): `OPT['oldparty']` gives back the 17 December party (`LV_OLD`). Hero level 1 is unchanged.

- Hit points from the hero pages and the path's picks: hero level 2 Hilda 24, Pip 17, Tamsin 20, Sereth 16; 3: 37, 24, 28, 22; 4: 46, 31, 36, 28 (was Hardy on Tamsin and Hearty on Pip, no Tough on Hilda or Sereth).
- Picks: Cleave (Hilda, 2), Free blessing (Pip, 2), Steady aim (Tamsin, 2), Burning Hands (Sereth, 2; a 3-square cone, once a fight), Mark master (3 free marks from 3), Prayer of mending (Pip, 3), and at hero level 4 Second breath, Wide blessing (Sereth blessed too), Pinning shot (once a fight, a melee foe with no hero to reach can't move), Arcane recovery (now only from 4), Prayer of Healing.
- Numbers by hero level: Second Wind 1d10 + hero level; Pip's heals, Spiritual Weapon and Divine Spark use his wisdom bonus (+4 at 4); Sleep and Sacred Flame difficulty 14 at 4; Tamsin's Alert (+2 initiative).
- Reach challenges with `remote`: Pip's Spiritual Weapon or Sereth's Misty Step does it from range (the Clockwork Informant's bell, M1 and M2).
- `loadout.py`: one worn card each, as the saves: the Amulet on Sereth (+3 hit points a level), robes carried, the Spell focus on Tamsin.
- `rules/level-up.md`: hit points at a level-up count a worn Constitution card (the Amulet).
- `mirror.py`: free Hunter's Marks start from the party's own count.

Mirror, 20 real fights at hero levels 2 to 4: hero level 2 (K3, K4) 24 real drops against 22.7 (old party 27.2); hero level 4 (M1 to M4) 2 against 2.2 (old 4.0). 19 of 20 in range; K3W F1 (four foe natural 20s) is out. Not yet re-sized: the pages still come from the old party.

Re-sized with the save's party (27 Dec, night; `F3X=5`, warm start): Valley Road, The Ridge, Pantry and Mine at hero level 2; Pantry, Mine, Library and Map Shop at 3; Pantry, Mine, Library, Map Shop and Clockwork at 4. Plain check at 1000 within about 0.2 of 1.5 on all 13 (most within 0.1); Easy about 0.6 on most. Hero level 2 pages barely move (the picks balance the lost hit points); hero level 3 a little; hero level 4 pages get harder (+2 to 8 hit points, +1 damage, a follower more on several fights). Rows old and new: `steptest/resize_saveparty_check.json`. Pages in `maps/` not rebuilt; the step raise not re-measured. Backups: `cal2_before_saveparty.json`, `curves2_before_saveparty.json`.

## 27 December 2026, late: pages never read from a dip; 13 pages rebuilt

- `pages2.s_of`: where a map's measured curve falls back (a lineup switch that plays easier than its price), those points are skipped and a rating that would land there snaps to the nearer edge (`PAGEOLD=1` gives back the old fit, which averaged dips into flats). Over ratings 600 to 1600 the average error stays 0.05 to 0.08 heroes; the worst hero level 4 points fall (Pantry 0.38 to 0.28, Map Shop 0.42 to 0.26), Clockwork's worst rises 0.25 to 0.32. What remains is where adding a follower jumps the drops with no lineup between: a ladder built from measured fights would fix it.
- Six curves pooled to 4,500 missions a point (Pantry, Library, Map Shop at 3; Pantry, Map Shop, Clockwork at 4).
- The step curves re-measured where the page reading moved (11 pairs); results in `steptest/RESULTS.md`.
- 13 pages rebuilt in `maps/` (hero level 2 to 4, 4 heroes), each at its own map's measured raise for its step (`steptest/page_raises.json`): Valley +25, Ridge +10, Pantry 2 +80, Mine 2 +60, Pantry 3 +220, Mine 3 +250, Library 3 +90, Map Shop 3 +90, Pantry 4 +310, Mine 4 +305, Library 4 +265, Map Shop 4 +390, Clockwork +410. Checked with each step's expected party (`steptest/page_check.json`): at 1000 Normal 1.33 to 1.78 against 1.5; Easy and Hard read the Normal raise (Easy 0.6 to 1.1, Hard 2.4 to 3.1). The 3-hero pages are not re-sized. Only the Clockwork map file's own Easy, Normal and Hard tables were refreshed; the other maps' tables (used only without a party rating) are out of date.

