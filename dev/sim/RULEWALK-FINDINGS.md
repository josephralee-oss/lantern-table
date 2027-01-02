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
