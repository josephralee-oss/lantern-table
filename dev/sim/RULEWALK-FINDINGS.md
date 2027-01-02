# Rules walk: first pass, 2 January 2027

`dev/sim/rulewalk.py` walks each recorded fight turn by turn with the engine's board kept in step with the record, and at every real attack roll asks the engine what it would have needed there. No dice, no habits. Nothing in `best.py` or `v12/` was changed by this.

| Set | Fights | Hero attack rolls | Foe attack rolls | Moves |
|---|---|---|---|---|
| Hero level 1, the Dragon (`tests/l1-records`) | 33 | 148 | 134 | 129 |
| Hero level 2, the Ridge (2 Jan) | 18 | 220 | 291 | 176 |
| Hero level 2, the Mine (30 Dec, 1 and 2 Jan) | 16 | 228 | 250 | 163 |

## Agrees

- **Movement.** 468 moves: none farther than the engine allows in one move. 8 onto a square the engine has no path to (3 are Corin's Potion of climbing; 5 to look at: Bat A5 and E4, Eel D2, Newt C2).
- **The foes' numbers against each hero,** in the open: the highest die that missed and the lowest that hit sit either side of the engine's number for the Mine's beetles and diggers, the Ridge's leader and spear hunters, and the Dragon's leader.
- **Hand-to-hand reach:** after false alarms are taken out, 4 blows in 596 from a square the engine does not count as beside the foe.

## Engine faults (the page and the table agree with each other, the engine differs)

| No. | Fault | Evidence | Effect |
|---|---|---|---|
| E1 | Off-hand attacks add the ability bonus to damage. `lantern.md`, Turns: an off-hand attack "adds no ability bonus to damage" | Table: Brannoc's off-hand dagger 1 damage (engine's least 3); Hilda's second axe 1, 2, 3 (engine's least 4) | The engine's Brannoc does 2 more a hit with his off hand, twin-axe Hilda 3 more |
| E2 | The hero level 1 replay (`replay_best.py`) does not take a hero's armour class from the record | Tamsin: record 16, engine 14, in all 13 old-heroes fights at hero level 1 | The hero level 1 replay of the old heroes had Tamsin 2 too easy to hit. `replay_l2.py` already takes it |

## Table faults (the engine follows the page, Lantern did not)

| No. | Fault | Evidence |
|---|---|---|
| T1 | A shot or ranged spell with a foe beside the shooter is at disadvantage (`lantern.md`, What changes a roll). Applied 48 times of 58; missed 10 (9 at the Mine, 1 at the Ridge) | One die rolled where the record's squares put a foe beside the shooter |
| T2 | Cover from printed squares not applied to the bow hunters' shots at Hilda in the Ridge's second fight | 9 rolls where the engine gives plus 5: the table hit on 14, the number with no cover |

## Correction to what Joe was told on 2 January (ruling 16)

"Lantern never applied cover in 24 fights" was too strong. At the squares the real heroes stood on, the engine also gives NO cover for shots at the outcrop in the Ridge's first fight. The 94% "into cover" figure was the engine's own Tamsin and Sereth shooting from worse squares than the real players chose. So on the outcrop the gap is where the engine stands its shooters (a habit), not a rule. T2 is the only place the walk shows the table skipping cover.

## The walk cannot tell yet

- **The exact number needed** where Bless or a Bardic die was in play: the record has the die and hit or miss, not the number Lantern asked for. Hilda's hammer at the Ridge reads one easier than the engine (table hit on 7, engine needs 8) and Brannoc's blade two easier at the Mine; either is Bless. The transcripts give the number on every roll line ("8 or more hits"): the next pass reads it from there.
- **Hero level 1 foes' armour class and attack bonus:** the hero level 1 records have no `ac` or `to_hit` for foes, so the engine falls back to 12 and plus 4.
- **Conditions** (asleep, hidden, glowing): not carried turn by turn in the record.
- **Who was chosen and where they stood:** that is the habit check, not yet run.

# Second pass, 2 January: the habit walk and the dice

`dev/sim/habitwalk.py`: the same walk, but before each real turn the engine is asked, on a copy of that exact board, what table play would do there (20 dice streams a turn), and the real turn is then played so both stay in step. `rulewalk.py` now also counts dice luck: hits expected from the number needed against hits rolled.

A fault of my own found and fixed on the way: the first version reused a handful of dice seeds for every copy, which made the engine's foes look as if they did twice the real damage. Every copy now has its own dice.

## From the same board, turn by turn, the engine is close to the table

Damage done in a turn, engine as a share of real:

| Set | Fights | All heroes | Leader | Followers | Foes' hit rate: real, engine |
|---|---|---|---|---|---|
| Hero level 1, the Dragon | 33 | 101% | 96% | 130% | 43%, 42% |
| Ridge, first fight | 9 | 89% | 156% (16 turns) | 101% | 44%, 44% |
| Ridge, second fight | 9 | 121% | 80% | 89% | 48%, 39% |
| The Mine | 16 | 112% | 107% | 115% | 42%, 41% |

The recorded dice are fair overall (970 single-die rolls at hero level 2: mean 10.4 for foes, 10.75 for heroes; spread as fair dice give).

## Last night's five "misses", re-read with the dice counted

| Fight | Runs | Real against engine (hit points lost) | Dice | Reading |
|---|---|---|---|---|
| Ridge F1, new heroes | 6 | 53.5 against 74.2 | Even (heroes +0.0, foes +0.4 and -0.3 standard deviations) | A true miss: the engine is about 40% too hard here |
| Ridge F2, new heroes | 6 | 78.2 against 54.7 | Foes in round 1: 20 hits where 11.8 were due (+3.2), cover left out of the sum | Mostly the dice. The engine's heroes also do 121% of real from the same board |
| Mine, the hall, old heroes | 6 | 27.7 against 37.4 | Heroes +1.9 | Partly the dice |
| Ridge F1, old heroes | 3 | 22.7 against 46.7 | Heroes +1.9, foes -0.5 and -1.1; two of four hurlers slept each time (1.2 due) | Three lucky fights on top of the same true miss as the new heroes |
| Ridge F2, old heroes | 3 | 21.3 against 26.0 | Foes +1.1 then -1.5 | Close |

