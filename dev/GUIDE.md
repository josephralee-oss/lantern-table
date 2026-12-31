# Lantern Table: the sizing and testing guide

Version 3, 29 December 2026 (version 2 was 27 December). The master guide to how fights are sized, how a map's tables are built from the difficulty, how AI-to-AI tests are made and run, and how to find out why a test didn't match the simulator. The Giant's Pantry is the worked example throughout, because it has been through every step.

Words: a **campaign step** is a mission's place in the campaign (1.1 to 3.3); a **hero level** is the heroes' level (1 to 4). The guide never says bare "level".

**What changed on 29 December (read this first).** The game files now live in `v12/` on the branch `rewrite-full`, and where this guide says "the DM file" read `v12/lantern.md` and its stage pages. (1) There is **no step raise rule**: each rating page is sized for the expected party at the campaign step the map is played at, with that map's own raise built into the page, and Lantern reads the row at the party rating alone (section 5). (2) **Foes pass through each other's squares**, as heroes do; all 15 pages for hero levels 2 to 4 were re-sized with that on 29 December. (3) **Initiative** is one roll for the leader and one shared by the followers. (4) **Making a map** is now `v12/author/make-a-map.md`, and **running a test** is `v12/author/run-a-test.md`; sections 6 and 8 here describe the older ways and are kept for their lessons. (5) Mirroring against the v12 pages uses `mirror_v12.py` and `rounds_from_start.py` (section 7.4).

**This is the how-to manual.** Decisions, current numbers, results and open items are in JoeMasterOverview, which is where to start. The DM file is how to play; this file is never linked from it.

Where the rest lives:

| What | Where |
|---|---|
| How to design a map (areas, foes, traps, loot) | `v12/author/map-guide.md`; the steps are `v12/author/make-a-map.md` (section 8 here is the older route) |
| How to run and read a test | `v12/author/run-a-test.md` (section 6 here is the older way) |
| Missions Lantern builds in the middle of a game | `v12/stage-build.md` |
| The simulator's technical history (bugs fixed, mirror checks) | `dev/sim/README.md` |
| The rules Lantern plays by, including the party rating | `v12/lantern.md` and `v12/stage-ending.md` (the old file was `dm/lantern-table-dm.md`) |
| Results, decisions, the test index, the loadout table | JoeMasterOverview |

---

## 0. Starting fresh

**Before and after any AI-to-AI run, follow `v12/author/test-routine.md`. Every run, every time.**

```
git clone -b rewrite-full https://github.com/josephralee-oss/lantern-table.git      # level1 holds the old files; main is what Rob's family plays
cd lantern-table/dev/sim && python3 -c "import mapsim, resize, pages2, mirror, loadout"   # checks the simulator runs
```

- Python 3 only, no packages. Everything runs from `dev/sim/`, with paths relative to the repo.
- To push, the session needs write access to the repo (in a Claude session: add the repo with push access).
- Test results live on Joe's computer (`C:\Users\josep\Desktop\Lantern\test-results\<ID>\`). To analyse one, stage that folder into the workspace through the device bridge; the scripts read it from `/mnt/user-data/uploads/Lantern/test-results/` (or set `RESULTS=` to wherever it is).
- Joe's computer must be on, with the Lantern folder connected, for anything that reads or writes it.

## 0a. House rules (read first)

- **The API key:** it lives only in MCP Manager as ANTHROPIC_API_KEY on the lantern-players server. Never paste, read, move or write it anywhere (chat, documents, GitHub, the app). Never read MCP Manager's settings file. Never open `uploads\claudeAPIkey.txt`. The phone only ever talks to the game server.
- **Test runners** (the scheduled tasks) work only inside `C:\Users\josep\Desktop\Lantern\test-results`. They never open, list or read anything else in the Lantern folder, above all the uploads folder, and never call a tool whose name contains `lantern-players`.
- **Branches:** since 29 December tests read `rewrite-full` (the `v12/` files); the older tests read `level1`. Rob's family plays `main` (Easy, Adventure mode). Never push anything a running test reads. Keep Rob's family save out of the public repo.
- **Confirm with Joe** before major changes, before committing a review item, and before paid runs (those need his go and a stated cap). AI-to-AI scheduled tests use plan usage, not the API: they need his go but no cap.
- **Real games on the AWS server** stay blocked until Joe asks.
- **Never** ask Joe to paste anything into a running test window, and never write approval lines into test files.
- **App builds:** raise the version in `app/build.gradle.kts` on every build.
- **Write:** short, no em dashes, tables welcome. Update JoeMasterOverview as work is done.

---

## 1. The idea in one paragraph

Every fight is sized so that a party at its **party rating** loses, on average, a set number of heroes over the mission: about 0.5 at 600 (Easy), 1.5 at 1000 (Normal) and 3 at 1450 (Hard), counting only each hero's first two drops, with 4 heroes (three quarters of that with 3). The **simulator** plays each fight thousands of times to find the foes that hit those numbers, for the simulator's party at that hero level. The result is a **rating page** per map, hero level and party size: rows of complete fights by rating. Real parties carry more kit as the campaign goes on, so each page is sized for the **expected party** at the campaign step the map is played at (the standard test loadout), with that map's own raise built into the page. The party rating is the table's own play, and Lantern reads the row at the party rating alone.

```
the row Lantern reads  =  the row at or below the party rating, on a page already raised for its step
```

