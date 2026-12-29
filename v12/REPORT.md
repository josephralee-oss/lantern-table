# Lantern Table v12: report against the brief

Written 29 December 2026, 01:18 UTC. Branch `rewrite-full`, folder `v12/`. Nothing on `level1` or `main` was touched. No paid runs were made.

## 1. Where it stands

Every file Lantern can reach has been read in full in this pass and either rewritten by hand, restructured, or checked, as the table in section 4 says for each. 70 clashes and faults were found, decided and logged in `CLASHES.md`. One AI to AI link and flow test was run, and what it found was fixed.

**Nothing in v12 has been measured for cost yet.** Every figure below that is not a file size is an estimate. The tests that would measure it are listed in `test/README.md` and need Joe's PC.

## 2. The brief, point by point

| Joe asked for | Done | Not done, or not known |
|---|---|---|
| Rules that are precise, clear and efficient, with the same route followed every time and as little thinking as possible | The rules are one file by moment of play. Joe's route is its last section. Facts that Lantern used to rebuild have fixed homes (the STATE line, the tip counter, the rating rows noted once) | Whether thinking falls is unmeasured on these files. On the old files the route cut thinking by 14% averaged over three moments, with no real mistakes in 15 replays |
| Bring down API cost per game | The files carried in play are about 120,000 characters against about 227,000: about 45% less to re-read | No whole-game cost exists for Sonnet 5.6 at low effort. The earlier whole-game figures were on Sonnet 5.5 |
| A complete rewrite: is each file needed, no duplication across files, move what is not needed in play out of the main file | The 12 hero files became 6, and the two camp pages joined the base page. The setup, hero, level-up, base and ending rules left the main file for stage pages. Rules found in two or more places were given one home: see `CLASHES.md` 21 to 70 | Each Ready mission's synopsis is still held three times (pool, map, the map's App block), because the app reads its own copy |
| A structure for how to think about each turn | `route.md`, and section 14 of `lantern.md` (word for word the same: checked) | Not yet tested inside the rewritten rules |
| The same thought process applied to every reference file, with conflicts checked | Every stage page opens with when it is used and its order of steps. Every map has the same table shapes, and the rules say which part of a map to use at each moment | |
| The files that say how to make the files | `author/map-guide.md` section 2 rewritten to match the maps; `author/file-formats.md` new | The fight simulator sections of the guide were read and left: they are the other chat's method |
| Free to restructure, copy not delete, decide clashes and log them, maps layout and wording only | Yes. The four older maps are in `maps/aside/`. Every map was checked by script so that no number, square, card, dice or quoted line was lost | Five decisions change how something plays and need Joe's eye: section 5 |
| Check the brief again; schedule more tasks if needed | This report. The pass ran as a chain of self-woken sessions, from about 23:20 on 28 December to 01:20 on 29 December | |
| One AI to AI test of links and flow | Run. Report in `test/smoke-report.md`. It found a new game's first fight using the wrong foes, and seven smaller faults. All fixed | It stopped after the first fight. Nothing after that is tested: the rest of a mission, the ending, the base visit, level-up |
| Standing rules: dice and damage in one place, the 17 rulings, hero level and campaign step, no em dashes, every file covered | Dice and damage are in `lantern.md`, Rolls. The rulings are applied. No em dash is in any game file. No bare "level" stands for hero level on a game page | Spell slots still say "level 1 slots": that is a spell level |

## 3. What the second pass found that mattered

