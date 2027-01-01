# How far the simulator's fight sizes sit from the plain monster sums (1 January 2027)

Source: `cal2.json`. For each map and hero level the sizing search (`resize.py`) found three factors: how many times the plain anchor size a fight must be for the simulator to give its target (main fight 0.5 falls, climax 1.0, the two together 1.5 at rating 1000 on Normal; the optional fight 2.5 where it guards a reward). The plain size is the foes' total hit points times their total damage a round, halved (`plainmap.py`), against an anchor for each hero (`ANCH_ALL`: 65 and 75 at hero level 1, 130 and 150, 195 and 270, 325 and 380). A factor of 1.00 means the plain sum was right. Four heroes unless said.

| Hero level | Map | Main | Climax | Optional | What the engine knows about its fights |
|---|---|---|---|---|---|
| 1 | cake | 1.66 | 1.00 | 2.31 | two follower kinds |
| 1 | crowfoot | 1.15 | 1.35 | 3.13 | pack followers; climax can be talked down |
| 1 | dragon | 1.15 | 1.17 | 3.69 | climax: reach-the-box challenge, a hazard, two ways in |
| 1 | goblin | 1.76 | 1.23 | 3.69 | two follower kinds; climax can be talked down |
| 1 | pirates | 1.77 | 1.24 | 1.63 | two follower kinds |
| 1 | thornwick | 2.15 | 1.87 | 3.69 | climax can be talked down, two ways in |
| 2 | mine | 4.88 | 1.89 | 3.75 | climax foes spread out |
| 2 | pantrymap | 3.56 | 2.29 | 3.71 | plain |
| 2 | ridge | 3.58 | 2.30 | 2.02 | ranged followers, four hazards and four traps before the main fight; climax can be talked down |
| 2 | valley | 2.94 | 1.57 | 3.46 | plain |
| 3 | library | 4.03 | 2.61 | 4.08 | four traps before the main fight |
| 3 | mapshop | 4.37 | 2.05 | 3.77 | four traps before the main fight |
| 3 | mine | 5.50 | 1.84 | 3.81 | climax foes spread out |
| 3 | pantrymap | 4.03 | 2.03 | 3.85 | plain |
| 4 | circus | 2.99 | 2.60 | 3.15 | pack followers; a challenge in the climax |
| 4 | clockwork | 3.60 | 1.75 | 3.53 | pack followers and a remote challenge in the climax |
| 4 | library | 3.45 | 2.95 | 3.53 | four traps before the main fight |
| 4 | mapshop | 4.13 | 2.62 | 3.46 | four traps before the main fight |
| 4 | mine | 5.46 | 2.60 | 3.29 | climax foes spread out |
| 4 | pantrymap | 4.16 | 2.96 | 3.45 | plain |
| 4 | stargazer | 4.14 | 1.81 | 3.14 | pack followers and a remote challenge in the climax |

| Hero level | Maps | Main: mean (range) | Climax: mean (range) |
|---|---|---|---|
| 1 | 6 | 1.61 (1.15 to 2.15) | 1.31 (1.00 to 1.87) |
| 2 | 4 | 3.74 (2.94 to 4.88) | 2.01 (1.57 to 2.30) |
| 3 | 4 | 4.48 (4.03 to 5.50) | 2.13 (1.84 to 2.61) |
| 4 | 7 | 3.99 (2.99 to 5.46) | 2.47 (1.75 to 2.96) |

## Reading it

