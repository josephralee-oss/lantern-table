# v12: what moved where (for the app, the test runner and the simulator)

Old paths are on `level1`. New paths are under `v12/` on `rewrite-full`. Nothing old was changed or deleted.

| Old | New |
|---|---|
| `dm/lantern-table-dm.md`: sections 1 to 6, 8, 9, 10 (running the game), 11, 12a | `lantern.md` |
| DM section 0, Starting play, Online files | `stage-setup.md` |
| DM appendices A and B | `stage-setup-widgets.md` |
| DM 7, 7a, 7c, `rules/hero-creation.md` | `stage-heroes.md` |
| `rules/hero-<hero>.md`, `rules/picks-<hero>.md` | `heroes/<hero>.md` (Part 1, Part 2) |
| DM 7b, `rules/level-up.md` | `stage-levelup.md` |
| DM 12b, retirement (4i), kit finds placing (8c), missions with no map (9), `rules/camp-act-1.md`, `rules/camp-act-3.md` | `stage-base.md` |
| DM 10 (ending speech), 9c (party rating), 2 (saves) | `stage-ending.md` |
| DM 6a, 6b, 6d, 6e, 6f, 6k, injuries list (4i), `kits/kit-10.md` | `kit-10.md` |
| `rules/play-adventure.md`, `rules/play-challenge.md` | `play-adventure.md`, `play-challenge.md` |
| `campaign.md`, `campaign-*.md` | The same names |
| `maps/<map>.md` | `maps/<map>.md`, in four parts. Unrated maps: `maps/aside/` |
| `maps/<map>-rating-*.md` | The same names, unchanged but for references |
| `map-guide.md` | `author/map-guide.md` |
| (new) | `route.md`, `author/file-formats.md`, `test/` |
| `rules/new-game.md` | Dropped: nothing pointed to it |
| `kit.md`, `rules/app.md` | Not Lantern's files. Left where they are |

## What the app and runner need to do differently

| Was | Now |
|---|---|
| Send the DM file, cut at its setup sections when play starts | Send `lantern.md` always. Send `stage-setup.md` (new game) or `stage-base.md` (existing game) until the mission's opening has been told, then drop it |
| Cut the map by a list of headings | Keep `# PART 2` in play. Give `# PART 3` back at the ending. Never send `# PART 4` |
| Campaign pages put away in play, back at the ending | The same, plus `stage-ending.md` at the ending |
| Strip `DICE:` lines from speech | Also strip `STATE:` lines |
| (nothing) | Put `route.md` last in the instructions, after every page |
| Three rating rows kept for each fight | The same |

## What the simulator's page writer needs

- Rating pages are unchanged.
- A new or re-sized map file should be written in the four-part layout (`author/map-guide.md`, section 2), with the Easy, Normal and Hard fight tables in Part 4.
- `dev/GUIDE.md` sections 4, 5 and 8 name old files and DM section numbers.

## Added 29 December: things the app could do (for the app chat)

| What | Why | Size of the gain |
|---|---|---|
| Send only the rating rows a mission uses | The party rating is fixed for a mission, so only one row a fight is ever used. The whole rating page is 9,000 to 35,000 characters and is re-read on every reply | About 4 to 17 cents a game, by size alone. `v12/build/make_bundle.py` has a `rows_only` function that shows the cut; `v12/test/bundle-dragon-4-rows.md` is the result |
| Send Part 2 of the map only during play, Part 1 until the opening is told, Part 3 at the ending, never Part 4 | Part 4 is author notes and is about a third of some map files | About 5 cents a game |
| The per-message effort beta (header `mid-conversation-output-config-2026-07-01`) | Changes effort for one hard turn without breaking the cache. Sonnet 5.6 supports it | Untested: see `v12/test/README.md` |
| Hold the fight facts (hit points, squares, turn order) and hand them back each turn | One micro test: 35% less thinking at that moment | Untested over a whole game |
| Hand the STATE line back at the top of the next turn | Lantern writes it at the end of every fight reply | Untested |
| Read `[PAUSE]` and wait for the table | Lets Lantern lay an area in one reply instead of three | Two calls saved for each area laid |
