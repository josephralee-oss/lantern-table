# The test routine: before and after every AI-to-AI run

**Every run, every time, in this order.** No step is skipped because the answer looks obvious. How to start a run and what the files are: `run-a-test.md`. The simulator and its tools: `dev/GUIDE.md`.

The rule this page exists for: **never offer a cause for a difference between the real tables and the simulator until step 7 is done.** A guess is not a finding.

## A. Before the run

| # | Do | Where |
|---|---|---|
| 1 | Say what question the run answers, in one line | `v12/PROGRESS.md` |
| 2 | Write the simulator's forecast down first: per fight, heroes down, hit points lost, rounds; per mission, heroes down. Use the party as it will really start (rating, hero level, kit) | `stepcheck.drops(...)`, or `rounds_compare.py` from the fight card; into `PROGRESS.md` |
| 3 | Check the simulator holds the page being played: same foes, numbers, squares, traps (also any on the fight's own squares) and special rules as the printed map and rating page; and that its party holds the picks the real party will | the map module in `dev/sim/` against `v12/maps/` |
| 3a | For a test of named moves: read each move's card first. If the card does not say what happens in the situation being tested, get Joe's ruling and put it on the card before the run. An unruled move tests Lantern's guess, not the game | `kit-10.md` |
| 3c | A test note gives Lantern a hero or a pick exactly as a save would: the Numbers line with its skills, and for each pick its name, its card line and what it does in a few words. A card line alone makes Lantern guess the effect, and the fault found is the test's | `stage-ending.md`, step 13; the pick's row on the hero page |
| 3b | If the test script or runner changed since its last real run: run the changed part once on stand-ins (no Lantern calls) and read the changed lines again. `node --check` is not a test |
| 4 | Check nothing else is running and nothing a test reads was pushed in the last five minutes. Note the `rewrite-full` commit | `queue\session-status.json`, `git log -1` |
| 5 | Pick the options. Records on. For a fight question, a fight card and at least five repeats; one game proves little | `run-a-test.md` 1.2 |
| 6 | Get Joe's go on the plan (a paid run also needs a cap) | chat |
| 7 | Queue it through the session runner. Never hand Joe files to click or paste | `tools\players\queue` |
| 8 | Log the start: time, job, commit, options, the forecast | `PROGRESS.md` |

## B. While it runs

- Push nothing a test reads (rules, pages, `cchost.mjs`, `ccsession.mjs`). Work on a side branch and merge when the queue is empty.
- The run logs itself: `transcript.md`, `lantern.jsonl`, `thinking.md`, `handler.jsonl`, `summary.json`, `data.jsonl`, `records.md`, saves. Progress is in `queue\session-log.txt`.
- Use the wait for simulator work on the last run, not for guessing about this one.

## C. After the run: the review

| # | Do | Tool |
|---|---|---|
| 1 | Did it finish? Any errors? | `summary.json` "ended", `errors.txt`, `records-failed.txt` |
| 2 | Bring the records and transcript over and keep the records in the repo | `device_stage_files`; `dev/tests/<test name>/data.jsonl` |
| 3 | Check each record against the transcript before using it: starting hit points, armour class, slots, potions, used abilities, foe squares and hit points, turn order, falls. Fix by hand and note what was fixed | `transcript.md`, `v12/app/recorder.md` |
| 4 | The headline, real beside the forecast from A2: heroes down, hit points lost, rounds, per fight and for the mission | table in `PROGRESS.md` |
| 5 | Slips per 100 replies, tokens and calls, loot and rating in and out | `run-a-test.md` 1.4 |

## D. After the run: the simulator check, step by step

Do all of it even when the headline matches: a match can hide two errors that cancel.

| # | Check | Tool | Stop and fix if |
|---|---|---|---|
| 1 | The maths: the page's numbers at the real rating | `dev/GUIDE.md` 7.1 | a number is wrong |
| 2 | What Lantern set up: foes, hit points, squares against the page | 7.2 | Lantern set up something else |
| 3 | The starting state: hurt heroes, spent slots, kit, picks the simulator's party lacks | 7.3 | the simulator starts differently |
| 4 | Mirror each fight from its real start: real against the simulator's average and the two chances | `mirror_v12.py` (7.4) | (carry on either way) |
| 5 | **Round by round.** Round 1: check. Round 2: check. And on to the last. Columns: hero hit points lost, foe hit points lost, foes standing, foe attacks, attacks at each hero, healing, falls | `fight_audit.py <records> <step> <module> <fight>`: one table, real against simulator, by round and by hero (damage dealt, at the leader, lost, foe attacks at each hero, healing, falls). Works on one game or many repeats | (carry on) |
| 6 | At the first round where a column parts, read that round's real turns one by one and put the simulator's choice beside each | the records, `lockstep.py` (7.6) | (carry on) |
| 7 | Only now name a cause. Prove it: a simulator switch that makes that round match. Show before, after and real in one table | `OPTS='{"switch":1}'` | no switch reproduces it: report it as unexplained |
| 8 | Per attack: hit rate and damage per hit, real against expected, to split luck from play | 7.5 | |

A cause is reported to Joe only with its table from step 7. What a switch does not close is said plainly, with its size.

## E. Update the simulator: straight away, every time a cause is found

Finding a cause is not the end of the job. The simulator is changed in the same sitting, before the report goes to Joe. Which way depends on what kind of cause it is.

| Kind of cause | Examples | What to do |
|---|---|---|
| **The simulator is wrong about the game**: it breaks a rule on the pages, or lacks something the map or the party really has | A trap on the fight's own squares; a pick the real hero holds (Warding); foes choosing a target in a straight line when the rule says squares to walk | Fix it now, switched ON, with a switch that turns the old way back on. No waiting for a second fight or for Joe: the page is the authority |
| **The simulator's players play differently from real ones**: a judgement about tactics | Hilda holding the line in round 1; who is healed first; which foe the party goes for | Put it in now as a switch, OFF. Turn it on only when it closes the gap in at least two different fights (or five repeats of one and one other) and Joe says go |
| **Luck** | Foes rolling low against one hero | Change nothing. Say so, with the dice |

After any change, in this order:

| # | Do |
|---|---|
| 1 | Re-run the fight that prompted it: before, after and real in one table |
| 2 | Re-run the standing set, with the change on and off, to see nothing that matched has moved: the eight step-2 fights in `dev/tests/campaign-29dec/` and every set in `dev/tests/fight-tests/` |
| 3 | Log it in `PROGRESS.md` and in `dev/GUIDE.md` 2.4 (the switches): what, why, the fight, the figures |
| 4 | Say in the report what was changed and what it moved. If the fix moved little, say that too |

Re-sizing pages is separate and comes last: only on Joe's go, only once the simulator matches real tables across the standing set, to the target (1.5 heroes down a mission on Normal). Never re-size from one game, and never move the target to fit a result.

## F. The report to Joe

Short, in this order: what ran and whether it finished; real against forecast (one table); the round-by-round table for any fight that parted, with the first round that departs; the proven cause, or "unexplained"; what was changed in the simulator under part E and what it moved; what is next. Then log the same in `PROGRESS.md`.

## The gate: before any simulator figure is used or reported (added 2 January 2027)

Why this is here: on 30 December a second engine (`best.py`) was started for hero level 1, stretched to hero levels 2 and 3 over two evenings, fitted to one fight, and then used for sweeps and a base picture at every hero level. It was never run against the fights the earlier engine (`mapsim.py`) had already been proven on. It read some hero level 2 fights up to 80% too hard, and that was found only when Joe asked.

1. **Run `dev/sim/regress.py` after any change to an engine, and before any sweep, sizing or picture.** It plays every recorded fight set through both engines beside the table's result.
2. **An engine may be used at a hero level only where the gate shows it inside the line:** within 15% of the table over all that hero level's sets together, and no set with five or more real fights outside 30%. Say the gate's result in the report ("moves engine, hero level 2: 112% over 5 sets").
3. **Count the dice before calling a miss.** `rulewalk.py` gives each set's luck (hits due against hits rolled). Three to six fights can sit 40% off an engine's average on dice alone.
4. **A new record set goes into `regress.py` the day it is reviewed.**
5. **No item on the engine inventory (ENGINE-INVENTORY.md, beside the engines) stays at "Check".** Each is "have", "not built" or "left out on purpose" before the engine is used at that hero level.
6. **The "unchanged check" is not a test of being right.** It only shows a change did not move the engine. Only the gate compares with real play.