So "the engine missed all five" was the wrong reading: I set single small samples against the engine's average without counting the dice. One fight is a true miss (the Ridge's first, about 40%), one was a streak, and three are within what three to six fights can show.

## Habit differences the walk shows (engine against the real table, same board)

| No. | Difference | Evidence |
|---|---|---|
| H1 | Brannoc hangs back and shoots; the real Brannoc fights hand to hand | Ridge F1: the table hand to hand on 28 of 31 turns, the engine from range on 13 of those. Foes beside his end square: real 1.39, engine 0.55 (Mine: 1.85, 1.15). The real Brannoc fell most |
| H2 | Heroes pick the weakest foe; the table more often picks the nearest and the leader | Corin at the leader: real 33 to 57%, engine 11 to 33%. Pip, Tamsin the same way. Weakest: engine 85 to 100%, real 65 to 87% |
| H3 | The foes attack on nearly every turn; real foes lose more turns | Ridge F1: turns with an attack real 92%, engine 99%; attack rolls a turn 1.04, 1.11 |
| H4 | Sereth at the Mine does 190% of the real Sereth's damage | The engine: Magic Missile or its scroll nearly every turn. The table: Sleep, the Burning Hands scroll, flash powder, Disengage, going for the stone |
| H5 | Pip at the Ridge does 62% and 81% of the real Pip's damage; at hero level 1, 155% | Not yet broken down |
| H6 | Where shooters stand: the engine's run of play puts Tamsin and Sereth behind printed cover on the Ridge (94% of shots); from the real squares 40 to 73% of real shots also cross a cover square by the engine's board | Whether Lantern asked for the covered number on those is the transcript pass, not yet done |
| H7 | Pip opens with Bless in every real old-heroes fight at the Ridge; the engine in 43% | Replay of 2 January |

None is changed yet.

## Still to do