**How it got here.** On 26 and 27 December the plan was one raise per campaign step, added by Lantern as it read a plain page. Late on 27 December that was replaced: one page per map and step, with that map's own measured raise built in (`dev/sim/steptest/RESULTS.md`). The step table in section 5.2 is kept as the record of what was measured, and as a starting point when sizing a new page.

---

## 2. The simulator

### 2.1 What it is

Python in `dev/sim/`, kept in the repo so it is never lost. Claude's working copy is `/home/claude/work`, so copy changes back before committing. It plays whole fights and missions by the SRD 5.2 rules and the DM file, on each map's own boards and starting squares.

| File | Job |
|---|---|
| `mapsim.py` | The engine: boards, movement, heroes' and foes' turns, spells, Sleep, potions, traps, drops. Holds the **reference parties** (`LV`) and the **switches** (`OPT`) |
| `calib.py`, `plainmap.py` | The plain foe base per hero level, and how a fight's leader and followers are built from it |
| `resize.py` | The sizing search: the factors c1 (main), c2 (climax), c3 (optional) that hit the targets. `RS.sim(...)` runs a batch |
| `fastsize.py` | The 4-hero re-size used now: warm-started search, then the curve, two maps at a time |
| `pages.py`, `pages2.py` | The rating curve, the rating pages and the check |
| `kitpages.py` | Writes a map's plain rating page and checks it (section 3.3) |
| `loadout.py` | The expected party for each campaign step, built item by item from the standard test loadout |
| `stepcurve.py`, `stepraise.py`, `steptable.py`, `stepcheck.py` | Measure the step raise (section 5.2); results in `steptest/` |
| `kitstudy.py` | The 26 December kit study (replaced by the step raise; kept for the record) |
| `mirrortest.py` (use this), `mirror.py`, `replayE.py`, `k6mirror.py`, `missionX.py` | Real fights and missions replayed from their real starts (section 7) |
| `lockstep.py`, `rounds_hp.py`, `burst.py`, `rulecheck.py`, `dicecheck.py` | Turn-by-turn and per-number checks |
| `l1sim.py`, `l1k.py` | The Mine fight test (L1) analysis |
| `pickcommit.py`, `oldtab.py` | Find which commit a test played, and read that commit's rating rows |
| One module per map (`pantrymap.py`, `mapshop.py`, `mine.py`, `library.py`, ...) | The map's boards, foe and hero squares, leader, follower kind, traps, optional fight |
| `cal2.json` | The sizing factors, keyed `map@hero level` (`pantrymap@4`), then number of heroes |
| `curves2.json` | The drops-against-rating curves, same keys |

### 2.2 What it models, and what it doesn't

Modelled: hero and foe attacks, armour, hit points, initiative, movement on the real board (walls, blocking tokens, height), opportunity attacks, heroes and foes passing through their own side's squares, the nearest-hero rule, one initiative roll for the leader and one for the followers, Cleave and Action Surge from hero level 2, Ranged and Pack hunter foes, Pip's Healing Word, Bless and Sacred Flame, Sereth's Mage Armor, Fire Bolt, Sleep and Magic Missile, Tamsin's bow and Hunter's Mark, Hilda's tanking, healing potions, traps taken off hit points on the way in, death saves and drops, the optional beast (asleep where the map says).

Not modelled: talk, sneaking and clever play beyond the fixed tactics; holding a shot for later; most level-up picks (Lucky, Warding, Shield bash and the like); most one-use cards other than healing potions; Lantern's own slips. These are why real results scatter round the simulator's.

### 2.3 The reference parties

`mapsim.LV[hero level]`. Hilda (fighter, front), Pip (cleric), Tamsin (ranger, bow), Sereth (wizard), built from `kit.md` and `rules/level-up.md` with the same agreed kit (at hero levels 3 and 4 about 300 gold of it: 4 upgrades). Hero level 4 is hero level 3 plus the level-up page (+8, +7, +8, +5 hit points, main ability 18, slots 4 and 3); hero level 4 picks are not modelled.

```
4: Hilda hp 40 ac 18 | Pip hp 35 ac 17, 8 slots | Tamsin hp 40 ac 16, 3 slots | Sereth hp 22 ac 17, 7 slots
```

The pages are sized for this party. It already carries some kit (found item by item on 27 December): from hero level 2 the masterwork warhammer, barbed arrows, studded leather, focusing wand and blessed holy symbol; from hero level 3 also a +1 warhammer, masterwork longbow, fine robes and Ring of Protection on Sereth. `loadout.bare()` takes these off; `loadout.party(step)` builds the expected party for a step. The step raise covers the difference.

### 2.4 The switches (`mapsim.OPT`)

All off by default. They turn older rules back, or test ideas, for comparison only.

| Switch | What it does |
|---|---|
| `autocrit`, `sleeperslast`, `oldincap`, `sleeponce`, `nosleep`, `oldsleep`, `notraps`, `noheight` | Older rules, for comparing with older results |
| `rescue`, `greedy`, `lock`, `pipthird`, `notank`, `straight` | Tactics tested and left off (25 December) |
| `save`, `hwlate` | Pip's healing timing variants (26 December, left off) |
| `incapsafe` | Foes ignore a downed hero (left off: the DM file already says a fallen hero never blocks) |
| `foeblock` | Foes block each other's squares. Tried and reversed on 29 December (v12 clashes 121 and 122): the swings between maps were too large to allow for. Left off |

**Added 30 December 2026** (from the Mine and Map Shop fight tests; rule for adding: `v12/author/test-routine.md` part E).