- **The hero level moves the factor far more than any map does.** Main fights need about 1.6 times the plain sum at hero level 1 and about 4 times from hero level 2. The plain anchors undersell heroes once they have level-up picks, upgrades and more slots. Any chart of multipliers needs a hero level term first.
- **Within one hero level the map moves it by up to about two times.** Hero level 1 main fights run 1.15 to 2.15; climaxes 1.00 to 1.87. That spread is the map's shape and extras: what the chart of variables has to explain.
- **Main fights drift more than climaxes** at every hero level from 2. The party is fresh for the main fight and spent for the climax; the plain sum knows neither.
- **Too few maps to price one variable.** Six at hero level 1, four at 2, three at 3, seven at 4, and a map with one extra usually has two. Hints only: the Dragon (challenge and hazard in the climax) has the lowest hero level 1 factors, so those extras make its foes count for more; Thornwick (talk the climax down, two ways in) the highest.
- **What this cannot show:** cover, difficult ground and hiding are not in this engine, so they are inside the factor only as far as the board's walls and heights carry them.

Next: tag the 52 played fights (26 `mirror_*.json` files: real falls beside the engine's) with their map variables, for the gap this table cannot see.

## The played games: how a fight started against how it went (1 January 2027, 12:50)

Joe's PC holds 76 game records (`test-results/*/chain-*-data.jsonl`) with 275 fights, 259 of them with a full ending. Each records how the fight started and who struck first. Raw averages, NOT corrected for the fight's size, hero level or rating, so treat only the large gaps as real.

| Fight | How it started | Fights | Falls | Rounds | Hit points lost |
|---|---|---|---|---|---|
| Main or climax | Ambush by foes | 54 | 1.02 | 5.4 | 26% |
| Main or climax | Talk broke down | 57 | 0.72 | 5.4 | 22% |
| Main or climax | Party chose its ground | 23 | 1.04 | 7.8 | 30% |
| Main or climax | Other or story | 54 | 0.83 | 5.9 | 24% |
| Optional | Foe asleep | 14 | 0.50 | 3.3 | 12% |
| Optional | Party chose its ground, foe awake | 8 | 1.75 | 4.9 | 24% |

| Optional fight | Fights | Falls | Hit points lost |
|---|---|---|---|
| A hero struck first | 19 | 0.53 | 12% |
| Nobody recorded as striking first | 7 | 2.14 | 29% |

- **A sleeping foe, or a hero's first strike, is the one before-the-fight variable the records price clearly:** the same kind of optional fight costs about a third of the falls and half the hit points. A first multiplier of roughly 0.3 to 0.5 on the fight's cost, to be checked in the simulator.
- **An ambush against a fight that starts from talk: 1.02 against 0.72 falls.** A hint of about 1.4, inside what fight size could explain.
- **Choosing ground does not show as a help** in the main fights (longer fights, no fewer falls): these are mostly the big set-piece fights, so size hides it.
- Not yet done: the same cut by map, with each fight's size taken out. The records have every foe's numbers, so the plain sum can be worked out for each of the 259.

## The played fights with size taken out (1 January 2027, 13:15)

Each fight's plain size worked out from the foes the recorder listed (total hit points times total damage a round, halved, for each hero, against the hero level's anchor). Of 223 fights with a counted ending, **106 could be used**: 110 had a foe with no hit points or damage recorded, 7 had no hero numbers. The recorder's foe numbers are mostly inferred from play, the hero level is read from the heroes' hit points, and Easy, Normal and Hard tables are mixed. Small groups: gaps under about one and a half times are noise.

Check on the method: the median size of a played main or climax fight was 1.55 times the anchor at hero level 1, 2.99 at 2, 3.56 at 3, 2.19 at 4. The sizing factors in the first table say 1.3 to 1.6, 2.0 to 3.7, 2.1 to 4.5, 2.5 to 4.0. Two separate routes, the same picture.

| How it started (main and climax) | Fights | Size, times the anchor | Falls | Falls for each 1.0 of size | Hit points lost for each 1.0 of size |
|---|---|---|---|---|---|
| Talk broke down | 32 | 2.42 | 0.59 | 0.22 | 9% |
| Other or not recorded | 20 | 2.18 | 0.65 | 0.21 | 9% |
| Ambush by foes | 25 | 2.62 | 1.48 | 0.55 | 13% |
| Party chose its ground | 10 | 1.57 | 1.40 | 0.65 | 15% |

