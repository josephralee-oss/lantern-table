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