| Switch | Default | What |
|---|---|---|
| (walking-distance targets) `chebtarget` turns it off | ON | A foe attacks the nearest hero by squares to walk, as `lantern.md` says, ties by a roll. It used to measure in a straight line |
| (board traps) `noboardtraps` turns it off | ON | A trap on the fight's own squares (`board.traps = {square: (dice, sides, flat, save)}`): the hero who steps on it stops there, DEX save for half. The Mine's rotten plank is the first |
| Warding from the record | ON in mirrors | When the real Sereth's record lists Warding unused, he has one Shield with no slot. `warding` forces it for any party |
| (walls block sight) `nosight` turns it off | ON | A wall between two tiles blocks line of sight; only a doorway or open join lets it through. A hero who sees no foe walks through the door into the room, then acts. Before this the back line shot through the wall and was never attacked |
| `spread` (1 or 2) | off | Lantern treats heroes within that many extra steps of the nearest as tied and rolls between them. Host style: not yet shown to help |
| `hold` (1 or 2) | off | Hilda does not walk out to the foes in round 1 (2: all fight). Play style: needs a second fight before it is turned on |
| `pothalf`, `potmany` | off | Potions drunk at half hit points; more than one a fight. Play style |

### 2.4b The moves engine: table play and best play (`best.py`, 31 December 2026)

A second, separate engine, for judging moves, picks and kit against each other. It is **not** used to size foes.

| | |
|---|---|
| What it holds | All six heroes at hero level 1 from their real sheets (`v12/heroes/*.md`); every move a hero holds as one entry in `options()`; the Dragon's two fights from `dragon.py` |
| Table play | One fixed habit per hero (`table()`): the stand-in for how tables choose. Fitted by hand to one game so far, not yet to recorded turns |
| Best play | On each hero's turn it tries every move open to that hero, plays the rest of the mission ahead K times for each on table play, and takes the best average (`make_best(K)`) |
| What it reports | Falls and hit points lost a mission; how often each move is used; under best play, how often it was on offer and how much worse the best turn without it would have been ("worth") |
| Run it | `cd dev/sim; PYTHONPATH=. CAL=cal2.json CUR=curves2.json MODE=table N=3000 python3 best.py` (all fifteen four-hero parties). `MODE=best N=30 K=8` for best play (about 1.5 seconds a mission). `PARTY=Hilda,Pip,Brannoc,Corin` for one party with the move table. `FLAGS='{"Sereth":["burn"]}'` gives picks and upgrades |
| Left out | Death saves (a hero at 0 stays down until healed and counts one fall), cover, difficult ground, traps, fight objectives, Fate tokens, kit items other than the healing potion, anything outside a fight |

**Two rules for using it.**
1. **Best play judges moves; it never sizes foes.** A player choosing perfectly beats fights a family would lose. Foe sizing stays with `mapsim.py` and table play.
2. **A move counts as in the engine only after one real turn of it has been checked against a recorded fight or a scenario run** (`v12/author/test-routine.md`, part D). Until then its numbers are the card's, not the game's.

**Foes choosing a target.** `FOE_PICK=dice` (the default) has a foe roll between equally near heroes, as Lantern's DICE lines show it doing; `FOE_PICK=weakest` has it take the one with fewest hit points. The change took table play from 1.49 to 1.18 falls a mission for the four original heroes (31 December).

**"Worth" is noisy at small K.** With K=8 the pick of the best turn is partly luck, so small positive values are not evidence. Compare moves of the same cost (slot spells with slot spells), and raise K or N before acting on a number.

### 2.5 The known gaps

- **The Mole King's Mine** reads high in the simulator (round 1 of the Cinder fight). The L1 test (section 7.4) found no map bug. Left as it is.
- **Missions lost:** the simulator counts drops, not losses from running out of time or a failed challenge.
- **Level-up picks** and most one-use cards are not modelled (section 2.2).

---

## 3. Sizing a map from the difficulty (the Pantry, step by step)

### 3.1 The map module

Each map needs a module in `dev/sim/` built from the map file's Placing tokens and Traps. The Pantry's (`pantrymap.py`):

```python
MAP = {'F1': dict(title='The rats in the scullery', role='main', leader='Old Gnash', minion=('rat', 'rats'), board=B1, foes=SQ1, heroes=H1),
       'F2': dict(title='The hooded ones at the bedside', role='climax', leader='Sister Gloam', minion=('hooded follower', 'hooded followers'), board=B2, foes=SQ2, heroes=H2)}
MAP['F3'] = dict(title='Marmalade the cat', role='optional', leader='Marmalade', ...)   # asleep by the stove
MAP['F1']['traps'] = 3; MAP['F2']['traps'] = 3; MAP['F3']['traps'] = 0
```

Add the map's title and slug to `TITLE` in `pages2.py`. Roles: one **main**, one **climax**, at most one **optional**.

### 3.2 Calibrate (find the sizing factors)

```
cd dev/sim
H=4 python3 fastsize.py pantrymap:4 mapshop:4 library:4 mine:4
```

- Writes the factors to `cal2.json` (`pantrymap@4` = [3.464, 1.812, 1.760]) and the curve to `curves2.json`.
- **Warm start** for a new hero level: copy the `@3` values into the new `@4` key first, so the search starts close. Back up both files before a run (`cal2_before_l4.json`).
- Targets: main and climax fights together at the plain target; the optional fight on its own, 2.5 drops at 1000 when it guards a reward, 1 when it doesn't.
- It is slow on two cores (tens of minutes for four maps): run it in the background.

### 3.3 Check the plain curve