| Fault | Where | Fixed |
|---|---|---|
| A new game's first fights used the wrong foes: the starting party rating was only on the ending page | Found by the test run | Yes |
| Level-up picks pointed at other heroes' pages, which Lantern is told never to open. Sereth and Corin had no entry at all for one pick | Hero pages | Yes |
| The setup page still said fights come from each map's Easy, Normal or Hard column | Setup | Yes |
| The author guide told authors to copy into every map the very rules this pass removed from them | Author guide | Yes |
| What a card does was written in two places with different wording (Alchemist's fire above all) | Hero creation against the kit page | Yes: the kit page is the one home |
| A rating page of 9,000 to 35,000 characters is re-read on every reply, though a mission uses three rows of it | Rating pages | Partly: the rules now say to find the rows once. The cut is for the app |
| The Siege gave the watchtower roof as three different sets of squares, and said both that the Smother goes over the wall and that it never does | The Siege | Decided: see section 5 |

## 4. Every file

Sizes in characters. "Before" is the file on `level1` that held the same material.

| File | Before (level1) | After (v12) | What was done |
|---|---|---|---|
| `lantern.md` + `route.md` | 199,300 | 59,519 | Rewritten (first pass by script from draft 1, then read in full and edited by hand) |
| `play-adventure.md` | 6,619 | 4,563 | Rewritten by hand |
| `play-challenge.md` | 4,798 | 3,305 | Rewritten by hand |
| `kit-10.md` | 20,184 | 27,438 | Read in full; deck and spell cards rewritten as tables (it grew: every card effect now lives here) |
| `stage-setup.md` (was part of the DM file) | new | 26,274 | Read in full; order of steps added, stale lines fixed; read-out text untouched |
| `stage-setup-widgets.md` (was part of the DM file) | new | 24,607 | Read; three prose pointers fixed; no code changed |
| `stage-heroes.md` | 14,917 | 15,195 | Rewritten by hand |
| `heroes/*.md` (6; were 12 files) | 31,643 | 32,603 | Read in full; rebuilt as tables by script, with missing entries filled in |
| `stage-levelup.md` | 16,156 | 15,993 | Rewritten by hand |
| `stage-base.md` (was part of the DM file, plus two camp pages) | 4,788 | 18,676 | Rewritten by hand |
| `stage-ending.md` (was part of the DM file) | new | 9,090 | Rewritten in the first pass; read in full, order of steps added |
| `campaign.md` | 38,948 | 36,474 | Read in full; rule sections rewritten as tables; scripts untouched |
| `campaign-easy.md` | 4,384 | 4,245 | Opening rules rewritten as tables |
| `campaign-normal.md` | 5,392 | 5,238 | Opening rules rewritten as tables |
| `campaign-hard.md` | 5,836 | 5,738 | Opening rules rewritten as tables |
| `author/map-guide.md` | 32,269 | 36,171 | Read in full; section 2 rewritten; clashes with the maps fixed; simulator sections left |
| `author/file-formats.md` | new | 5,448 | New |

| Map | Before (level1) | After (v12), whole file | After, the part carried in play | What was done |
|---|---|---|---|---|
| `maps/clockwork-informant.md` | 34,443 | 32,609 | 22,215 | Read top to bottom; Parts 2 and 3 rewritten by hand and checked |
| `maps/dragons-tax-bill.md` | 33,634 | 32,232 | 20,013 | Read top to bottom; Parts 2 and 3 rewritten by hand and checked |
| `maps/giants-pantry.md` | 44,006 | 42,897 | 22,797 | Read top to bottom; Parts 2 and 3 rewritten by hand and checked |
| `maps/goblin-market.md` | 28,765 | 27,418 | 15,748 | Read top to bottom; Parts 2 and 3 rewritten by hand and checked |
| `maps/library-lost-things.md` | 41,614 | 40,358 | 18,626 | Read top to bottom; Parts 2 and 3 rewritten by hand and checked |
| `maps/mole-kings-mine.md` | 34,620 | 33,263 | 18,118 | Read top to bottom; Parts 2 and 3 rewritten by hand and checked |
| `maps/pirates-of-the-duck-pond.md` | 28,647 | 27,277 | 16,029 | Read top to bottom; Parts 2 and 3 rewritten by hand and checked |
| `maps/runaway-wedding-cake.md` | 28,769 | 27,501 | 16,229 | Read top to bottom; Parts 2 and 3 rewritten by hand and checked |
| `maps/siege-lantern-tavern.md` | 49,437 | 51,427 | 38,773 | Read top to bottom; Parts 2 and 3 rewritten by hand and checked |
| `maps/talking-map-shop.md` | 31,056 | 29,759 | 18,281 | Read top to bottom; Parts 2 and 3 rewritten by hand and checked |
| `maps/the-ridge.md` | 32,785 | 30,770 | 19,208 | Read top to bottom; Parts 2 and 3 rewritten by hand and checked |
| `maps/thornwick-mill.md` | 30,953 | 30,111 | 18,295 | Read top to bottom; Parts 2 and 3 rewritten by hand and checked |
| `maps/valley-road.md` | 32,595 | 30,761 | 18,685 | Read top to bottom; Parts 2 and 3 rewritten by hand and checked |
| `maps/wake-at-crowfoot.md` | 29,190 | 27,829 | 16,308 | Read top to bottom; Parts 2 and 3 rewritten by hand and checked |
| `maps/aside/brambleford-well.md` | 13,932 | 14,912 | 9,083 | The same. Not in the mission pool |
| `maps/aside/scarecrow-strike.md` | 11,175 | 12,467 | 7,036 | The same. Not in the mission pool |
| `maps/aside/smugglers-key.md` | 11,339 | 12,887 | 7,223 | The same. Not in the mission pool |
| `maps/aside/wizards-lost-familiar.md` | 11,165 | 12,622 | 7,002 | The same. Not in the mission pool |
| 37 rating pages | 516,703 | 516,703 | whole page (one row a fight is used) | Checked by script; not changed |

The in-play set for one mission (rules, route, play page, kit page, the map's Part 2, the rating page) is 120,407 characters for The Dragon's Tax Bill with 4 heroes, and 111,864 with only the three rating rows a mission uses.

## 5. For Joe to decide

| No. | Question | What was done meanwhile |
|---|---|---|
| 45 | The Siege: does the Smother go over the wall, or only through a gate? | Through a gate only |
| 44 | The Siege: Mistress Pell's square on the watchtower | Seal B1 (the printed tile has a fence on A1) |
| 56 | Two different picks were both called Undead bane | Settled by Joe, 29 December: Pip's level-up pick renamed Stern turning (clash 71) |
| 60 | "Setting" now means Easy, Normal or Hard, so "difficulty" only means the number to roll. Keep? | Applied on the pages; the save's field is unchanged |
| 69 | The simulator sizes fights at ratings 600, 1000 and 1450. The party rating starts at 500, 900, 1450 and settles at 700, 1100, 1450. Intended? | Left alone |
| 36 | A hero still on death saves when a fight ends is steadied at once, with no roll | Applied |
| 37 | A map find whose printed card is already in a hero's hands goes on a blank card | Applied |
| | Smuggler's Key and Wizard's Lost Familiar still hand out the Scroll of Revival | Left alone; both maps are out of the pool |
| | The mission pool's synopsis could be cut to one line each (about 3,000 characters at the base) | Left alone |
| | Which version of the maps to keep: A (`maps/`) or B (`maps-route/`, the order of use written into the map) | Both kept until the tests choose |

The older open points still stand: the step raise is not in the rules; the Clockwork Informant and the Siege are drafts; the Siege has no rating page.

## 6. What to run next

All free on the Claude Code route, when Joe's PC is on. Details in `test/README.md`.

1. The three standard moments, 10 replays each, on `test/bundle-dragon-4.md` against the old files: thinking tokens and mistakes.
2. The same on `bundle-dragon-4-maproute.md`, to choose between map versions A and B.
3. Low effort against medium, and Joe's effort sentence at the fight-start moment.
4. Thinking switched off, as the floor.
5. A whole mission on Sonnet 5.6 at low, for the real base cost.
6. A second link and flow test that carries on past the first fight to an ending and a base visit.

For the app chat: `MOVED.md` lists where everything went and six things the app could do, with the size of each gain.

## 7. What this pass did not do

- It measured nothing. The size cut is certain; the thinking cut is a hope until tested.
- It changed no number, square, card or reward on any map, except the two Siege decisions above.
- It did not change the rating pages, the fight simulator's parts of the author guide, the app, the test runner or the simulator.
- It did not rewrite by hand the setup questions, the scripts Lantern reads out, or the screens' code: changing those risks more than it gains.
