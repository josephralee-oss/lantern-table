# Lantern Table: the sizing and testing guide

Version 1, 26 December 2026. The master guide to how fights are sized, how a map's tables are built from the difficulty, how AI-to-AI tests are made and run, and how to find out why a test didn't match the simulator. The Giant's Pantry is the worked example throughout, because it has been through every step.

Words: a **campaign step** is a mission's place in the campaign (1.1 to 3.3); a **hero level** is the heroes' level (1 to 6). The guide never says bare "level".

Where the rest lives:

| What | Where |
|---|---|
| How to design a map (areas, foes, traps, loot) | `map-guide.md` |
| The simulator's technical history (bugs fixed, mirror checks) | `tools/sim/README.md` |
| The rules Lantern plays by, including the party rating | `dm/lantern-table-dm.md` (section 9c) |
| Rules for writing test files | `tests/test-file-rules.md` |
| Results, decisions, the test index, the loadout table | JoeMasterOverview |

---

## 0. House rules (read first)

- **The API key:** it lives only in MCP Manager as ANTHROPIC_API_KEY on the lantern-players server. Never paste, read, move or write it anywhere (chat, documents, GitHub, the app). Never read MCP Manager's settings file. Never open `uploads\claudeAPIkey.txt`. The phone only ever talks to the game server.
- **Test runners** (the scheduled tasks) work only inside `C:\Users\josep\Desktop\Lantern\test-results`. They never open, list or read anything else in the Lantern folder, above all the uploads folder, and never call a tool whose name contains `lantern-players`.
- **Branches:** tests read `level1`. Rob's family plays `main` (Easy, Adventure mode). Never push to `level1` anything a running test reads. Keep Rob's family save out of the public repo.
- **Confirm with Joe** before major changes, before committing a review item, and before paid runs (those need his go and a stated cap). AI-to-AI scheduled tests use plan usage, not the API: they need his go but no cap.
- **Real games on the AWS server** stay blocked until Joe asks.
- **Never** ask Joe to paste anything into a running test window, and never write approval lines into test files.
- **App builds:** raise the version in `app/build.gradle.kts` on every build.
- **Write:** short, no em dashes, tables welcome. Update JoeMasterOverview as work is done.

---

## 1. The idea in one paragraph

Every fight is sized so that a party at its **party rating** loses, on average, a set number of heroes over the mission: about 0.5 at 600 (Easy), 1.5 at 1000 (Normal) and 3 at 1450 (Hard), counting only each hero's first two drops, with 4 heroes (three quarters of that with 3). The **simulator** plays each fight thousands of times to find the foes that hit those numbers, for the **expected party** at that step: hero level stats plus the **expected kit** for the step. The expected kit is the one kit figure: it is what fights are sized for, what a test party carries, and what a map's loot feeds into. The result is a **rating page** per map, hero level and party size: rows of complete fights by rating, which Lantern reads at the table.

```
expected party  =  hero level stats (rules/level-up.md)  +  expected kit for the step (section 5)
```

---

## 2. The simulator

### 2.1 What it is

Python in `tools/sim/`, kept in the repo so it is never lost. Claude's working copy is `/home/claude/work`, so copy changes back before committing. It plays whole fights and missions by the SRD 5.2 rules and the DM file, on each map's own boards and starting squares.

| File | Job |
|---|---|
| `mapsim.py` | The engine: boards, movement, heroes' and foes' turns, spells, Sleep, potions, traps, drops. Holds the **reference parties** (`LV`) and the **switches** (`OPT`) |
| `calib.py`, `plainmap.py` | The plain foe base per hero level, and how a fight's leader and followers are built from it |
| `resize.py` | The sizing search: the factors c1 (main), c2 (climax), c3 (optional) that hit the targets. `RS.sim(...)` runs a batch |
| `fastsize.py` | The 4-hero re-size used now: warm-started search, then the curve, two maps at a time |
| `pages.py`, `pages2.py` | The rating curve, the rating pages and the check |
| `kitpages.py` | The rating pages for a step's expected kit (section 3.4) |
| `kitstudy.py` | What kit is worth in rating (section 5.3) |
| `mirror.py`, `replayE.py`, `k6mirror.py`, `missionX.py` | Real fights and missions replayed from their real starts (section 7) |
| `lockstep.py`, `rounds_hp.py`, `burst.py`, `rulecheck.py`, `dicecheck.py` | Turn-by-turn and per-number checks |
| `l1sim.py`, `l1k.py` | The Mine fight test (L1) analysis |
| `pickcommit.py`, `oldtab.py` | Find which commit a test played, and read that commit's rating rows |
| One module per map (`pantrymap.py`, `mapshop.py`, `mine.py`, `library.py`, ...) | The map's boards, foe and hero squares, leader, follower kind, traps, optional fight |
| `cal2.json` | The sizing factors, keyed `map@hero level` (`pantrymap@4`), then number of heroes |
| `curves2.json` | The drops-against-rating curves, same keys |