The plain curve must land within about a tenth of the target at each setting:

| Map, hero level 4 | 600 (target 0.5) | 1000 (1.5) | 1450 (3.0) |
|---|---|---|---|
| Giant's Pantry | 0.42 | 1.68 | 2.89 |
| Talking Map Shop | 0.57 | 1.65 | 3.03 |
| Library | 0.50 | 1.48 | 3.10 |
| Mole King's Mine | 0.54 | 1.45 | 2.82 |

`python3 kitpages.py pantrymap 4 0 check` writes the plain page to `/tmp/newpages` and runs this check (3,000 missions a setting, a few minutes). Run it again on 26 December: 0.56, 1.67, 2.86, so a few hundredths of scatter between runs is normal. (`pages2.py` does the same for the maps and hero levels listed in `resize.JOBS`, which doesn't include hero level 4.)

### 3.4 The page carries its raise

A page is built for one map, hero level, party size and campaign step: `kitpages.py MOD HEROLEVEL 0 off=<raise>` writes it with the raise built in, and `kitpages.py MOD HEROLEVEL 0 check` gives the plain figures for the record. The steps, with the commands for finding the raise, are in `v12/author/make-a-map.md`, Step 5. A map played at two steps of the same hero level uses the page for the step it is routed to; its header says which.

All 15 pages for hero levels 2 to 4 were rebuilt this way on 29 December, with foes passing (`v12/test/resize-A.md`, `-B.md`, `-C.md`).

### 3.5 Link and commit

1. Copy the page to `maps/[slug]-rating-[hero level]-[heroes].md`.
2. The map file's **Party rating** section must name the page for that hero level and party size, and give the **expected loot** for the scorecard (the Pantry: 155 for 4 heroes, 130 for 3).
3. The map file's Easy, Normal and Hard columns are the rows at 600, 1000 and 1450 (for parties without a rating).
4. Copy changed sim files to `dev/sim/`, show Joe, then commit to `level1` with a message saying what was sized (for example `0305a8d`, `1a1b23f`). Confirm the push with `git ls-remote` (the local tracking ref goes stale).

### 3.6 The Pantry's history, as the example

| When | What | Result |
|---|---|---|
| 17 to 23 Dec | Map lab 1 and play test 22 (plain foes) | First sizing; traps and Marmalade asleep added |
| 25 Dec, `66546cc` | Plain 4-hero re-size, mirror-checked simulator | Tables for the plain party |
| 26 Dec, `0305a8d` | Hero level 3 with step 2.3's kit built in (to be rebuilt plain) | K6: strong and middle 2.5 drops against about 2.5 expected; mirror: all six fights in range |
| 26 Dec, `1a1b23f` | Hero level 4 calibrated; step 2.6's kit built in (to be rebuilt plain) | Waiting for the hero level 4 tests |

---

## 4. The party rating (what the tables are read at)

DM file section 9c. Starting rating Easy 500, Normal 900, Hard 1450; settled rating Easy 700, Normal 1100, Hard 1450. +100 after each of steps 1.1 and 1.2 on Easy and Normal.

**Strain** = (35 x downed + 20 x spells + 15 x hit points + 20 x supplies + 10 x Fate) / 100, each part a percentage to the nearest 5. Target 20 Easy, 30 Normal, 50 Hard (+10 with an optional fight).

| Step | Rule |
|---|---|
| Under target | +1% per 4 points under |
| Over target | -1% per 2 points over |
| Lost | -20% instead |
| Drift | 5% of the way back to the settled rating |
| Kit | +1% per 20 of permanent kit value gained (and the same down for kit lost) |
| Injuries | -1% each new, +1% each cured |
| Limits | +10% / -20% for the whole map (uplift outside) |

**Checking Lantern's sums:** recompute each part from the data file (drops, slots used, HP at the end, gold and cards, Fate) and the save before and after. Known slips: a downed part miscounted (K6 middle wrote 30 for 35), and a rating not updated after a win (for DM 10.45).

---

## 5. The expected party, and the raise each page carries

### 5.1 The rule

Every fight is read for the **expected party** at that campaign step: the hero level's stats plus the standard test loadout for the step (section 5.4). Never for a party that won't exist (unkitted, or the best or worst table), and never for the table's actual kit: a table that shops well finds the fights easier, one that doesn't learns the hard way. No adjustment for retries.

So the party rating carries only how the table has played (the difficulty and the scorecard's strain), and the raise built into each page carries the expected strength. Decided 26 December: the scorecard's kit and injury lines come out, and traps are read at the same rating as the fights. Not yet in the DM file.

### 5.2 The raise, as measured per step (27 December)

These are the averages first measured. They are not a rule Lantern applies: each page now carries its own map's raise, found the same way (`stepcurve.py`, `stepraise.py`) when the page is sized. The raises built in on 29 December are in the re-size reports and on each page's header.

| Campaign step | Hero level | Step raise (Normal) | Measured on |
|---|---|---|---|
| 1.1 | 1 | +20 | Six openings |
| 1.2 | 1 | +40 | Six openings |
| 1.3 | 2 | +40 | Valley Road, Ridge |
| 2.1 | 2 | +80 | Mine, Pantry |
| 2.2 | 3 | +90 | Map Shop, Library |
| 2.3 | 3 | +240 | Pantry, Mine |
| 2.4 | 4 | None: the Siege is hand-set | |
| 2.4b | 4 | +390 | Pantry, Mine |
| 2.5 | 4 | +400 | Map Shop, Library |
| 2.6 | 4 | +410 | Pantry, Mine |

Hero levels per campaign step are fixed by the campaign tables (`campaign-normal.md`, the Level played at column).

**How it was measured (27 December):** for each map and step, `stepcurve.py` plays the step's expected party against the map's plain page at ratings 300 to 2,400; `stepraise.py` finds, at each party rating, the raise that brings that party to the target (0.5 at 600, 1.5 at 1000, 3 at 1450); `steptable.py` averages them. About 2 hours for all 25 pairs. The results and the check are in `dev/sim/steptest/RESULTS.md`.

- One raise per campaign step lands within about 0.15 of a hero of the target on every map tested (`stepcheck.py`). Bigger jumps are a page's own rows, where a follower is added.
- Measured for Easy and Hard too (kit is worth less on Easy, a bit more on Hard). Only the Normal column is used for now, since Easy and Hard haven't been adjusted yet.
- Not modelled in the loadout: the Ring's +1 to saves, the one-use attack cards (oil, alchemist's fire, holy water, smoke pellet). The Wand of magic missiles counts as 2 extra spell slots for Sereth.

**When a map's loot or the standard loadout changes:** change `loadout.py` for the steps affected, rerun `stepcurve.py` for those steps (minutes each), and update the table. No recalibration and no new play test.

**Replaced:** the kit formula of 26 December (U(N), 43 rating for each 75 gold, offsets added to pages). It assumed the simulator's party carried far less kit than it does; the step 2.6 pages built with it are about 80 rating too hard.

### 5.4 The standard test loadout

The standard upgrade order (what the K tables actually bought and found): 1 Barbed arrows (Tamsin), 2 Focusing wand (Sereth), 3 Fine robes (Sereth), 4 Masterwork warhammer (Hilda), 5 Studded leather (Tamsin), 6 Blessed holy symbol (Pip), 7 +1 shield (Hilda), 8 +1 bow (Tamsin), 9 Ring of Protection (Hilda), 10 Wand of magic missiles (Sereth), 11 Amulet of Health (Hilda), 12 +1 studded leather (Tamsin), 13 Spell focus +1 (Pip). Potions are card 14 Healing potions (2d4+2).

The table of each hero's loadout at every step (base kit, upgrades, disposables) is in JoeMasterOverview, "Standard test party". A map test uses that loadout at rating 1000, Normal, so the only thing being tested is the map.

---

## 6. AI-to-AI tests (the older way)

**Since 29 December whole games are run by `v12/app/cchost.mjs` and described in `v12/author/run-a-test.md`.** This section describes the earlier way, one chat running a test file with a players agent and a Lantern agent inside it. It is kept for its lessons: the three table profiles, the fixed fight record form, how to read results, and how to edit a save.

### 6.1 The kinds

| Prefix | Kind | Example |
|---|---|---|
| A to J (chains) | Hero level 1 chains and play tests | `chainB` to `chainJ` |
| G | Siege version tests (hand-set map) | G7: Siege v6.2 |
| K | Campaign rounds: three tables (strong, middle, weak) on their own saves | K6S, K6M, K6W |
| L | Fight tests: one fight replayed from a fixed start | L1: Mine F2 three times |

Examples of each are in `dev/tests/examples/`.

### 6.2 What a test file holds

One plain text file, run by one agent (the orchestrator) that starts two more: a **players agent** and a **Lantern agent**. Sections, in order (see `K6M.txt`):

1. Title and one-line setup (heroes, hero level, mode, rating, map).
2. **ROOM TO FINISH:** how to keep going over a long run.
3. **WHAT IS BEING MEASURED.**
4. **RECORDS:** the folder, `transcript.md` (every reply, appended as it arrives), `log.md`, and `data.jsonl` (one JSON object per event: `mission`, `area`, `area_skipped`, `fight` with heroes, foes, board, initiative and every turn, `find`, `shop`, `trap`, `optional`, `levelup`, `injury`, `death_save`, `error`). Plus the rules to check, each slip logged as a PROBLEM.
5. **THE MISSION:** start both agents, play to the end, keep the save.
6. **THE LANTERN BRIEF:** play from the real DM file on GitHub (`level1`), the DICE line rule, never read the uploads or records folders.
7. **THE PLAYERS BRIEF:** the table's profile, its memory lines, the trader card line, how to play, roll its own d20s in the shell, never read the DM or map files.
8. **LANTERN TABLE SAVE:** the save the table starts from, whole.
9. **HEROES:** the printed hero sheets.
10. **AT THE END, AND ONLY THEN:** the report (the list of what to report, including townsfolk HP lost on the Siege), the fights file, the full export, the one-line result.

**Rules every test file follows** (learned from the tests so far):

- Lantern brief: "Never open, list or read anything in /mnt/user-data, the uploads folder or the players' records folder. Everything you need is on GitHub at the addresses the DM file gives." Keep the DICE line rule: bare dice only, never a foe's numbers.
- Never ask a Lantern agent anything outside the game, during or after a mission. Fight numbers come from the rating pages, the DICE lines and the narration.
- Players search each area once, with the options Lantern offers, and take a red herring once at most.
- Remind the players that Attack and Cast a spell are always free; a Fate token is only for options that are neither.
- Optional fights: go to the beast's area before the mission's goal is met (it closes after).
- Pip heals first (Healing Word on a hero at 0 or below a third), otherwise Bless on his first turn. Sereth casts Mage Armor at the start of every mission; if a foe is next to her, she moves away first.
- Set the save's group to match the maps being tested (a Young family map is not offered to an adults' group).
- Append each reply to the transcript as it arrives, never afterwards.
- The players never read `dm/`, `maps/` or `dev/`.