The exact number Lantern asked for on each roll, from the transcripts (settles cover, H6 and ruling 16). Conditions turn by turn (asleep, hidden, Mockery's disadvantage) are only roughly kept in step. Hero level 3 not walked.

# Third pass, 2 January: fixes tried against the Ridge's first fight (Joe's go, 10:26)

| Item | What was done | Result |
|---|---|---|
| E1, off-hand damage | **Withdrawn.** The engine already leaves the ability bonus off an off-hand blow (`strike(..., offhand=True)`). The rules walk compared against the main-hand figure; that was the walk's error | No engine change |
| E2, recorded armour class | `replay_best.py` now takes each hero's armour class from the record (NORECAC=1 for the old way) | Hero level 1 replay: old heroes' road fight 11.5 to 11.4 against a real 12.3. Negligible: Tamsin is seldom attacked |
| H1, Brannoc shoots | Chance of the shortbow habit from hero level 2 cut from 0.55 to 0.15 (`BRANBOWP`); hero level 1 unchanged | Same kind of attack as the table: 54% to 71% of turns. Ridge F1, new heroes: 74.2 to 74.0 against a real 53.5. **Does not close the gap** |
| H2, nearest or weakest | Switch `NEARP` (chance a shooter picks the nearest foe) tried at 0, 0.5, 1 | Same-target rate moves both ways (Tamsin +6 at the Ridge, -9 at the Mine; Corin +18 at the Mine). Not adopted: default 0 |
| H3, foes lose turns | **Withdrawn as shown.** The walk does not keep asleep or held in step, so the engine's copy attacks with foes the table had asleep | |
| H4, Sereth at the Mine | **Withdrawn.** The walk does not use up one-use cards, so the engine's copy fired the Magic Missile scroll on every turn | |
| H5, H7 | Not changed | |

Unchanged checks after: hero level 1 falls 1.8017, hero level 2 0.2433 (as before; that party has no Brannoc).

## `fromround.py`: where the Ridge's first-fight gap is made

The engine is started from the table's own board at the start of round N and plays on.

| Starts from the table's board at | Ridge F1, new heroes: hit points lost from there, real against engine | Rounds from there |
|---|---|---|
| Round 1 | 54.3, 84.3 (155%) | 5.3, 8.3 |
| Round 2 | 37.0, 73.1 (197%) | 4.3, 7.5 |
| Round 3 | 18.0, 37.2 (207%) | 3.3, 5.2 |
| Round 4 | 8.8, 14.8 (168%) | 2.3, 3.1 |

The Mine's first fight by the same test: 86%, 107%, 117%, 106%. The Ridge's second: 70 to 84% (the dice streak).

So at the Ridge's first fight the engine loses about twice what the table lost from ANY round's board: the gap is in how the engine plays on, not in the opening. Inside it (80 plays a record, from round 1): falls 3.5 against 0.8; heals 8.4 against 5.2, of which 2.9 stand a downed hero up (the table: none); Brannoc is up for 3.8 of 6.2 rounds. The engine's party falls into a down-and-revive spiral the table never entered. Turn by turn from the table's board the two sides are within 10 to 20%, so the spiral is made of small edges, and this fight sits near a tipping point (Brannoc on 17 hit points and armour class 13 among five foes).

A correction: the "real heroes do half as much again a round" figures of last night counted rolled damage, overkill included (131 on foes with 110 hit points). Counted as hit points actually removed, the table does 20.7 a round and the engine 14.3.

Not yet explained: what tips it. Healing when a friend is at two fifths is already in the engine. Still to try: the leader (Old Flint does 156% of his real damage a turn, on 16 turns), Faerie Fire as the table used it, and the transcript pass for the exact numbers.

# Fourth pass, 2 January 11:00: the earlier simulator, on Joe's prompt

Joe: "a lot of the simulator bugs were worked out on a previous version. If you are still stuck review the previous attempts."

**The same hunt was made on 24 December** (chat "Android app pass 1 plan", turns 1187 to 1190) with the earlier engine (`mapsim.py`). Same symptom: hurt heroes go down far more in the simulator, each fall costs his turns and a healer's, and the fight drags. Tried then and found NOT to be the cause: foe numbers, foe targeting, Sleep, spent abilities, better weapons from the save, earlier healing by Pip (each moved the replays 1 to 3%). The reading then: single fights on four runs sat 0.57 to 1.49 times the simulator, but across 46 fights first fights were 13% harder and climaxes 13% softer than it said. The advice then was to stop hunting inside single fights and correct for the measured average.

**The earlier engine reads last night's Ridge fight about right; the new one does not.** `fight_audit.py` (the earlier engine) on `ridge-f1-2jan-data.jsonl`, old heroes, three real fights:

| | Real | Earlier engine (`mapsim`) | New engine (`best.py`) |
|---|---|---|---|
| Hit points lost | 26.0 | 31.3 | 46.7 |
| Falls | 0.33 | 0.84 | 1.21 |
| Rounds | 5.3 | 5.1 | 6.9 |
| Foes' attacks | 10.7 | 15.2 | 19.2 |

The rating pages were sized with the earlier engine (main fight: 0.5 falls). The table's 0.33 and 0.83 at the Ridge sit on that target. So the page is about right and the new engine is what drifted: its heroes take the same 110 hit points off the foes in 6.9 rounds where the earlier engine and the table take 5.1 and 5.3.

Where the new engine's heroes lose it, per turn up, old heroes at the Ridge (real, new engine): Hilda 6.71, 6.08; Pip 2.43, 1.92; Sereth 5.13, 4.58; **Tamsin 8.33, 4.95**. Tamsin is two thirds of the gap: in the new engine 94% of her shots cross a printed cover square, 26% are at disadvantage with a foe beside her, and Bless is up in 43% of fights against the table's every fight; she hits 58% against the table's 87%.

Also tried this pass and not the cause: the leader living longer (NEARP=1 takes Old Flint's turns from 2.95 to 2.35; hit points lost 86.7 to 85.5), Brannoc slipping away after a blow (removed as a habit: 3 uses in 17 real fights; no change in the result).

Consequence: the new engine's figures from hero level 2 up (the sweeps' base values, the base picture) read too hard until this is ported across. Hero level 1 is not affected in the same way (replays within 15%).

Next: set the two engines side by side on the same records, hero by hero, and carry across what the earlier one does that the new one lost (where shooters stand, the step away from a foe before shooting that was fixed on 24 December, Bless), each as a switch proven with `fromround.py`.

# The gate, 2 January 11:20 (`regress.py`, 300 plays a set)

| Fight | Hero level | Real fights | Table: hit points lost, falls, rounds | Earlier engine | Moves engine | Earlier as a share | Moves as a share |
|---|---|---|---|---|---|---|---|
| Ridge F1, old heroes | 2 | 3 | 26.0, 0.33, 5.3 | 32.9, 0.93, 5.1 | 46.7, 1.21, 6.9 | 127% | 180% |
| Ridge F2, old heroes | 2 | 3 | 21.3, 0.00, 5.0 | 22.5, 0.51, 3.9 | 26.0, 0.42, 5.5 | 106% | 122% |
| Mine F1, old heroes | 2 | 5 | 45.8, 0.60, 6.8 | 47.4, 1.14, 5.9 | 50.8, 1.30, 6.2 | 103% | 111% |
| Mine F2, old heroes | 2 | 5 | 25.2, 0.80, 4.0 | 26.5, 0.69, 4.7 | 37.4, 1.50, 5.2 | 105% | 148% |
| Map Shop F1, old heroes | 3 | 5 | 70.4, 0.40, 7.8 | 57.3, 0.86, 6.8 | 57.4, 0.88, 6.7 | 81% | 82% |
| Pantry F1, old heroes | 4 | 3 | 51.0, 0.33, 6.7 | 59.7, 0.21, 6.4 | not built | 117% | |
| Circus F2, old heroes | 4 | 3 | 87.3, 1.00, 6.7 | 76.4, 0.21, 6.5 | not built | 88% | |
| Ridge F1, new heroes | 2 | 6 | 53.5, 0.83, 5.3 | no Brannoc or Corin | 73.9, 3.05, 7.5 | | 138% |
| Ridge F2, new heroes | 2 | 6 | 78.2, 3.83, 6.8 | no Brannoc or Corin | 54.7, 1.47, 5.9 | | 70% |
| Mine F1, new heroes | 2 | 5 | 84.2, 3.00, 8.2 | no Brannoc or Corin | 84.7, 2.96, 7.7 | | 101% |

Weighted by fights: the earlier engine 97% of the table over its seven sets, every set between 81% and 127%. The moves engine 113% over the five old-heroes sets and 104% with the new heroes, but set by set from 70% to 180%. The earlier engine cannot play Brannoc or Corin; the moves engine is not built at hero level 4.

A caution on "carry it across": the earlier engine's Tamsin has advantage on any shot when she has not moved (its reading of Steady aim, with the reference party's kit), which the rewrite's card does not give. So some of its speed comes from an assumption, not a fix. Each piece carried over has to be proven against the records, not copied.

The rule is now in `v12/author/test-routine.md`, "The gate".

# Step 1, 2 January 11:45: cover settled from the transcripts

`rulewalk.py` with `TRANS=1` reads the number Lantern asked for on each hero's attack roll from the transcript beside the record and sets it against the engine's number on the same board. 470 of the 1,163 roll lines could be tied to a recorded attack (the rest are repeats of a line, free swings and rolls the record files under another target).

**The Ridge (199 rolls with a known weapon):**

| Kind of roll | Rolls | Lantern's number equals the engine's with no cover | Other |
|---|---|---|---|
| Hand to hand, no Bless | 109 | 98 | 8 higher by 1 or 2 (Hilda), 3 lower |
| Hand to hand, Bless up | 55 | 47 | 8 lower by 1 to 4 (Bless folded into the number instead of a d4 added) |
| Shot in the open | 19 | 18 | 1 |
| Shot across a printed cover square (the engine gave plus 2 or plus 5) | 16 | 12 | 2 at plus 2, 2 at plus 1 |

So the engine's armour classes and attack bonuses are right (163 of 183 exact), and Lantern does not give cover for printed squares.

**And Lantern is right not to.** `lantern.md`, Fights: "The fight's On the squares table names its hiding squares, cover, height, traps and timers: use those and no others." The Ridge's tables name no cover; the Dragon's say "Cover and height: None" for the road and the vault and name one boulder in the cave. The engine had carried over the earlier engine's rule of 17 December (cover from every printed rock, bush and wall square in the line), from before the rewrite put cover in the fight tables.

