# Hero level 2 in the simulator (started 1 January 2027, evening)

`LEVEL=2` (or `best.LEVEL = 2`) with `load(step=2)`. With `LEVEL=1` every number is as before (checked: 600 missions, two parties, same seeds).

## Built

| What | How |
|---|---|
| Sheets | Hit points +8 Hilda, +7 Brannoc, +7 Pip, +5 Sereth, +8 Tamsin, +6 Corin; a third level 1 slot for Pip, Sereth and Corin; Second Wind heals 1d10 plus 2 |
| Automatic gains | Action Surge; Cunning Action (quick hide, quick disengage); Channel Divinity (Divine Spark to heal or harm, Turn Undead); Archer's eye; Faerie Fire; Goodberry (flag `goodberry`: one slot before the mission, four berries) |
| Picks with an effect in a fight or between fights | Hilda: hardy cleave shieldwall battlecry hammerblow secondbreath watchful taunt thrower. Brannoc: dirtytrick vanish ambusher knifethrower slippery lucky poisoner fleet. Pip: extraslot mending shieldfaith hardy blessedstrikes freebless sanctuary fleet radiant. Sereth: extraslot empowered potent recovery burn blink hardy warding. Tamsin: hardy steadyaim pinning ambusher fleet lucky markmaster watchful. Corin: extraslot inspiring mockingwit songofrest fleet hardy lucky |
| Foes | Hero level 2 numbers from the loader (`load(step=2)`) |

Rulings followed: Hammer blow never a leader or boss; Taunt only if the foe can reach her; Poisoner stays on after a miss; Steady aim 2 more damage if she has not moved; Blink step a bonus action; knocked flat as SRD.

## Not built

Quick dash (Cunning Action). Iron grip (no foe disarms or grabs in the engine). Trap setter as a flag (lay the snare with the before-the-fight setting). Picks that only change story or skill checks (Expertise, Fast talk, Truthsense, Keen senses, Lore master, Arcane hand, Disguise artist, Scholar, Jack of all trades). Battle verse and the other entries 11 to 15 (hero level 4).

## Habits

Fitted to the 7 recorded hero level 2 fights (all on the Mole King's Mine, all Hilda, Pip, Tamsin, Sereth): no Dodge for Hilda or Pip; Pip's mace when a foe is on him and Bless in about half the fights; Tamsin marks nearly every turn; Sereth casts Sleep and Magic Missile while slots last; Action Surge on Hilda's first blow with a foe on her.

Guessed, no record behind them: Battle cry and Taunt in the first two rounds; Shield of faith in round 1; Sanctuary and Divine Spark for a friend who is down; Blink step when a foe is on Sereth; Steady aim with every bow shot; a berry at half hit points; Vanish with Brannoc's first attack, Poisoner in the climax, quick disengage at half hit points. Brannoc and Corin have never been recorded at hero level 2.

Never chosen by table play (best play may choose them): Dirty trick, Faerie Fire, Divine Spark to harm, Burning Hands.

## The first check against recorded play: it does NOT match yet

`replay_l2.py`, 7 fights, each from its recorded start:

| | Real | Engine |
|---|---|---|
| Damage taken a fight | 40.7 | 69.6 |
| Rounds | 6.3 | 8.8 |
| Falls | 0.57 | 2.9 |
| Foe attacks a fight | about 18 attack turns | 28.8 attacks |
| Foe hit rate | 27% | 37% |
| Damage a hit | 8.3 | 6.6 |
| Heroes' damage a fight | 140 | 115 |

The engine's heroes do about 40% less damage a round and its foes attack about 60% more often. No cause is proven. Next, by the routine: round 1 turn by turn, real beside engine (real round 1 damage was 0 or 3 in four of the six chamber fights; the engine's averages 14).

The recorded foes' damage dice are marked "inferred" in the records (2d6); the rating page for that rating says 1d6+2 or 2d4+1. To check.

## Also found