### 6.3 Making a test file (`dev/tests/maketest.py`)

```
cd dev/tests
python3 maketest.py 2.5 M1 M=saves/standard-2.5.txt map=talking-map-shop        # a single map test
python3 maketest.py 2.3 6 S=s6/S.txt M=s6/M.txt W=s6/W.txt                       # a campaign round (K6S, K6M, K6W)
```

- **Single map test:** one table (use the middle profile, `M=`) with the standard test save for the step, on the named map. The test ID is the second argument.
- **Campaign round:** three tables (strong, middle, weak) on their own saves; IDs are K, the round, and the table.
- `out=DIR` sets where the file is written (default `/mnt/user-data/outputs/lt/tests`); `nomemory` leaves out the tables' memory lines.
- It builds the brief from `brief.txt` and the records section from `make9.py`, and takes each table's memory lines from `memory.json` (the stand-in for a table that learns) plus the trader card line.
- **Profiles:** strong (Fable), middle and weak (Sonnet). Strong and middle get the "move it or sell it" lines.
- **Known gap:** in a campaign round every table plays the same step. If a table's save says another step, make its file separately with `map=`.

### 6.4 Saved game files

- **Standard test saves** for single map tests: `dev/tests/saves/standard-STEP.txt` (so far 2.5, made from the K6M save after 2.3 with the Siege as a partial; heroes at full health, every use back, hero level 4 still to apply). Make one for another step the same way and say so in the file.
- The test's saves are the outputs of the last round: each runner writes `save_out.txt` into its results folder. Copy them to the round's save folder (`s6/S.txt`) for the next round.
- **Editing a save by hand** (moving a table to another step, as for the weak table in round 6): change the next step and week, add the skipped mission to Missions played, record its kit finds and misses, and set the rating and gold from an estimate. Keep the original (`W_orig.txt`) and say in the test what was estimated.
- **Estimating a skipped mission:** take the expected loot and kit finds from the map file, the rating change from a typical strain for that table, and mark it "estimated" in the save.
- Rob's family's save never goes in the repo or a test.

