# The "how to make" guides

For whoever adds to the game: a person or an AI. One guide for each kind of thing. Each is the whole job in order, with the checks that must pass. If you are about to make something and there is no guide for it here, write the guide first, from the best existing example, and add it to this table. That is what stops the files drifting apart.

Rules for every guide and every game file: `file-formats.md`.

| To make | Guide | Checker | State |
|---|---|---|---|
| A new map: the map file, its simulator file, its rating page and its line in the campaign | `make-a-map.md` | `build/maplint.py` | Written 29 December 2026 while building The Stargazer's Tower, then tested: a fresh agent built The Hollow Moon Circus from it alone, and the 14 gaps it reported were fixed |
| A good map: what the opponents, fights, traps, clocks and loot should be | `map-guide.md` | | Design reference, for authors only since 29 December 2026 (Lantern builds a mission with no map from the game page `stage-build.md`). Read with `make-a-map.md` |
| Any game page: the layout rules, one home for each rule, how pages point at each other | `file-formats.md` | `test/linkcheck.py` | Written 28 December 2026 |
| A test: whole games AI against AI, a person playing through the chat handler, one moment replayed; what comes back, how to read it, mirroring the fights | `run-a-test.md` | `dev/sim/mirrortest.py` | Written 29 December 2026 after the first campaign run. The older test-file way is in `dev/GUIDE.md` section 6 |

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

## Bringing the older maps into line

`maplint.py` was written after the first 16 maps. Run on them on 29 December 2026, 6 passed and 10 were flagged. Nothing was lost in the rewrite and none stops a game: they are the same content in an older wording or form (a fight table headed differently, a header line that words the hero level another way), plus one false alarm. None has been changed. The list, so each can be brought to the one layout when it is next opened:

| Map | What the checker found |
|---|---|
| Goblin Market, Library of Lost Things, Pirates of the Duck Pond, Runaway Wedding Cake, Wake at Crowfoot Inn | The header line does not say the hero level |
| Thornwick Mill (both fights), the Ridge (F2), Wake at Crowfoot Inn (F2) | A fight with no Token and Square table |
| The Ridge | Two areas with no trap count, an area of four faces, an area with four traps at hero level 2, an area with no way on |
| Valley Road | An area with no way on |
| Talking Map Shop | A false alarm: the Sea Chart on Owl D1 is a chart on the wall with no token. The checker should allow it |

The two journey maps (the Ridge and the Valley Road) are laid out as a road, not as rooms, so some of this may be right for them: decide when a third journey map is made.
