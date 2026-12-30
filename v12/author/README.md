# The "how to make" guides

For whoever adds to the game: a person or an AI. One guide for each kind of thing. Each is the whole job in order, with the checks that must pass. If you are about to make something and there is no guide for it here, write the guide first, from the best existing example, and add it to this table. That is what stops the files drifting apart.

Rules for every guide and every game file: `file-formats.md`.

| To make | Guide | Checker | State |
|---|---|---|---|
| A new map: the map file, its simulator file, its rating page and its line in the campaign | `make-a-map.md` | `build/maplint.py` | Written 29 December 2026 while building The Stargazer's Tower, then tested: a fresh agent built The Hollow Moon Circus from it alone, and the 14 gaps it reported were fixed |
| A good map: what the opponents, fights, traps, clocks and loot should be | `map-guide.md` | | Design reference, for authors only since 29 December 2026 (Lantern builds a mission with no map from the game page `stage-build.md`). Read with `make-a-map.md` |
| Any game page: the layout rules, one home for each rule, how pages point at each other | `file-formats.md` | `test/linkcheck.py` | Written 28 December 2026 |
| A test: whole games AI against AI, a person playing through the chat handler, one moment replayed; what comes back, how to read it, mirroring the fights | `run-a-test.md` | `dev/sim/mirrortest.py` | Written 29 December 2026 after the first campaign run. The older test-file way is in `dev/GUIDE.md` section 6 |
| **The routine for every AI-to-AI run**: what to do before, during and after, the simulator check round by round, when the simulator may be changed | `test-routine.md` | `dev/GUIDE.md` section 7 |

## Still to write

Each of these has been done by hand at least once, so there is an example to write the guide from. None has a guide yet.

| To make | Best example today | Why it needs a guide |
|---|---|---|
| A rating page for another hero level or for 3 heroes | `make-a-map.md`, step 5, run again | The steps are the same, but which party the simulator uses at each campaign step is only in `dev/sim/loadout.py` |
| A standard save for a campaign step | `dev/tests/saves/standard-2.5.txt` and `dev/tests/saves/mksaves2.py` | A map test must start from the expected party for its step, with the kit locked |
| A change to a rule | `CLASHES.md`, the entries from 72 on | One home for each rule; log the decision; rebuild the test bundles; run the link check |
| A hero, or a pick for a hero | `heroes/pip.md`, `stage-heroes.md`, `stage-levelup.md` | A pick lives in three places that must agree, and the simulator's party must be told |
| A card or a kit find | `kit-10.md`, `campaign.md` (Kit finds) | Value and price have one home each; a find must be usable by someone at the table |
| A campaign mission with no map yet | `campaign.md`, Mission pool | The pool row, the audience and the "in a few words" line feed the app. A map offered at a step must have a rating page for that step's hero level: the Circus, sized for hero level 4 only, was offered at step 2.1 on 29 December |

## The older maps are in line

`maplint.py` was written after the first 16 maps. On 30 December 2026 all 16 were brought to the one layout, the Siege included, and every one passes with no ERROR. Nothing in play changed: no square, number, foe, find or spoken line. A departure a map keeps on purpose is listed in its Part 4 under "Kept as it is", and the checker passes it:

| Map | Kept as it is |
|---|---|
| The Ridge | The traverse of four faces, with four traps at hero level 2 |
| Library of Lost Things | A trap on Player 2's starting square (open for Joe), and one in the roof door |
| Talking Map Shop | The Sea Chart on a wall square, and two traps in doorways the heroes have already passed when the fight is set up |
| Siege of the Lantern Tavern | One area of nine faces, and no rating page |

The two journey maps (the Ridge and the Valley Road) are laid out as a road, so most of their areas have one way on.