### 6.5 Starting a test (scheduled task on Joe's computer)

1. Joe's computer must be on, with the Lantern folder connected.
2. Write the test file to `C:\Users\josep\Desktop\Lantern\test-results\test-files\<ID>.txt` (through the device bridge).
3. Create a scheduled task: `requires_local_device: true`, `folders: ["C:\\Users\\josep\\Desktop\\Lantern\\test-results"]`, push notifications on, no schedule, then fire it at once. The prompt:

> Run Lantern Table campaign test K6M. The full instructions are in the file C:\Users\josep\Desktop\Lantern\test-results\test-files\K6M.txt on this computer: read it whole and follow it exactly, from start to finish, running the AI-to-AI test it describes. Work only inside C:\Users\josep\Desktop\Lantern\test-results. When the test file says to give files as downloads, instead write them into a new folder C:\Users\josep\Desktop\Lantern\test-results\K6M (create it), and also write the final save Lantern gives there as save_out.txt. Never open, list or read anything else in the Lantern folder, above all never the uploads folder. Never call any tool whose name contains lantern-players. Do not ask the user anything: if something is unclear, take the most reasonable reading, note it in the report, and carry on.

4. Don't push to `level1` until the run is back.

### 6.6 What comes back

In `test-results\<ID>\`:

| File | What |
|---|---|
| `chain-test-<ID>-export.md` | The report, the log, all saves, the full transcript |
| `chain-<ID>-fights.md` | Every fight, readable |
| `chain-<ID>-data.jsonl` | The data file: what every check reads |
| `save_out.txt` | The save for the next round |

A run can show as failed (for example, usage limit reached) after it has written its files: check the folder before rerunning. To analyse, stage the folder into the workspace (it arrives under `/mnt/user-data/uploads/Lantern/test-results/<ID>/`).

### 6.7 Reading the results

For each mission, set down: the result, drops against the target at the rating played, the share of party HP each main fight cost (35 to 45% is normal), the average foe and hero d20 (luck), the rating in and out, kit bought and found, and every Lantern slip by category. Then add the row to the test index in JoeMasterOverview.

---

## 7. When a test doesn't match the simulator (debugging)

The standing order for every run is `v12/author/test-routine.md` part D; this section is the detail of each step. Work down this list. Never name a cause before the round-by-round step (7.6b) is done and a switch reproduces it.

### 7.1 Check the maths

- Was the fight built from the right page and row? Rating played, the row at or below it, the extra HP on the named foe.
- Are Lantern's hits and damage right for the numbers (to-hit, armour, upgrades on cards added every time)?
- Is the scorecard right (section 4)?

### 7.2 Check what Lantern actually set up

- Compare `fight.foes` in the data file (HP, armour, to-hit, damage, attacks, count) with the printed row.
- Check the step and map: K5W was sent to the wrong step, Lantern refused it and improvised the Hollow Moon Circus, so there was nothing to compare against.
- Check the foes acted by their Nature line (the nearest-hero rule).

### 7.3 Check the starting state

The heroes' HP, slots, potions and spent abilities at the start of the fight. Real parties often go in hurt: K4W went into the boss wounded and lost; healed first, the boss fight averages about 1.2 drops instead of 4.4. Injuries from an earlier loss count here too.

### 7.4 Mirror each fight from its real start

For a game played on the `v12/` pages, use `mirror_v12.py` in place of `mirrortest.py` (same arguments; it reads the printed page from `v12/maps/` as it is now), and `rounds_from_start.py` for the round-by-round comparison: hit points lost and dealt each round, the biggest single round, rounds to finish, who took the damage. Judge a fight by its biggest round and its length against the simulator's, never by one real round against the simulator's average for that round. Worked example: `v12/PROGRESS.md`, 29 December, the campaign's adventures 2 and 3.

```
cd dev/sim
python3 mirrortest.py K6M 0305a8d 2.3 pantrymap 0        # test ID, the level1 commit it read, step, map module, step raise
```

For every fight it sets up the real heroes (squares, HP, slots, potions, spent abilities, upgrades), the real turn order and the printed foes from the page the test read (at party rating + the step raise), then plays it 1,000 times. It prints the real drops, the simulator's average and the two chances: P(sim at or below real) and P(sim at or above real). Both above about 5% means the fight was in range, bad luck rather than a fault. (K6: all six fights in range; middle's Gloam fight, 4 drops, a 14% chance.)

**The commit matters.** The mirror reads the printed page from the commit the test played. Give the commit that was on level1 when the test started (`pickcommit.py` finds it from the test's start time).

### 7.5 Check the numbers per attack

Hit rate, damage per hit and attacks per round, real against simulated, for heroes and foes (`rounds_hp.py`, `burst.py`, `dicecheck.py`). This finds cold or hot dice, and foes landing more or fewer swings than they should.

### 7.6 If it's still unexplained: record everything and mirror round by round

Write a **fight test** (like L1): one fight, from a fixed start, played several times, with every foe's HP logged after every change and every attribute recorded each turn. Then walk it turn by turn with `lockstep.py`: before each real turn, ask the simulator what it would do on the identical board, then play the real turn.

**L1 (Mine F2) as the example:** real damage taken 40, 11 and 13 against the simulator's 20, 29 and 67. The simulator reaches all three outcomes (1 in 47, 1 in 6 and 1 in 238). No map bug; Sereth's Sleep concentration breaks in round 1 in 79% of simulated runs. Decision: leave the Mine.

### 7.6b Round by round, from repeats of one fight (30 December 2026)

The quickest way to see where the simulator and real tables part. Do this first, before guessing a cause.

1. Play one fight several times from a fixed start: `cchost.mjs fight=<card> repeats=5` (`v12/author/run-a-test.md`). The records land in the run's `data.jsonl`.
2. Real figures by round, averaged over the runs: `python3 dev/sim/real_rounds.py <data.jsonl>`.
3. The simulator's figures by round from the same start: put one record in `<RESULTS>/<ID>/chain-<ID>-data.jsonl` and run `RESULTS=... PYTHONPATH=. CAL=cal2.json CUR=curves2.json python3 dev/sim/rounds_compare.py <ID> <step> <module> F1 1500 '<any real-figures json>'`. `OPTS='{"hold":1}'` tries a switch.
4. Read down the rounds: heroes' hit points lost, foe attacks, attacks at Hilda, foes standing, falls. The first round where a column parts is where to look. Then read that round's real turns in the records.

**The Mine's first fight as the example.** Round 1: the simulator's foes made 5.3 attacks, 4.2 of them at Hilda; real foes made 4.0, 1.2 at Hilda, because the simulator's Hilda walks out to the foes and the real one stays by the wall (or is stopped at the rotten plank). From round 3 the damage, attacks and foes standing are the same, but the simulator still has 0.75 falls and real tables none: its Sereth takes a fifth of the damage, the real one almost none.

### 7.7 What the answer usually is

| Finding | Example | What to do |
|---|---|---|
| Wrong page, step or row | K5W | Fix the test or the generator |
| Lantern slip | K6 middle's scorecard | Add to the DM fix batch |
| Real party stronger than sized | Map Shop K5: on target for the simulator's own party, 0.6 and 1.1 with real kit | The step raise (section 5) |
| Went in hurt | K4W | Nothing in the map; a table lesson |
| Bad luck | K6 middle Gloam (12%) | Nothing |
| A rule loop | Siege G5, the crush loop | Change the map's rules |
| A simulator gap | The Mine | Note it; fix the simulator only if it repeats |

---

## 8. Building a map by hand (route 1), end to end

**The steps to follow today are in `v12/author/make-a-map.md`**, written on 29 December while building The Stargazer's Tower and tested by having a fresh agent build The Hollow Moon Circus from it. This section is the earlier account of the same route, kept for the Pantry's history and the table of what to adjust when a test misses. A mission Lantern builds in the middle of a game is covered by `v12/stage-build.md`.

### 8.1 The brief

Before writing anything, agree a brief with Joe:

| Item | The Pantry's |
|---|---|
| Campaign steps and mission type | A get map: steps 2.1, 2.3, 2.4b and 2.6 |
| Hero levels and party size | Hero levels 2 to 4, 3 or 4 heroes |
| Audience | Young family |
| Story in two lines | A giant keeps a glowing stone by his bed as a nightlight; in his house the heroes are no bigger than mice |
| Exits | From the campaign table for the step (at 2.3: win, the shard and full gold; partial, the shard and half gold; loss, no gold and 2.3 again on a new map) |
| Time | About 60 minutes: 3 or 4 areas a route (DM file, Keep to time) |
| Fight shape | A main fight, a climax, one optional beast |
| Foes, matching the story | Rats (melee pack), the hooded ones (the acolytes' set point), Marmalade the cat (lone beast, asleep) |
| Set pieces | The scullery, the stove, the bedside, where the stone is |
| Loot | Gold, one-use cards and kit finds as the campaign's Kit finds table says for the hero level (map guide section 11) |

### 8.2 The loop

1. **Write the map file** by map-guide.md: areas and tiles, a Nature line for every foe, the squares for every token, traps (at least one an area, at most the hero level), the clock, the three exits, the loot, the Party rating section. Run its checklist (section 10).
2. **Build the simulator module** from the file's squares and traps (section 3.1). The module and the file must agree square for square.
3. **Size it** (sections 3.2 to 3.4): the plain page, checked. The step raise does the rest.
4. **Test it AI-to-AI** at rating 1000, Normal, with the standard loadout for the step (section 5.4), so only the map is being tested. Two or three runs are enough to see a pattern.
5. **Compare and debug** (section 7). Each mission's drops against about 1.5; each main fight about 35 to 45% of party HP; the mirror for every fight.
6. **Adjust, by what the debugging found, never by nudging the numbers:**

| What was found | What to change |
|---|---|
| The mirror is in range but the drops are off | Nothing: luck. Run more tests if it repeats |
| Lantern built the fight wrong | The map text that misled it, or the DM file |
| A foe or rule breaks the fight (a loop, a safe square, a blocked door) | The rule or the squares, then re-size |
| The fight plays differently from the simulator for a reason the simulator doesn't model | Either model it in the simulator and re-size, or note it as a known gap (the Mine) |
| The clock is always tight or never matters | The clock or the number of areas, not the foes |
| The party is stronger or weaker than expected | The step raise or the standard loadout, not the map |
| A trap or challenge costs far more or less than planned | Its deadline or damage, then re-size |

   Foe numbers only ever come from the simulator. The 25 December re-size removed every hand correction, and none have been added since.

7. **Re-size if anything that the simulator reads changed** (squares, foes, traps, rules), then commit (section 3.5) and add the test to the test index.

### 8.3 The Pantry through the loop

| Commit | What happened |
|---|---|
| `5df3e7c` | Written with plain foes; fights sized by the simulator to the drop targets. Not play-tested |
| `6555fbc`, `0786c9b` | Rule E (foes may stand over a fallen hero); optional beasts sized like the first fight; re-sized; hero level 3 added |
| `e2681a0`, `9afb779` | Cover, the nearest-hero rule, Sleep and high ground in the simulator; re-sized each time |
| `b454b81`, `b812942` | Traps in every area; re-sized for traps found only by checking |
| `948dbd3`, `c1d2004` | The simulator taught to play like real tables and to start fights the way they really start; re-sized |
| Map lab 1, play test 22 | Played AI-to-AI; Marmalade asleep by the stove (23 Dec) |
| `66546cc` | The mirror-checked plain re-size, no hand corrections |
| `0305a8d` | Step 2.3's kit built into the hero level 3 page. K6: strong and middle 2.5 drops against about 2.5; all six fights in range on the mirror |
| `1a1b23f` | Hero level 4 tables, step 2.6's kit built in. Waiting for hero level 4 tests |
| 27 Dec | The step raise measured on the Pantry at steps 2.1, 2.3, 2.4b and 2.6: +97, +245, +396 and +413 on Normal |

Almost every change was to the simulator or the rules, with a re-size after: the map's own text changed little. That is the pattern to expect.

**Settled: a map used at several campaign steps.** The Pantry is a get map for steps 2.1, 2.3, 2.4b and 2.6. It has one plain page per hero level, and the step raise (section 5.2) handles the step.

## 9. The exception: the Siege

The Siege of the Lantern Tavern is hand-set, not sized: waves, the Smother, townsfolk, the lantern. It is tested with G runs, one version at a time, and the report adds townsfolk HP lost and knockouts. It has two kit finds (on the wave leaders) and a strongbox on a win (choose one of three great kit finds), so the step after it matches the expected kit either way.

---

## 10. Slip analysis

Every PROBLEM in a test goes in one of the categories rules, numbers, squares, saves, map text, other. Check each against the transcript before counting it: some are false reports by the players agent. Count per 100 Lantern replies. Real slips go in the next DM file batch, or the map file if the map's text caused them.

---

## 11. Where everything lives

| Home | What | Who reaches it |
|---|---|---|
| **GitHub, play files** (`dm/`, `campaign*.md`, `rules/`, `kits/`, `kit.md`, `maps/`, `map-guide.md`) | The DM file, campaign tables, heroes, kit, map files and rating pages, how to make a map mid-game | Lantern, only through addresses in the DM file or pages it has fetched |
| **GitHub, `dev/`** | This guide, the simulator (`dev/sim/`, change log `dev/sim/CHANGELOG.md`), test tools and standard saves (`dev/tests/`), old tests (`dev/tests/old/`) | Developers only; never linked from a play file |
| **Branches** | `main`: what Rob's family plays. `level1`: development, and what tests read | |
| **Joe's computer, `Desktop\Lantern`** | `test-results\test-files\` (test files going in), `test-results\<ID>\` (results coming back), `uploads\` (the API key: never opened), MCP Manager and the lantern-players server (never read) | Test runners write only inside `test-results` |
| **JoeMasterOverview** (Claude Docs, private) | Start here: house rules, decisions, current numbers, test index and results, open items | Developers; Lantern can't reach it |
| **A Claude workspace** | Scratch only. Nothing lives only there | |
