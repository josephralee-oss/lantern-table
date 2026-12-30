# How to run a test

**Every AI-to-AI run follows `test-routine.md`, before and after, every time: forecast first, then the review, then the simulator check round by round, and no cause offered until it is proven.**

Three ways to test Lantern Table are in use. This page says what each is for, how to start it, what comes back and how to read it. The older way (one chat running a test file with two agents inside it) is retired; its guide is `dev/GUIDE.md` section 6, kept for the lessons in it.

| Way | What plays | Where it runs | What it is for |
|---|---|---|---|
| 1. Whole games, AI against AI | AI players, a handler, Lantern | Claude Code on Joe's PC, on the plan | Does the game hold together? Balance, loot, tokens, call counts, over a whole adventure or campaign |
| 2. A person plays | Joe (or a tester), a handler chat, Lantern | A chat in the Claude app | How it feels at a table; things AI players never do |
| 3. One moment, replayed | Lantern alone, the same saved moment many times | Claude Code on Joe's PC, on the plan | Comparing two wordings or settings fairly |

A fourth, the paid API, is parked (section 6).

## 0. House rules (every test)

- Confirm the plan with Joe before a test run or a major change. A paid API run needs his go and a stated cap.
- The Anthropic API key lives only in MCP Manager on the `lantern-players` server. Never read, paste, move or write it. Never read MCP Manager's settings file. Never open `uploads\claudeAPIkey.txt`. Nothing in ways 1 to 3 uses a key, and the scripts refuse to start if one is visible.
- Claude Code tests run from the empty folder `C:\Users\josep\lantern-cc`, never from inside `Desktop\Lantern`.
- Work on the branch `rewrite-full`. Never change `main` (Rob's family plays it) without Joe. Their save never goes in the repo or a test.
- **Do not push a change to anything a running test reads.** The scripts fetch the rules and pages from GitHub as they go. New script files are safe; rules, pages and notes are not.
- GitHub serves a pushed file up to five minutes late. Wait before starting a run that needs it.
- Never ask a Lantern anything outside the game. Players never read the rules, the maps or `dev/`.
- Say "campaign step" or "hero level", never bare "level". No em dashes. British English.

## 1. Whole games, AI against AI (`v12/app/cchost.mjs`)

### 1.1 The parts

- **Players:** an AI given `players-brief.md` (one adventure) or `players-campaign.md` (a campaign; a sensible table that plays to win, with its printed trader card and deck).
- **Handler:** the app's jobs. Most are code in the script (wake word, continue, repeat, hiding what the table must not see, obvious letter picks). Two need reading and go to a small handler AI (`handler.md`): settling a player's roll from Lantern's block, and deciding which choice a spoken sentence picks.
- **Lantern:** `lantern.md` plus the app's notes for the options switched on. It asks the script for pages by name (`FETCH kit-10.md`) and is handed its dice numbers with each message.

### 1.2 Starting it

Joe double-clicks a file in `Desktop\Lantern\tools\players`. Each fetches the newest script from `rewrite-full` first.

| File | What it runs |
|---|---|
| `campaign-first.bat` | A new game on Normal, first adventure only, then stops |
| `campaign-continue.bat` | Carries on from the newest campaign save, adventure after adventure (up to 10), until one fails or the window is closed |
| `host-games.bat` | The Dragon's Tax Bill twice, handler dice (B) then Lantern dice (A), no cuts: the baseline pair of 29 December |
| `host-trial.bat` | 25 replies only: checks the plumbing is alive |

By hand: `node cchost.mjs <label> [option=value ...]`

| Option | Values | Meaning |
|---|---|---|
| `dice` | `handler`, `lantern` | Who settles a d20 a player rolls. Foes' rolls are always Lantern's |
| `picks` | `off`, `on`, `roll` | `on`: Lantern writes a hidden line for each choice, read out the moment it is picked. `roll`: a choice that goes straight to a player's roll also carries the roll, settled before Lantern is called |
| `cuts` | `off`, `on` | Stable version 1's two cuts: at play start and after each fight except the last, with a handover note |
| `missions` | a number | Campaign: play this many adventures, each in a fresh Lantern conversation with the save pasted in |
| `save` | `latest`, or a file | Campaign: continue from a save |
| `max` | a number | Reply limit for one adventure |
| `model`, `effort` | default `claude-sonnet-5-6`, `low` | Lantern |
| `players`, `handler` | model names | The other two |
| `seed` | a number | The dice. The same seed gives the same dice lists |
| `records` | `on`, `off` | Write the records after each adventure. On by default for a campaign |
| `record` | a run folder's name | Write the records for a run already played, then stop: `node cchost.mjs campaign record=host-campaign-handler-2026-12-29T17-02-41` (or double-click `record-runs.bat`, which does every finished campaign run that has none) |

The set-up meant to ship is `dice=handler picks=roll cuts=on`.

### 1.3 What comes back

In `tools\players\runs\host-<label>-<dice>-<time>\`:

| File | What |
|---|---|
| `transcript.md` | Everything, in order: players, what the table heard, Lantern's whole replies with hidden lines, what the handler did, each cut with Lantern's handover note |
| `lantern.jsonl` | One line per Lantern call: adventure, kind (`play`, `after pick`, `after dice`, `after pick and roll`, `fetch`, `note`), in a fight or not, tokens written and thought, tokens carried, time taken |
| `thinking.md` | Lantern's thinking, as Claude Code hands it over |
| `handler.jsonl` | Every question put to the handler AI and its answer |
| `summary.json` | Totals and averages, by adventure; the cuts; what was answered without Lantern |
| `save-N.txt` | The save at the end of adventure N |
| `data.jsonl` | The records (`records=on`, the default for a campaign): one line per fight in the fixed form the mirror reads, with hit points lost, their share of the party's total and the luck (the average of the heroes' d20s and of Lantern's); and one line per adventure with the base visit, gold, finds, misses, areas, what was used, the players' choices and possible problems for a person to check |
| `records.md` | The same in a few lines per adventure |
| `errors.txt`, `records-failed.txt` | Only if something failed |

### 1.4 Reading a run

The full order, with the simulator check, is `test-routine.md` parts C to F. In short:

1. **Did it finish?** `summary.json` "ended". A finished adventure has its save.
2. **Slips.** Read the transcript for Lantern's mistakes, by category (rules, numbers, squares, saves, map text, other), and count per 100 replies. Check each against the page before counting it: AI players report false ones.
3. **The new behaviour.** Choice lines give nothing away and are not repeated afterwards. A carried roll has the right number and damage, and only appears when the roll really is immediate. After a cut, nothing is forgotten (compare the handover note with the play before it).
4. **Balance.** For each fight: heroes down, the share of the party's hit points it cost (35 to 45% is normal for a main fight), and the luck (average foe and hero d20). Then mirror it (section 4).
5. **Loot and the base.** Gold in and out, what was bought, found and missed, the rating in and out.
6. **Tokens and calls.** Compare like with like: the same map, the same options bar the one being tested, and fight replies against fight replies. One game each proves little; 10% either way is noise.
7. Log the result in `v12/PROGRESS.md` and, for Joe, in JoeMasterOverview's test index.

### 1.5 Limits to remember

- The dollar figure is Claude Code's own estimate at list prices. It compares one run with another fairly. It is not a forecast of an API bill.
- Thinking is kept in the conversation between calls, and a dice list is attached to every message. A real app would do neither.
- AI players are tidier and more patient than a family. They also make things up now and then (a "we read the wrong die" correction): check before blaming Lantern.
- The records are written by a recorder AI reading the transcript, so check a record against the transcript before leaning on it. The luck figures are worked out in code and can be trusted.

## 2. A person plays (`v12/app/chat-handler.md`)

The player opens a new chat in the Claude app (Sonnet or better) and pastes:

```
Run the Lantern Table chat handler. Fetch your full instructions with this command and follow them exactly, from start to finish:

curl -s https://raw.githubusercontent.com/josephralee-oss/lantern-table/rewrite-full/v12/app/chat-handler.md

Start now: set up, start Lantern as a separate agent, and show me its first reply. I am the players.
```

- That chat is the handler. It starts Lantern as a separate agent and keeps it alive for the whole game.
- The player starts every message with "Lantern", rolls their own heroes' d20s and types the number.
- "Lantern, transcript" sends the transcript file. "handler: ..." speaks to the handler outside the game.
- The transcript shows, turn by turn: what was typed, what the handler did, what was sent to Lantern, Lantern's whole reply, what the player was shown.

Limits: the handler is itself an AI here, so nothing is instant; there are no cuts; tokens are recorded only if the chat reports them. It tests the flow and the feel, not speed or cost.

## 3. One moment, replayed (`tools\players\ccmicro.mjs`)

For "is wording A better than wording B". One saved moment from a real game is replayed many times with each version, and the thinking and the answers are compared.

- Start the watcher with `start-watcher.bat`; jobs are dropped into `tools\players\queue\` and results appear in `runs\cc-<name>\`. The watcher only runs `ccmicro.mjs` with checked settings.
- Nothing counts as tested without about 24 replays across six or more moments.
- Use moments from a game played on the rules being tested. A moment from an old-rules game is unfair to the new rules (no STATE line to pick up from).
- The thinking numbers read well above the API's. Use them to compare, never as amounts.

## 4. Mirroring the fights (was it luck?)

Every fight of a test can be replayed from its real start in the simulator (`dev/sim/mirrortest.py`, guide in `dev/GUIDE.md` section 7).

1. Take the fight lines from the run's `data.jsonl` (check them against the transcript first), or write one record per fight by hand in the fixed form (`v12/app/recorder.md`): heroes with square, hit points, armour class, spell slots, potions and unused abilities; each foe with token, square and hit points; the turn order; the end (rounds, hit points, heroes down). One per line in `chain-<ID>-data.jsonl` in a folder named `<ID>`. Example: `dev/tests/campaign-29dec/`.
2. `cd dev/sim; RESULTS=<folder holding <ID>> PYTHONPATH=. python3 mirrortest.py <ID> <level1 commit> <step> <map module> 0 2000`
3. It prints heroes down for real, the simulator's average, and two chances. Both above about 5% means the fight was in range: luck, not a fault.
4. Compare the whole mission with the simulator's own party: `stepcheck.drops('<module>', '<step>', <rating>, <raise>, n=2000)`.

Do this after every run, not only when a test does not match: `test-routine.md` part D. Go in order (`dev/GUIDE.md` 7.1 to 7.7): the maths, what Lantern set up, the starting state (parties often go in hurt), the mirror, the numbers per attack.

## 5. Saves between tests

- A campaign's saves are the `save-N.txt` files of its runs. `save=latest` picks the newest.
- To move a table to another step, or make up for an adventure that went badly: edit a copy by hand (next step and week, Missions played, kit finds and misses, rating and gold from an estimate), keep the original, and say in the log what was estimated.
- A single-map test at a later step starts from a standard save for that step (`dev/tests/saves/`), with the kit kept card for card.

## 6. Parked: the paid API

`tools\players\runner.mjs` plays whole games through the API on the old files only. It is the only thing that gives a real bill. One calibration was run on 29 December ($0.29). A v12 version has not been built. Do not run it without Joe's go and a cap.