**Engine fault E3, fixed:** `best.py` `cover()` now gives cover only from squares a fight names (`EXTRA[fi]['cover']`; the Dragon cave's boulder is in). `PRINTEDCOVER=1` gives the old way. Ruling 16 is withdrawn: it was already the rule.

The gate after it (250 plays; moves engine before, after; table):

| Set | Before | After | Table |
|---|---|---|---|
| Ridge F1, old heroes | 46.7, 6.9 rounds | 45.4, 5.8 rounds | 26.0, 5.3 rounds |
| Ridge F2, old heroes | 26.0 | 22.7 | 21.3 |
| Mine F1, old heroes | 50.8 | 49.1 | 45.8 |
| Mine F2, old heroes | 37.4 | 37.7 | 25.2 |
| Map Shop F1, old heroes (hero level 3) | 57.4 | 56.1 | 70.4 |
| Ridge F1, new heroes | 73.9 | 78.1 | 53.5 |
| Ridge F2, new heroes | 54.7 | 56.7 | 78.2 |
| Mine F1, new heroes | 84.7 | 84.8 | 84.2 |

Fight length at the Ridge is now right with the old heroes (5.8 against 5.3) and the Ridge's second fight is inside the line (107%). The hit points lost in the Ridge's first fight are not: cover had been shielding the engine's heroes from the hurlers' rocks as well as the hurlers from the heroes, so taking it away speeds both sides. What is left there is on the foes' side: 19 attacks a fight in the engine, 15 in the earlier engine, 10.7 at the table. The Mine's hall (150%) is also outside.

Unchanged checks moved, as they should: hero level 1 falls 1.8017 to 1.8000; hero level 2 0.2433 to 0.2433 (hit points 23.3233 to 23.3217). The Dragon's road and vault have almost no printed cover.

Also seen: the Mine's records show Lantern asking for a lower number than the engine on 22 of 60 unblessed hand-to-hand rolls (by 1 to 5). Not yet explained (a Bless or Bardic die the walk does not know about, or the foe's armour class); for step 2.

# Steps 2 and 3, first pieces, 2 January 12:20

