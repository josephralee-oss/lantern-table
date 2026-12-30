# Lantern Table v12: the files, and how to write them

For people (and AIs) who write or change game files. Lantern never reads this page.

## The reader

Every game file is read by an AI host, Lantern, running on Claude Sonnet at low effort, while a family waits in silence. Two things cost money: what Lantern re-reads on every reply, and what it has to work out. Working out costs about a hundred times more per token than re-reading. So:

| Do | Why |
|---|---|
| State facts and rulings outright | Lantern loops when a fact is missing or a rule is in doubt |
| Give each rule one home, and point to it by file and heading name | Two homes drift apart, and Lantern then reasons about which is right |
| Use a table for anything with cases, and numbered steps for anything with an order | Easier to find, and the same route every time |
| Open every stage page with when it is used and its order of steps | Lantern should never have to work out what comes first |
| Write a pick, a card effect or a script in full where it is used, or point to a page that is always loaded with this one | A pointer to a page Lantern does not hold is a dead end (the hero pages once pointed at each other) |
| Short sentences, one idea each, British English, no em dashes | The words are also the model for how Lantern speaks |
| Say what to do. Give the reason in a few words if it is not obvious | "Never" lists get over-applied |
| Keep examples short and in quotation marks | Lantern copies examples closely |
| Use one word for one thing (mission, hero level, campaign step, setting, foe, base) | Two words read as two things |

Do not tell Lantern how to weigh or compare choices. Tests in December 2026 showed that makes it think more. The one place its way of working is set out is the route (`route.md`).

## The files

| File | Holds | Read |
|---|---|---|
| `lantern.md` | Everything needed on every reply of a mission. Ends with the route | Always |
| `route.md` | The route alone. The app places it last in the instructions | Always |
| `play-adventure.md`, `play-challenge.md` | What a player may choose in that way of playing, Fate tokens, the tips list | Always: the one for this game |
| `kit-10.md` | What is printed in the box and what each piece does: tiles, features, tokens, injuries, faces, deck, spell cards | Always |
| `stage-setup.md` | The setup questions, the setup sheet, starting play, how to fetch pages | Until the mission's opening is told |
| `stage-setup-widgets.md` | The HTML for the setup screen and the setup sheet | Only in a chat with a widget tool |
| `stage-heroes.md`, `heroes/<hero>.md` | Hero creation steps and pools; each hero's numbers (Part 1) and level-up picks (Part 2) | Hero creation and level-ups |
| `stage-levelup.md` | The level-up steps, class features and pools | When a level-up is due |
| `stage-base.md` | The visit between missions: arrive, rest, level up, trade, choose, leave. The campfire and camp versions | Existing game, until the mission's opening is told |
| `stage-build.md` | Building a mission or a raid that has no map file, from a ready map's fight sizes | Only when the table chooses one, until its opening is told |
| `stage-ending.md` | The ending speech, the party rating scorecard, the save | From the close of the mission |
| `campaign.md`, `campaign-easy.md`, `campaign-normal.md`, `campaign-hard.md` | The story, the acts and steps, scripts, kit finds, the mission pool, the handback | Setup, base, ending |
| `maps/<map>.md` | One mission, in four parts (`author/map-guide.md`, Writing rules, and `author/make-a-map.md`, Step 2) | Part by part |
| `maps/<map>-rating-<hero level>-<heroes>.md` | The fight rows for one hero level and party size. Written by the simulator | With the map |
| `maps-route/<map>.md` | An earlier trial: each map with its order of use written in. The micro tests of 29 December found no difference, so the plain maps in `maps/` are the ones kept. A record only: not kept up to date | Never |
| `app/` | What the app (or the test handler standing in for it) adds: `handler.md`, the notes given to Lantern (`note-dice.md`, `note-picks.md`, `note-pickrolls.md`), the AI players' briefs, `recorder.md`, the test script `cchost.mjs` and the chat version `chat-handler.md` | The notes: by Lantern when the app does that job. The rest never by Lantern |
| `author/` | Guides for people making maps and running tests (`README.md` lists them) | Never by Lantern |
| `maps/aside/` | Maps with no rating page. Not in the mission pool | Never |
| `test/` | The test bundles (built by `build/make_bundle.py`), the list of tests, the link and flow test report | Never in play |

## Lines the app handles

| Line | Written by | The app |
|---|---|---|
| `DICE: ...` | Lantern, at the end of a reply in which it rolled | Does not speak it |
| `STATE: ...` | Lantern, at the end of every fight reply | Does not speak it. May hand it back at the top of the next turn |
| `[OPTIONS: ...]` | Lantern, during setup only | Shows buttons |
| `[PAUSE]` on a line of its own | Lantern, to split a long reply | Stops reading there until the players say "Lantern, continue" |
| `FETCH <file name>` as the whole reply | Lantern, when it needs a page | Hands over the page. Never spoken |
| `ROLL ...` and the lines under it (`DAMAGE`, `HIT:`, `MISS:`, `PASS:`, `FAIL:`) | Lantern, when the app settles the players' rolls (`app/note-dice.md`) | Takes the player's roll, speaks the matching line and the damage, then tells Lantern the result |
| `PICK A:` to `PICK D:` | Lantern, after a hero's lettered choices (`app/note-picks.md`) | Speaks the line the moment that letter is picked. With a `ROLL` block under it (`app/note-pickrolls.md`), settles the roll before Lantern is called |

## Changing a file

1. Change the rule in its one home.
2. Search the other files for the old wording and for the heading name, and fix every pointer.
3. Test it (`run-a-test.md`): a wording change with the micro tests on the standard moments, ten replays each, counting thinking and mistakes; anything that changes how a game flows with a whole game. Keep the change only if thinking does not rise and mistakes do not rise.
4. Never push a change to a page while a test that reads it is running.
5. Log it: a decision in `CLASHES.md`, the work in `PROGRESS.md`.

The scripts in `build/` named `make_lantern.py`, `make_stages.py`, `make_kit_campaign.py`, `make_maps.py` and `make_heroes_second_pass.py` made the v12 files. They are a record of what was moved where, not a build step: never re-run them, and edit the v12 files directly.

Two scripts are build steps. Run them from the repository root after changing a map:

| Script | Does |
|---|---|
| `python3 -I v12/build/maplint.py v12/maps/<map>.md` | Checks a map file against the layout and the kit page (`make-a-map.md`, The checker) |
| `python3 -I v12/build/make_bundle.py` | Rebuilds the test bundles in `test/` |
| `python3 -I v12/build/mapcheck.py <old file> <new file>` | Lists every number, square, card, dice and quoted line that a rewording lost |