### 2.2 What it models, and what it doesn't

Modelled: hero and foe attacks, armour, hit points, initiative, movement on the real board (walls, blocking tokens, height), opportunity attacks, the nearest-hero rule, Ranged and Pack hunter foes, Pip's Healing Word, Bless and Sacred Flame, Sereth's Mage Armor, Fire Bolt, Sleep and Magic Missile, Tamsin's bow and Hunter's Mark, Hilda's tanking, healing potions, traps taken off hit points on the way in, death saves and drops, the optional beast (asleep where the map says).

Not modelled: talk, sneaking and clever play beyond the fixed tactics; level-up picks (Tough and the like); most one-use cards other than healing potions; Lantern's own slips. These are why real results scatter round the simulator's.

### 2.3 The reference parties

`mapsim.LV[hero level]`. Hilda (fighter, front), Pip (cleric), Tamsin (ranger, bow), Sereth (wizard), built from `kit.md` and `rules/level-up.md` with the same agreed kit (at hero levels 3 and 4 about 300 gold of it: 4 upgrades). Hero level 4 is hero level 3 plus the level-up page (+8, +7, +8, +5 hit points, main ability 18, slots 4 and 3); hero level 4 picks are not modelled.

```
4: Hilda hp 40 ac 18 | Pip hp 35 ac 17, 8 slots | Tamsin hp 40 ac 16, 3 slots | Sereth hp 22 ac 17, 7 slots
```

This is the simulator's starting point, not what fights are sized for. Its built-in kit (starting kit at hero levels 1 and 2, about 300 gold at hero levels 3 and 4) is topped up to the step's expected kit inside `kitpages.py`, so nobody works with it by hand.

### 2.4 The switches (`mapsim.OPT`)

All off by default. They turn older rules back, or test ideas, for comparison only.

| Switch | What it does |
|---|---|
| `autocrit`, `sleeperslast`, `oldincap`, `sleeponce`, `nosleep`, `oldsleep`, `notraps`, `noheight` | Older rules, for comparing with older results |
| `rescue`, `greedy`, `lock`, `pipthird`, `notank`, `straight` | Tactics tested and left off (25 December) |
| `save`, `hwlate` | Pip's healing timing variants (26 December, left off) |
| `incapsafe` | Foes ignore a downed hero (left off: the DM file already says a fallen hero never blocks) |

### 2.5 The known gaps

- **The Mole King's Mine** reads high in the simulator (round 1 of the Cinder fight). The L1 test (section 7.4) found no map bug. Left as it is.
- **Missions lost:** the simulator counts drops, not losses from running out of time or a failed challenge.
- **Level-up picks** and most one-use cards are not modelled (section 2.2).

---

## 3. Sizing a map from the difficulty (the Pantry, step by step)

### 3.1 The map module

Each map needs a module in `tools/sim/` built from the map file's Placing tokens and Traps. The Pantry's (`pantrymap.py`):

```python
MAP = {'F1': dict(title='The rats in the scullery', role='main', leader='Old Gnash', minion=('rat', 'rats'), board=B1, foes=SQ1, heroes=H1),
       'F2': dict(title='The hooded ones at the bedside', role='climax', leader='Sister Gloam', minion=('hooded follower', 'hooded followers'), board=B2, foes=SQ2, heroes=H2)}
MAP['F3'] = dict(title='Marmalade the cat', role='optional', leader='Marmalade', ...)   # asleep by the stove
MAP['F1']['traps'] = 3; MAP['F2']['traps'] = 3; MAP['F3']['traps'] = 0
```