Rally's guard line had been lost in `best.py`: it was offered only to a hero standing on a hiding square, and to any hero. Fixed. Earlier flag results for `rally` at hero level 1 measured nothing. The hero level 1 headline numbers did not use it.

The "25 hero level 2 fights" in the records are campaign steps 2.1 to 2.6. Only step 2.1 (7 fights) is hero level 2; the other 18 are hero levels 3 and 4.

## 1 January, 22:20: one cause proven, one gap left

Round by round and hero by hero (`l2_rounds.py`; per round, damage uncapped on both sides), the engine's hand-to-hand heroes rolled far fewer attacks: Hilda 0.58 to 0.73 a round against a real 1.07 to 1.10, Brannoc 0.42 against 0.93. Turn by turn: with a foe beside her, Hilda's hammer turn made no attack 2.5 times a fight and an attack 3.2 times; Brannoc's blades 3.6 against 1.9. The table habit sent a hand-to-hand hero at the weakest foe on the whole board. With six foes round the pit he walked away from the foe beside him, took its free swing, and often could not get there.

Fix (`TARGET=reach`, the default from hero level 2; `TARGET=weakest` is the old way and stays the default at hero level 1): a foe beside him, else one he can reach this turn, else the nearest.

| 12 recorded fights | Real | Before | After |
|---|---|---|---|
| Damage taken | 58.8 | 92.3 | 74.8 |
| Rounds | 7.1 | 9.7 | 7.8 |
| Falls | 1.58 | 3.62 | 2.42 |
| New heroes (5): damage, falls, rounds | 84, 3.0, 8.2 | 116, 5.3, 9.9 | 91, 3.1, 8.2 |
| Old heroes, chamber (6): damage, falls, rounds | 43, 0.67, 6.7 | 73, 2.9, 8.5 | 65, 2.0, 7.8 |

The new heroes now match. The old heroes are still about half as hard again. What the tables show there, not yet proven as the cause: the engine's Tamsin and Sereth shoot with a foe beside them on 70% and 87% of rolls (real 47% and 20%), and in round 1 the real foes did 0 or 3 damage in four of six fights where the engine averages 14.

## 1 January, 22:30: the hero level 2 replay now matches

Two more faults found by comparing hero by hero, and the recorded party's scrolls added.

| Fault | What it did | Fix |
|---|---|---|
| A bonus action with its own target was paired with the wrong attack | Tamsin marked one foe and shot another (damage a hit 8.0 against a real 11.3); Healing Word went to the first hurt friend, not the worst off | The mark goes on the foe shot; the heal to the friend worst off. `PAIR=old` is the old way |
| The replay left out two scrolls the 29 December party carried | Sereth's Scroll of Magic Missile (used in round 1 or 2 of every fight he held it) and Scroll of Burning Hands | Both are one-use cards in the engine now (`mmscroll`, `bhscroll`) |
| Tamsin's barbed arrows were not read from the records | 1 less damage a hit | The replay reads them |

| 12 recorded hero level 2 fights | Real | At the start of the evening | Now |
|---|---|---|---|
| Damage taken | 58.8 | 92.3 | 64.2 |
| Rounds | 7.1 | 9.7 | 6.8 |
| Falls | 1.58 | 3.62 | 1.99 |
| New heroes (5): damage, falls, rounds | 84, 3.0, 8.2 | 116, 5.3, 9.9 | 85, 2.9, 7.8 |
| Old heroes, chamber (6): damage, falls, rounds | 43, 0.67, 6.7 | 73, 2.9, 8.5 | 52, 1.4, 6.3 |

The 33 hero level 1 fights with every fix on: 11.9, 11.6 and 15.0 against a real 13.8, 12.3 and 15.4 (before: 12.0, 12.1, 15.4). Still a match.

Both fixes are the default at every hero level from 22:00 (Joe's yes). The 600-mission check is now falls 1.67, hit points 30.5317 (`TARGET=weakest PAIR=old` still gives 1.7533 and 31.235).

Still open for the old heroes: the engine's falls are 1.4 against 0.67, and round 1 foe damage about 15 against a real 8.