**A fault in my own walks, fixed.** `habitwalk.py` and `fromround.py` built their own start for each fight (hit points, armour class, slots) and left out the recorded turn order and spent abilities, so they started poorer than `replay_l2.py` does from the same record. They now use the replay's own set-up code (`rulewalk.start`). The from-round table given at 10:45 read too hard because of it. Corrected, Ridge F1 new heroes (real, engine from the table's board): round 1 54.3, 77.4 (142%); round 2 37.0, 57.6 (156%); round 3 18.0, 27.4 (152%); round 4 8.8, 8.8 (100%). The reading stands (the engine loses more from any early round's board) but the size was overstated (it had said 155 to 207%).

**Leader first: carried over from the earlier engine (inventory piece 29), now on from hero level 2** (`LEADFIRST=0` for the old pick). The table's heroes at the Ridge put 4.7 rolls on Old Flint and 0.7 on the rest while he stood (old heroes) and he lived 1.7 turns; this engine's put 6.8 on him and 9.2 on the rest and he lived 4.3. On six sets (80 plays a record): Ridge F1 old 43.1 to 40.2, new 78.4 to 75.2; Ridge F2 old 22.3 to 19.2, new 56.5 to 54.7; Mine F1 new and F2 old within the noise.

**Faerie Fire, looked at and NOT changed.** The table's Corin cast it in round 1 in 5 of 6 Ridge F1 fights, three times on a block that held Old Flint, and 33 of the heroes' 135 attack rolls then had two dice. With the habit switched on the engine puts it on the four hurlers (the fullest block) while the heroes go for Flint: 2.4 of 16.7 rolls at a glowing foe, and no gain (76.0 to 79.5, inside the noise). To be worth anything the block has to be chosen for who the party will attack next, not for how many it holds.

**The gate now** (300 plays a set; moves engine at 11:20, now; table):

| Set | 11:20 | Now | Table | Now as a share |
|---|---|---|---|---|
| Ridge F1, old heroes (3) | 46.7 | 39.9 | 26.0 | 153% |
| Ridge F2, old heroes (3) | 26.0 | 20.6 | 21.3 | 97% |
| Mine F1, old heroes (5) | 50.8 | 44.7 | 45.8 | 98% |
| Mine F2, old heroes (5) | 37.4 | 36.4 | 25.2 | 144% |
| Map Shop F1, old heroes, hero level 3 (5) | 57.4 | 55.3 | 70.4 | 79% |
| Ridge F1, new heroes (6) | 73.9 | 77.2 | 53.5 | 144% |
| Ridge F2, new heroes (6) | 54.7 | 54.8 | 78.2 | 70% (the dice streak) |
| Mine F1, new heroes (5) | 84.7 | 77.4 | 84.2 | 92% |

Weighted over all eight: 99% of the table (104% at 11:20). Old heroes at hero level 2 alone: 118%. Three sets are inside the line that were not; still outside: the Ridge's first fight (both parties), the Mine's hall. Not through the gate at hero level 2 yet.

Unchanged checks: hero level 1 as before (1.8000); hero level 2 moves with leader-first, as it should.

Next to look at: the Mine's hall (144% here, 109% in the earlier engine: the cleanest side-by-side left), then the new heroes at the Ridge (Corin's support: Bardic Inspiration 1.3 a fight at the table, 0.3 here; Faerie Fire's block).

# December's findings set against the moves engine, 2 January 12:55

Joe asked for the problems found in the December chat to be listed and the unchecked ones looked at. Checked here:

| December finding | Moves engine |
|---|---|
| Tamsin had Steady aim at hero level 1 | Not here: Steady aim is a pick (`steadyaim`), never given by itself |
| Hunter's Mark never recast from a slot | Recast from a slot: yes. Carried into the next fight: only as a before-the-fight setting, so a whole-mission run loses it; replays start from the record, so the gate is not affected |
| Tamsin swapped to a dagger beside a foe | Keeps the longbow |
| Pip too far forward; Hilda steps out | **Who the foes attack matches the table.** Share of foe attack rolls, real then engine (`whohit.py`, `/tmp/fr5.py`): Ridge F1 old heroes Hilda 76, 75; Tamsin 21, 24; Pip 0, 1. Ridge F1 new heroes Hilda 55, 62; Brannoc 39, 34. Mine F2 Hilda 51, 47; Sereth 35, 38; Pip 9, 7; Tamsin 6, 8. So where heroes stand is not the cause of the three sets outside the line |

What does differ on those three sets is how many attacks the foes get: Ridge F1 old 11.3 real, 16.9 engine; Ridge F1 new 19.7, 28.4; Mine F2 13.8, 16.7. Same targets, more attacks: the engine's heroes clear the foes more slowly from round 2 on. This is the same shape as the 24 December finding for the climaxes (real heroes took 18 to 20 foe hit points a round, the earlier engine 12 to 15), which was traced then to Tamsin.

Found on the way: `replay_l2.py` read "Plus 1 to hit" from the record for Hilda and Pip only, so Tamsin's masterwork bowstring at the Mine was dropped. Now read for her too (`NOBOWHIT=1` for the old way). Mine F2: 36.4 to 35.4, inside the noise.

Cover from creatures: Joe ruled on 21 December that a shot past another creature gets half cover and it went into the earlier engine. `lantern.md` (Fights) now says a fight's own table names its cover "and no others", Lantern plays it that way, and no CLASHES row records the change. Joe, 12:43: no cover from creatures for now; it can be added later (clash 205). The earlier engine is to have it switched off.

**Creature cover off in the earlier engine** (`OPTS='{"nobodycover":1}'`, 300 plays, with then without creature cover, as a share of the table): Ridge F1 122 to 134%, Ridge F2 106 to 115%, Mine F1 107 to 106%, Mine F2 112 to 107%, Map Shop 83 to 72%, Pantry 118 to 115%, Circus 88 to 87%. Small and mixed, no better overall. Left as a switch; the default stays until the pages are next sized, when it should go off with everything else that has changed.

# Why the foes get more attacks: each hero's clock, 2 January 13:15

`heroclock.py` (each hero's attack rolls, hit rate, damage; real against the engine playing on from the table's round 1 board).

**Ridge F1, old heroes (3 fights). Not slower heroes: sleeping foes.** Foe hit points off a turn, real then engine: Hilda 7.2, 6.3; Tamsin 7.3, 7.1; Sereth 6.4, 6.7; 110 a fight both. Foe attack rolls by round, real: 5.3, 4.3, 1.0, 0.7, 0; engine: 5.8, 4.1, 2.9, 1.7, 0.8. Rounds 1 and 2 agree; the whole gap is from round 3. The real Sereth cast Sleep on the four hurlers of the outcrop in round 1 in 3 of 3 fights; 2, 2 and 3 of them fell asleep (both saves failed, rolled and applied correctly by Lantern: the DICE lines show them) and slept until a hero woke them with a hit, the awake foes being cleared first. That is 7 asleep of 12 targeted where the card's odds (save +1 against 13, twice) give 3.6: about a 1 in 30 run. The engine casts Sleep in 0.8 of these fights and gets about 1.0 sleeper. So most of this set's 153% is the foes' dice on two saves, in three fights, which a replay from the fight's start cannot allow for. The luck count in `rulewalk.py` counts attack rolls only: it should count foes' saves against Sleep too.

**Mine F2, old heroes (5 fights). The "lower numbers" are Bless.** Lantern rolls the Bless d4 itself before the attack and asks for the number less that die ("Your Bless rolled a 4, so you need 3 or more"). The walk did not know Bless was up, so it listed these as unexplained, and last night's note called it a fault ("Bless folded into the number"): it is neither, the d4 is rolled and used. Pip cast Bless in round 1 in 3 of these 5 fights. Hit rates real then engine: Hilda 86, 73%; Tamsin 92 to 100, 76 to 79%. With Bless in 3 of 5 and the heroes' dice already known to be 1.9 standard deviations high here, this set is mostly dice as well.

**Ridge F1, new heroes (6 fights). Here the heroes are faster at the table.** Rounds 5.3 real, 7.4 engine. From round 2: Hilda 1.70 attack rolls a turn against 1.25 and 10.7 damage a hit against 7.7 (9.4 foe hit points a turn against 5.7); Brannoc 11.8 a hit against 7.6. Real Action Surge 1.2 a fight, all in rounds 1 and 2. This is the one set of the three where the engine's heroes are really short, and it is the set with six fights. Next: Hilda's and Brannoc's damage a hit (what the new-heroes Hilda carries; how often Sneak Attack lands; rolls against glowing foes).

Sereth at the Ridge: Sleep in round 1 in 6 of 6 recorded fights (then Magic Missile in round 2 in 5 of 6); at the Mine, with none to two slots and a scroll in hand, never. The engine's 0.8 stays.

# The widest miss, looked at step by step: Valley Road F2, new heroes (201%), 2 January 18:55

Two real fights (29 and 23 hit points lost; 5 and 4 rounds), the moves engine 52 to 55 and 7.1 rounds from the same starts. The party went in with no spell slots at all.

**Rounds 1 and 2 agree.** Damage to the heroes, real fight 1: 18 then 14; engine 14.7 then 12.3. Foe attack rolls: 6 and 5 real; 5.7 and 5.3 engine. The whole gap is from round 3: the real foes made 4 more attack rolls and none hit; the engine's make 13 more.

**Most of it is the foes' dice.** Over the two fights the foes rolled 32 attacks (d20 average 9.5 and 8.8) and hit 11 times where the heroes' armour classes make 16.2 the expected number. Five hits short at about 6.5 each is about 17 hit points a fight: with ordinary dice the real figure would be about 46, and the engine's 52 to 55 about 115 to 120% of it, not 201%.

**What is left is three habits,** each seen in both fights:

| | Table | Engine |
|---|---|---|
| Brannoc | Vanish, then a stab from hiding with advantage and Sneak Attack (Vanish 1.0 a fight); 8.7 foe hit points a turn | Vanish 0.1 a fight; 5.7 a turn |
| Pip, round 1 | Divine Spark to harm the leader (8) when nobody needs healing yet | Keeps Divine Spark to heal |
| Potions | Poured into a downed friend the same round, as a bonus action, and the giver still attacks: 4 of the 7 potions in rounds 1 and 2 | About the same number of potions, spread over seven rounds; heroes lie down longer (2.98 falls against 1.5) |

Who the foes go for also differs in fight 1 (table: Corin 9 rolls, Hilda 6; engine over the set: Hilda 11.5, Corin 6.3, Brannoc 4.0, Pip 2.2 of 24), on one fight.

**For the gate:** a set of two or three fights cannot be read without the foes' luck. `regress.py` should carry, beside each real figure, the hits the foes were due against the hits they made (and the same for saves against Sleep), so a set like this one or the Ridge's first fight with the old heroes shows as dice and not as an engine fault.

# Luck on every set, the Circus in the earlier engine, and the lean, 2 January 19:30

**Luck (`luck.py`).** Over the 19 hero level 2 sets the dice were close to fair: foes 1,270 attack rolls averaging 10.35, heroes 1,435 averaging 10.34; the foes hit 544 times where armour classes made 566.7 due, and did 95% of their dice's expected damage a hit. Set by set they were not: Pantry F2 old heroes 24 hits for 16.8 due; Valley Road F2 new heroes 11 for 16.2; Mine F2 old heroes 21 for 27.3; Ridge F1 new heroes 45 for 54.1; Ridge F2 new heroes 84 for 71.8. The correction used is the real hit points lost times due over made: foes' attack rolls only, and linear, so it leaves out the heroes' dice, saves, damage dice and the knock-on of a fall.

**A counting fault of mine in the gate, fixed.** `fight_audit.py` counted real damage past 0 (overkill) while both engines stop at 0, so the real figure on every old-heroes set was 7 to 15% too high and both engines read too easy there (new-heroes sets took the record's own figure and were right). Now like for like (`GROSSLOST=1` for the old count). Like for like and weighted by fights: the moves engine is 99% of the table raw and 95% with the foes' luck taken out; the earlier engine 114% raw and 104% with it out.

**The lean.** With luck out, 15 of the 19 sets sit a little under 100% in the moves engine (typically 77 to 98%) and four well over (Ridge F1 both parties 150 and 120%, Mine F2 old 116%, Valley Road F2 new 137%). Checked and ruled out as causes: who the foes attack and how many attacks they make (they match, Pantry F2 and earlier sets); the foes' damage a hit (95% of the dice, which pushes the other way); foes' turns without an attack (4% of real turns, also the other way). Part of the lean as first reported was the counting fault above. What is left, about 5% overall, is the size of the luck correction itself and is not established as a fault. The four sets that read hard share the finding already made: the engine's heroes press less hard early than real players (Brannoc's Vanish and Sneak Attack, Hilda's Action Surge, Divine Spark to harm, potions into a downed friend at once).

**The Circus's second fight in the earlier engine (227% raw, about 166% with luck out).** Not the brake: with the objective switched off the figures are the same. It is round 1: the engine has 8.4 foe attacks where the table had 5.0 from the same five foes, 3.5 of them on Hilda, who starts on 7 hit points in the ring entrance; she falls in round 1 in the engine (1.0 falls in that round against none at the table) and never gets going (11 foe hit points a fight against a real 35), and the fight runs away (4 falls). At the table the heroes who act before the tumblers heal her first (a potion and Healing Word took her from 1 to 14 in the first fight) and Sleep took Lark out in the second. Why five foes make 8.4 attacks in one round in that engine is not found.

# Round 1 of second fights, 2 January 19:55

Round 1 damage to the heroes, real against the moves engine from each record's own start (`replay_l2.py`, 200 plays a record): first fights, old heroes 15.2 and 14.8, new heroes 19.6 and 18.8 (97 and 96%); second fights, old heroes 13.4 and 10.7 (80%), new heroes 25.2 and 16.0 (63%). The largest single gap: Ridge F2, new heroes, first run, 41 against 13.9 (the foes rolled 17, 16, 14, 19, 15, 5: five hits of six, four on Hilda's armour class 18, for 9, 8, 6, 9, 9).

In all nine second-fight sets the number of foe attack rolls in round 1 agrees (real 3.7 to 8.0 a fight, engine 4.1 to 6.2). Over the 29 second fights the foes made 158 round 1 attack rolls: 80 hits where the armour classes they attacked made 71.4 due, 10 natural 20s where 7.9 were due, 515 damage where their dice make 456. So, a fight: real 17.8; the same attacks with fair dice 15.7; the engine 12.9. (First fights, 34: real 17.4, fair dice 18.5, engine 16.8.)

So the second-fight gap in round 1 is two things of about the same size. Dice: about 2 hit points a fight. Targets: about 3. The real foes' round 1 attacks fall on softer heroes than the engine's: their due hit rate is 45% against the engine's 38%. Valley Road F2: Sereth takes 4.0 of the 5.7 round 1 rolls with the old heroes, Corin 3.0 of 6.0 with the new; Pantry F2 new heroes: Brannoc 5.5 of 8.0; in the engine Hilda takes the largest share in every one. The maps' second-fight squares put Player 4 (and at the Pantry Player 3) nearest the foes, and the engine's Hilda steps in front before they arrive, whatever her hit points; at the table a worn Hilda often drinks or holds where she is. This is the December finding again (Valley Road moths: "the simulator gets her to the front faster than real players do").

# Three habits verified on the 29 second fights and put in, 2 January 20:15

Counted over every recorded second fight (`/tmp/habits.py`; a fight, real then engine before): Vanish 0.83, 0.40; Divine Spark to harm 0.24 old heroes and 0.58 new, 0 and 0; Divine Spark to heal 0.35 and 0.17, 0.42 and 0.62; potions handed to a friend 1.00 old and 1.75 new, 0.83 and 0.73; Action Surge 0.35 and 0.58, 0.35 and 0.50 (no difference: withdrawn). The fallen new heroes were got up in the same round 90% of the time.

Not a habit after all: "a worn Hilda holds back". She moved up and attacked in round 1 in 22 of the 29 second fights (19 of 33 first fights). And the "softer targets" figure of the 19:55 note was overstated: the due hits were worked out from plain armour class, without Sereth's Shield.

In `best.py`, each behind a switch, hero level 2 and up: Vanish is free, as its card says, so it goes with both blades (`NOFREEVANISH=1`); Pip uses Divine Spark on a foe in rounds 1 and 2 when nobody is at half or less (`SPARKP`, 0.3 a turn; 0 for the old way); a potion goes to the friend beside you in most need, the fallen first, else one at a third or less (`OLDPOTION=1`). Counts after: Vanish 1.00; Divine Spark to harm 0.19 and 0.27, to heal 0.32 and 0.45; potions to a friend 1.08 and 1.07. Unchanged check: hero level 1 the same (1.8, 30.6783); hero level 2 moves, as it should (0.2117, 22.92 to 0.2083, 22.385).

**The gate barely moved.** Raw shares before and after: Valley Road F2 new heroes 201 to 184%; Ridge F1 new heroes 144 to 141%; Mine F2 old 150 to 148%; and the sets that read easy a little easier (Ridge F2 new 70 to 67%, Mine F1 new 92 to 88%, Pantry F2 new 93 to 89%). So these habits are real and now matched, and they are not what separates the engine from the table on the sets that miss.

## All moves, real against the moves engine (2 Jan 2027, evening)

Joe, 19:13: "check all the moves that the AI used (with quantity) and measure against the simulator"; 19:21: "put all the habits in... Not just these".
All 63 recorded hero level 2 fights (34 old heroes, 29 new heroes). Tools: `movecount.py`, `movecount2.py` (whole fights), `habitctx_*.py` (turn by turn, board in step with the record; run with `habitctx_run.py <script>`), `gate_luck.py` (moves engine, hero level 2 sets, foes' luck out).

Every move was on offer to the engine; the gaps were habits. Caution on the turn-by-turn walk: it does not mark once-a-fight abilities, kit or every slot as spent, so Vanish, Action Surge, potions and late-fight slot spells are judged from whole-fight counts.

Habits put in (`H3(name)` in best.py; `H3OFF=all` or `H3OFF=name,name` turns them off; hero level 2 and up only; hero level 1 check unchanged at 1.8, 30.6783):

| Name | Hero | Recorded | Engine before | Engine after |
|---|---|---|---|---|
| bless | Pip | Bless cast 0.62 (old), 0.38 (new) a fight; 40% of round 1 turns | 0.24, 0.20 | 0.48, 0.50 |
| sereth | Sereth | never Fire Bolt in round 1 (0 of 34); Burning Hands scroll 0.32; dagger 0.26; alchemist's fire 0.20; Sleep 0.89; Fire Bolt 2.20 | scroll 0, dagger 0, fire 0, Sleep 0.55, Fire Bolt 3.03 | scroll 0.33, dagger 0.32, fire 0.23, Sleep 0.58, Fire Bolt 1.87 |
| corin | Corin | rapier 1.66 (40% of turns with a foe on him); Vicious Mockery 3.31; Faerie Fire 0.41; Dissonant Whispers 0.45; Bardic Inspiration 0.90 (mostly from round 3) | 0; 5.78; 0; 0.12; 0.20 | 0.94; 4.36; 0.18; 0.25; 0.61 |
| rally | Corin | 0.62, from round 3 | 0 | 0.46 |
| vanish | Brannoc | 0.66 a fight (39% of round 1 turns, 15% of round 2) | 1.00 | 0.47 |
| brandrink | Brannoc | potions 0.83 a fight; 9 of 12 turns at a quarter or less | 0.19 (the off-hand blow and Vanish took the bonus action) | 0.55 (new option "one blade": the main-hand blow, bonus action free) |
| branblade | Brannoc | thrown or bow 0.28; blade on 84% of turns with no foe beside him | 0.71 | 0.39 |
| disengage | Brannoc | quick disengage 0.21, round 3 on | 0 | small |
| bash | Hilda | Shield bash 0.15, rounds 1 and 2 | 0 | 0.08 |
| berry | Tamsin | goodberry 0.20 (3 of 8 turns with a friend down) | 0 (replays never gave her the flag) | 0.04 |

Still short after fitting: Corin's rapier (0.94 against 1.66: the engine's Corin has a foe beside him less often than the table's, a matter of where he stands, not of the choice), Faerie Fire, Sleep, goodberry.

Gate, moves engine, foes' luck out (N=300): before these habits 93% overall (Ridge 99, Mine 93, Valley Road 89, Pantry 86, Circus 91); after 91% (Ridge 101, Mine 87, Valley Road 89, Pantry 84, Circus 92). Sets of five or more: 79, 98, 119, 83, 87, all inside 30%. So the habits are closer to the table move by move and the lean is unchanged or a little wider (old heroes: more Bless and the scroll help them). The lean is not in which moves the heroes pick.

## The luck correction redone (2 Jan 2027, 19:40 to 20:00)

The first correction (`luck.py`) was too crude and overstated the foes' bad luck: it used the first foe's attack bonus for every foe, counted both dice of an advantage or disadvantage roll as two rolls, and left out cover, critical hits, damage dice and the heroes' own dice. It gave 544 hits for 566.7 due (96%).

Fuller ledger (`rulewalk2.py`, run over every set by `luck_full.py`): board in step with the record, each foe's own bonus, cover and height, the kept die, critical hits and damage dice; heroes' weapon and spell attack rolls with Bless.

| Side | Rolls | Due | Made | Share |
|---|---|---|---|---|
| Foes, hits by the dice | 1,020 | 457.2 | 458 | 100% |
| Foes, damage dice on hits | 446 hits | 3,042 | 3,015 | 99% |
| Foes, damage a roll, all in | 981 | 2,978 | 3,015 | 101% |
| Heroes, weapon attacks | 807 | 546.2 | 531 | 97% |
| Heroes, spell attacks | 67 | 42.6 | 48 | 113% |

By party: old heroes met foes at 95% and rolled 101% (weapons) themselves; new heroes met foes at 105% and rolled 94%. So the old party's recorded runs were lucky on both sides and the new party's unlucky on both.

What a hero miss costs (`herohit_sens.py`, eight sets, N=300): 10% fewer hero hits gives 8.8% more hit points lost.

Gate with the fuller correction (real divided by the foes' share and by 1 + 0.88 x the heroes' shortfall), habits in: all sets 96% (raw 95%); old heroes 84%, new heroes 106%; Ridge 116, Mine 83, Valley Road 93, Pantry 87, Circus 102. Sets of five or more: Mine F1 old 75, Mine F2 old 95, Ridge F1 new 139, Ridge F2 new 97, Mine F1 new 83. Ridge F1 with the new heroes is outside 30% (engine 76 hit points lost and 3.2 falls against the table's 53.5 and 0.83; its dice were average).

So: the "8% easy across the board" was mostly the crude correction. The overall lean is about 4%. What is real is a split by party (too easy for the old heroes, a little hard for the new) and the Ridge's first fight with the new heroes.
Per-set corrections rest on 9 to 137 rolls each and are noisy; trust the pooled figures. `gate_luck.py` still uses the first correction: not yet switched over.

## The Ridge's first fight with the new heroes, round by round (2 Jan 2027, 20:20 to 21:00)

The one set of five or more fights outside 30% with the fuller luck correction (139%: engine 76 hit points lost, 3.2 falls, 7.1 rounds; table 53.5, 0.83, 5.3).

Round by round (`rounds_sides.py`): the engine's foes made 27.4 attacks a fight against the table's 16.8, because the fight ran 1.8 rounds longer; a foe attack did no more than at the table (2.76 against 3.23). The heroes took the foes down more slowly: about 17.5 hit points a round against 23.

Found, in order of size:

1. **A rule the engine did not play: ranged foes step back.** lantern.md, foe natures, Marked Ranged: "With a hero beside it at the start of its turn, it first steps back out of reach (that hero gets a free swing), then shoots. If it cannot step away, it shoots at disadvantage." The engine stood still and shot at disadvantage, so the heroes never got the free swing. Recorded at this fight: 3.3 hero free swings a fight, 16.8 hit points off the hurlers (15% of all the foes have); engine 0.0. All 63 fights: 0.97 a fight and 4.5 hit points at the table, 0.29 and 1.3 in the engine (`freeswings.py`). Now in best.py (foe_turn2), from hero level 2; `NOSTEPBACK=1` for the old way. Hero level 1 keeps the old way until Joe says (`STEPBACKL1=1`), since its habits and the rating pages were fitted without it; hero level 1 check unchanged at 1.8, 30.6783. Engine after: 4.9 free swings a fight here (a little over the table's 3.3).
2. **The leader's dice, which the luck ledger cannot see.** Old Flint: 22 attacks in 11 turns, 4 hits, 31 damage; on the same boards the engine expects 6.39 a turn against his 2.82, about 6.5 hit points a fight. His two fists are recorded on one line ("two fists", d20 [7, 7]), and the ledger skips lines with several blows. So every leader with two attacks on one line is missing from the luck count.
3. **Pip's holy symbol was never passed to the replay** ("Sacred Flame plus 1 damage, range 18" is on his sheet in nearly every hero level 2 record). Now read in replay_l2.py (flag symbol; `NOSYMBOL=1`). Worth about 1.5 hit points here.
4. Faerie Fire is cast in 6 of 6 of these fights (engine habit 0.4 in a first fight); turning it on every time (`FFHABIT=1`) did not help (79.0 against 76.3), so not the cause.

This set: 76.3 -> 74.7 (symbol) -> 68.3 (step back): raw 128%, luck out 125%; rounds 5.8 against 5.3; falls 2.80 against 0.83 (still high).

Gate, all hero level 2 sets, habits and step-back in, fuller luck correction: all 94% (raw 93%); old heroes 84%, new heroes 101%; Ridge 109, Mine 82, Valley Road 91, Pantry 86, Circus 101. Sets of five or more: Mine F1 old 75, Mine F2 old 93, Ridge F1 new 125, Ridge F2 new 91, Mine F1 new 82: all inside 30%.
Still open: the old heroes read 84% (too easy); falls at this fight; the ledger's blind spot for leaders; `gate_luck.py` still on the first correction.

### Step-back at every hero level; the two parties side by side (2 Jan 2027, 20:35)

Joe: "push it backwards". The step-back rule is now on at every hero level (`NOSTEPBACK=1` for the old way). The 33 hero level 1 records are all the Dragon, which has no ranged foes: they replay exactly as before (11.9, 11.5, 14.9 hit points lost; Dragon check 1.8, 30.6783). The rating pages were sized with the earlier engine (mapsim), which this does not touch; whether mapsim steps back is not checked.

Are the new heroes weaker, or read wrong? Both parties played nine of the same fights at hero level 2. Mean hit points lost a fight: table, old 37.5, new 65.8; with luck out, old 41.3, new 59.8; moves engine, old 34.5, new 61.7. Falls: old 0.9, new 2.0. So the new party is weaker at the table (about 45% more hit points lost once luck is out), the engine agrees on the size of that gap, reads the new party about right and the old party about 16% easy.

## Every four-hero party from the six (2 Jan 2027, 20:50 to 21:10)

Joe: "run simulator with different combinations of the 6 heroes... who is under performing in different combinations". `combos.py` (one map), `combos_run.py` (all five), `combos_report.py`; results in `combos-2jan.json`. Hero level 2, the ten recorded fights (five maps, both fights) from the records' own foes, squares and boards; the four heroes fresh with the sheets and kit they carried in the records, seated front to back (Hilda, Brannoc, Pip, Corin, Tamsin, Sereth); table play with tonight's habits and the step-back rule; 150 plays a fight, 15 parties.

Mean hit points lost a fight, falls: Hilda Pip Tamsin Sereth 31.3, 0.47 (best) ... Hilda Brannoc Pip Corin 54.9, 1.44 (13th of 15) ... Brannoc Pip Corin Sereth 58.7, 2.30 (worst).

Swapping one hero for another with the other three fixed (change in hit points lost, falls): Brannoc to Tamsin or Sereth -14.8, about -0.8; Corin to Tamsin or Sereth -10.7, about -0.4; Pip to Tamsin or Sereth -9.9, about -0.3; Hilda to Tamsin or Sereth +0.4, about +0.4; Pip to Corin +0.8; Brannoc to Pip -4.9; Brannoc to Corin -4.1; Hilda to Brannoc +15.2, +1.25.
Each hero's own figures a fight: dealt, taken, falls: Tamsin 33.9, 5.4, 0.07; Sereth 29.0, 2.4, 0.08; Hilda 28.4, 18.7, 0.32; Brannoc 23.0, 22.8, 0.95; Corin 15.8, 8.5, 0.25; Pip 10.3, 7.8, 0.14.

Cautions: the engine reads the old party about 16% easy against the table, cause not found, so Tamsin and Sereth may be flattered; only two of the 15 parties have ever been played at the table, and the habits were fitted to those two; second fights start fresh here.