Add the map's title and slug to `TITLE` in `pages2.py`. Roles: one **main**, one **climax**, at most one **optional**.

### 3.2 Calibrate (find the sizing factors)

```
cd tools/sim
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

### 3.4 Build the pages for the step's expected kit

Look up the expected kit for the step the map is played at (section 5.2), then:

```
python3 kitpages.py pantrymap 3 740      # step 2.3, hero level 3: 740 gold of expected kit
python3 kitpages.py pantrymap 4 1160     # step 2.6, hero level 4
```

That is the only input. The script tops the simulator's party up to that kit (as rating, 43 for each 75 gold, from `kitstudy.py`) and writes the page to `/tmp/newpages`. Add `check` to simulate 600, 1000 and 1450 at the rows built.

The pages committed on 26 December were made before this was settled, with the rating shift worked out from the full formula: Pantry hero level 3 at 262 (740 gives 252), the 2.5 maps at 415 (1,030 gives 418), the 2.6 maps at 485 (1,160 gives 493). The differences are within the simulator's scatter. `kitpages.py pantrymap 3 0 off=262` rebuilds the committed Pantry hero level 3 page row for row, and the same holds for the hero level 4 pages.

Add a note under the page's opening lines saying which step and kit it was sized for:

> **Sized for the campaign party at step 2.3** (expected kit 740 gold). The rule is in tools/GUIDE.md, section 5.

**Planned:** put the step's loadout (section 5.4) straight into the simulator's party and size with it, so even the inside sum goes. Same results, more exact for kit that isn't damage or armour.

### 3.5 Link and commit

1. Copy the page to `maps/[slug]-rating-[hero level]-[heroes].md`.
2. The map file's **Party rating** section must name the page for that hero level and party size, and give the **expected loot** for the scorecard (the Pantry: 155 for 4 heroes, 130 for 3).
3. The map file's Easy, Normal and Hard columns are the rows at 600, 1000 and 1450 (for parties without a rating).
4. Copy changed sim files to `tools/sim/`, show Joe, then commit to `level1` with a message saying what was sized and for which step and kit (for example `0305a8d`, `1a1b23f`). Confirm the push with `git ls-remote` (the local tracking ref goes stale).

### 3.6 The Pantry's history, as the example

| When | What | Result |
|---|---|---|
| 17 to 23 Dec | Map lab 1 and play test 22 (plain foes) | First sizing; traps and Marmalade asleep added |
| 25 Dec, `66546cc` | Plain 4-hero re-size, mirror-checked simulator | Tables for the plain party |
| 26 Dec, `0305a8d` | Hero level 3, sized for step 2.3 (740 gold of kit) | K6: strong and middle 2.5 drops against about 2.5 expected; mirror: all six fights in range |
| 26 Dec, `1a1b23f` | Hero level 4, calibrated, sized for step 2.6 (1,160 gold of kit) | Waiting for the hero level 4 tests |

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

## 5. The expected party and the kit rule

### 5.1 The rule

Every fight is sized for the **expected party** at that campaign step: hero level stats plus the **expected kit** for the step. Never for a party that won't exist (unkitted, or the best or worst table). No adjustment for retries: a table that loses and replays a step just has it a little easier.

### 5.2 The kit value

**U(N) = 0.27 x F + (G - 40 x missions played) / 75** lasting upgrades before mission N.

| Term | Meaning |
|---|---|
| F | Kit finds offered before mission N (the campaign's Kit finds table); 0.9 are found and 0.3 of those help in a fight |
| G | 60 starting gold + each earlier map's expected gold (reward + two thirds of placed gold) + 15 a mission from selling |
| 40 a mission | Consumables: about 1.3 healing potions and 15 on information |
| 75 | Gold per upgrade, on average |

U times 75 is the **expected kit** in gold: the one figure.

| Campaign step | Mission | Hero level | Expected kit (gold) | Pages built for it |
|---|---|---|---|---|
| 1.1 | 1 | 1 | 60 | Plain (the starting kit is the simulator's own) |
| 1.2 | 2 | 1 | 180 | Plain so far: sized a little easy |
| 1.3 | 3 | 2 | 300 | Plain so far |
| 2.1 | 4 | 2 | 450 | Plain so far (the Mine; see 2.5) |
| 2.2 | 5 | 3 | 590 | Plain so far (the Map Shop played easy in K5) |
| 2.3 | 6 | 3 | 740 | Pantry hero level 3 |
| 2.4 | 7 | 4 | 890 | The Siege is hand-set |
| 2.5 | 8 | 4 | 1,030 | Map Shop, Library hero level 4 |
| 2.6 | 9 | 4 | 1,160 | Pantry, Mine hero level 4 |

Hero levels per campaign step are fixed by the campaign tables (`campaign-normal.md`, the Level played at column): each shard gives one hero level at the start of the next mission.

**When a map's loot changes:** recount F and G for the later steps, read off the new expected kit, and rerun `kitpages.py`. No recalibration and no new play test.

### 5.3 Measuring what kit is worth (`kitstudy.py`)

```
python3 kitstudy.py pantrymap 3
```

Adds kit to the simulator's party in variants (`hp`, `off`, `ac`, `pots`, `more`: Hilda and Tamsin +1 damage and +1 armour) and finds the rating at which the kitted party loses as many heroes as the plain one did. That gave 43 rating for each upgrade (75 gold) at hero level 3; at hero level 4, 6 upgrades = +196 and about 10 = +530, so 43 was kept. This number lives inside `kitpages.py`; it only needs measuring again if kit changes a lot (new item types, hero level 5).

### 5.4 The standard test loadout

The standard upgrade order (what the K tables actually bought and found): 1 Barbed arrows (Tamsin), 2 Focusing wand (Sereth), 3 Fine robes (Sereth), 4 Masterwork warhammer (Hilda), 5 Studded leather (Tamsin), 6 Blessed holy symbol (Pip), 7 +1 shield (Hilda), 8 +1 bow (Tamsin), 9 Ring of Protection (Hilda), 10 Wand of magic missiles (Sereth), 11 Amulet of Health (Hilda), 12 +1 studded leather (Tamsin), 13 Spell focus +1 (Pip). Potions are card 14 Healing potions (2d4+2).

The table of each hero's loadout at every step (base kit, upgrades, disposables) is in JoeMasterOverview, "Standard test party". A map test uses that loadout at rating 1000, Normal, so the only thing being tested is the map.

---

## 6. AI-to-AI tests

### 6.1 The kinds

| Prefix | Kind | Example |
|---|---|---|
| A to J (chains) | Hero level 1 chains and play tests | `chainB` to `chainJ` |
| G | Siege version tests (hand-set map) | G7: Siege v6.2 |
| K | Campaign rounds: three tables (strong, middle, weak) on their own saves | K6S, K6M, K6W |
| L | Fight tests: one fight replayed from a fixed start | L1: Mine F2 three times |

Examples of each are in `tools/tests/examples/`.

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

Always follow `tests/test-file-rules.md`. Also: never ask a Lantern agent anything outside the game; every DICE line must show the command and its output; append, never write afterwards.

### 6.3 Making a campaign round (`tools/tests/make11.py`)

```
cd tools/tests        # (working copy: /home/claude/work/camp)
python3 make11.py 2.3 6 S=s6/S.txt M=s6/M.txt W=s6/W.txt
```

- Step, round number, and each table's save. Writes `K6S.txt`, `K6M.txt`, `K6W.txt`.
- It reuses the brief from `brief.txt` and the recorder from `make9.py`; the maps per step are in `MAPS`.
- The repo copy is a record. The script's paths point at Claude's working folders (`/home/claude/work/chain2`, `/home/claude/work/camp`, output `/mnt/user-data/outputs/lt/campK`): copy the four files back there, or change `REPO` and the paths at the top, before running it in a new session.
- **Profiles:** strong (Fable), middle and weak (Sonnet). Strong and middle get the "move it or sell it" lines; all get their lines from `memory.json` (the stand-in for a table that learns) and the trader card line.
- **Known gap:** it sends every table to the same step. When a table's save says another step (K5W), either make its file separately or edit its save by hand (next section).

### 6.4 Saved game files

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

Work down this list and stop at the step that explains it.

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

```python
import mirror as MI, replayE as R
MI.PLAYED['Z'] = '0305a8d'           # the commit the test played, so the right printed page is read
f = {'c': 'Z6M', 'step': '2.3', 'mod': 'pantrymap', 'fid': 'F2', 'nth': 2, 'r': fight_record, 'bought': ''}
S, why = R.setup(f); S = MI.fix_foes(f, S)
```

`k6mirror.py` does this for every fight in a round: the real heroes' squares by name, HP, slots, potions, spent abilities, upgrades and the real turn order, then 1,000 simulated runs. It prints the real drops, the simulator's average, and P(sim at or below real) and P(sim at or above real). A result with both above about 5% is in range: bad luck, not a fault. (K6: all six fights in range; middle's Gloam fight, 4 drops, was a 12% chance.)

**Set the chain and the commit.** The record's own chain letter is used to pick the printed page. If it isn't set to a letter in `MI.PLAYED` pointing at the commit the test read, the mirror uses the wrong page (the K3W and K6 broken mirrors).

### 7.5 Check the numbers per attack

Hit rate, damage per hit and attacks per round, real against simulated, for heroes and foes (`rounds_hp.py`, `burst.py`, `dicecheck.py`). This finds cold or hot dice, and foes landing more or fewer swings than they should.

### 7.6 If it's still unexplained: record everything and mirror round by round

Write a **fight test** (like L1): one fight, from a fixed start, played several times, with every foe's HP logged after every change and every attribute recorded each turn. Then walk it turn by turn with `lockstep.py`: before each real turn, ask the simulator what it would do on the identical board, then play the real turn.

**L1 (Mine F2) as the example:** real damage taken 40, 11 and 13 against the simulator's 20, 29 and 67. The simulator reaches all three outcomes (1 in 47, 1 in 6 and 1 in 238). No map bug; Sereth's Sleep concentration breaks in round 1 in 79% of simulated runs. Decision: leave the Mine.

### 7.7 What the answer usually is

| Finding | Example | What to do |
|---|---|---|
| Wrong page, step or row | K5W | Fix the test or the generator |
| Lantern slip | K6 middle's scorecard | Add to the DM fix batch |
| Real party stronger than sized | Map Shop K5: on target for the simulator's own party, 0.6 and 1.1 with real kit | The kit rule (section 5) |
| Went in hurt | K4W | Nothing in the map; a table lesson |
| Bad luck | K6 middle Gloam (12%) | Nothing |
| A rule loop | Siege G5, the crush loop | Change the map's rules |
| A simulator gap | The Mine | Note it; fix the simulator only if it repeats |

---

## 8. The exception: the Siege

The Siege of the Lantern Tavern is hand-set, not sized: waves, the Smother, townsfolk, the lantern. It is tested with G runs, one version at a time, and the report adds townsfolk HP lost and knockouts. It has two kit finds (on the wave leaders) and a strongbox on a win (choose one of three great kit finds), so the step after it matches the expected kit either way.

---

## 9. Slip analysis

Every PROBLEM in a test goes in one of the categories rules, numbers, squares, saves, map text, other. Check each against the transcript before counting it: some are false reports by the players agent. Count per 100 Lantern replies. Real slips go in the next DM file batch, or the map file if the map's text caused them.

---

## 10. Where everything lives

| Place | What |
|---|---|
| GitHub `josephralee-oss/lantern-table`, `level1` | Everything tests read |
| `main` | What Rob's family plays |
| `maps/` | Map files and rating pages |
| `dm/lantern-table-dm.md` | The DM file (10.44) |
| `tools/sim/` | The simulator |
| `tools/tests/` | The campaign test generator, the brief, memory lines, example tests |
| `tests/` | Older test saves, expected results, the test-file rules |
| `C:\Users\josep\Desktop\Lantern\test-results\test-files\` | Test files for the runners |
| `C:\Users\josep\Desktop\Lantern\test-results\<ID>\` | Results |
| JoeMasterOverview | Decisions, the kit rule, the loadout table, the test index, open items |
