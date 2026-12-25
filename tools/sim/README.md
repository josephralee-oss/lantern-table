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