| Optional fights | Fights | Size | Falls | Falls for each 1.0 of size |
|---|---|---|---|---|
| Foe asleep | 12 | 1.11 | 0.75 | 0.45 |
| Foe awake, party chose its ground | 3 | 1.21 | 3.00 | 1.64 |

| Map (main and climax, all hero levels) | Fights | Size | Falls for each 1.0 of size | Hit points lost for each 1.0 of size |
|---|---|---|---|---|
| Clockwork | 6 | 3.11 | 0.06 | 6% |
| Goblin Market | 5 | 2.02 | 0.10 | 8% |
| Pantry | 15 | 2.47 | 0.14 | 10% |
| Mine | 11 | 4.23 | 0.35 | 9% |
| Dragon | 6 | 1.31 | 0.37 | 13% |
| Map Shop | 12 | 2.29 | 0.44 | 11% |
| Ridge | 4 | 3.60 | 0.46 | 8% |
| Valley Road | 14 | 2.99 | 0.55 | 13% |
| Library | 5 | 2.11 | 0.76 | 14% |
| Siege | 7 | 0.77 | 0.78 | 20% |

- **An ambush costs about two and a half times the falls of a fight that starts from talk, size for size** (0.55 against 0.22), and about one and a half times the hit points. With size out, the earlier hint became the clearest main-fight result. A provisional multiplier of 1.5 on hit points, more on falls.
- **A sleeping foe: about a quarter to a third of the falls** of the same fight awake (0.45 against 1.64, three fights on the awake side). Keeps the earlier 0.3 to 0.5.
- **"Party chose its ground" still reads as harder, not easier** (0.65), on ten fights, most of them the Siege's set pieces. Not to be trusted as a multiplier.
- **Maps differ by up to ten times in falls for the same size, but only about three times in hit points lost** (6% to 20%). Falls are lumpy; hit points lost is the steadier yardstick for pricing a variable.
- **The Siege is the outlier:** the smallest fights by plain size and the most costly. Waves and townsfolk are not in a plain sum.

## The sleeping foe, settled (14:19, 1 January 2027): the comparison was wrong, not the engine

Joe asked for this to be settled before anything else. Every lone-foe fight in the records with a full ending: 31 (18 began with the foe asleep, 13 awake).

| | Fights | Hit points lost (share of the party's) | Falls | Rounds | Hero turns before the foe first acted |
|---|---|---|---|---|---|
| Foe asleep | 18 | 13% | 0.61 | 3.4 | 3.2 |
| Foe awake | 13 | 21% | 1.46 | 4.6 | 2.2 |

That reads as 0.6, and on falls 0.4: the figure quoted earlier. But **7 of the 13 awake fights are one monster, Mossback the troll**, who is never asleep, hits for d6+7 twice, and includes the one total knock-out (84%, 8 falls). The sleeping foes are other monsters. Like for like:

| Foe | Asleep | Awake |
|---|---|---|
| Old Slurp | 13%, 23%, 16%, 10% (mean 15.5%) | 22%, 18% (mean 20%) |
| Marmalade the cat | 0%, 0%, 23%, 13% (mean 9%) | 4% |
| Awake fights without Mossback (6) | | mean 11% |
| All asleep fights (18) | mean 13% | |

- **The one foe met both ways often enough, Old Slurp, gives 0.78.** The engine gives 0.8 to 0.9 on a lone boss. They agree.
- **What sleep buys in the records is one extra hero turn before the foe acts** (3.2 against 2.2), taken with advantage: the opening arrow. That is what the engine's first strike does.
- So the "0.3 to 0.5" and "a third of the falls" lines above are **withdrawn**: they compared sleeping beasts with a harder monster. Multiplier for a sleeping foe with its first strike: **about 0.8** on hit points lost, from both the records (thin: four fights against two) and the engine. Nothing in the engine was changed.
- The same caution applies to the ambush figure (1.5): it is size-corrected and the engine agrees, but it too is an average across different monsters.
