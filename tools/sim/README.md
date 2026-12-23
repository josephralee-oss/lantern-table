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
