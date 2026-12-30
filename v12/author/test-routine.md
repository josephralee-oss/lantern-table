# The test routine: before and after every AI-to-AI run

**Every run, every time, in this order.** No step is skipped because the answer looks obvious. How to start a run and what the files are: `run-a-test.md`. The simulator and its tools: `dev/GUIDE.md`.

The rule this page exists for: **never offer a cause for a difference between the real tables and the simulator until step 7 is done.** A guess is not a finding.

## A. Before the run

| # | Do | Where |
|---|---|---|
| 1 | Say what question the run answers, in one line | `v12/PROGRESS.md` |
| 2 | Write the simulator's forecast down first: per fight, heroes down, hit points lost, rounds; per mission, heroes down. Use the party as it will really start (rating, hero level, kit) | `stepcheck.drops(...)`, or `rounds_compare.py` from the fight card; into `PROGRESS.md` |
| 3 | Check the simulator holds the page being played: same foes, numbers, squares, traps and special rules as the printed map and rating page | the map module in `dev/sim/` against `v12/maps/` |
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
| 5 | **Round by round.** Round 1: check. Round 2: check. And on to the last. Columns: hero hit points lost, foe hit points lost, foes standing, foe attacks, attacks at each hero, healing, falls | `real_rounds.py`, `rounds_compare.py` (7.6b), `rounds_from_start.py` for a single game | (carry on) |
| 6 | At the first round where a column parts, read that round's real turns one by one and put the simulator's choice beside each | the records, `lockstep.py` (7.6) | (carry on) |
| 7 | Only now name a cause. Prove it: a simulator switch that makes that round match. Show before, after and real in one table | `OPTS='{"switch":1}'` | no switch reproduces it: report it as unexplained |
| 8 | Per attack: hit rate and damage per hit, real against expected, to split luck from play | 7.5 | |

A cause is reported to Joe only with its table from step 7. What a switch does not close is said plainly, with its size.

## E. Changing the simulator (calibration)

| # | Rule |
|---|---|
| 1 | A change goes in as a switch, off, and is logged with the fight that prompted it |
| 2 | It is turned on only when it closes the same gap in at least two different fights (or five repeats of one and one other), and the fights that already matched still match. Re-run the standing set: the eight step-2 fights in `dev/tests/campaign-29dec/` and every set in `dev/tests/fight-tests/` |
| 3 | Joe's go before it is turned on |
| 4 | Then, and not before: re-size the pages to the target (1.5 heroes down a mission on Normal), run `maplint.py`, update the pool column, log the old and new figures |
| 5 | Never re-size from one game, and never move the target to fit a result |

## F. The report to Joe

Short, in this order: what ran and whether it finished; real against forecast (one table); the round-by-round table for any fight that parted, with the first round that departs; the proven cause, or "unexplained"; what was changed (nothing, unless E was followed); what is next. Then log the same in `PROGRESS.md`.
