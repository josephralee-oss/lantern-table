# Map variables: the map maker's menu (draft, 1 January 2027)

Everything on a map, beyond which foes and how many, that changes how hard a fight is: 44 rows in five groups. The middle column lists only maps where the use is confirmed (the Dragon's own tables, or the simulator's map files); a word search of the maps proved too loose to trust, so the other rows say so and wait for a read of each map. The multiplier column is filled only where the records support one (the drift notes, DRIFT.md in the simulator folder); the rest wait for the simulator.

**Two terms come before any row here.** Hero level: a main fight needs about 1.6 times the plain monster sum at hero level 1 and about 4 times from hero level 2. Main or climax: the climax needs about half the main fight's factor.

## Before the fight

| # | Variable | Where it is known to be used | Multiplier (provisional) |
|---|---|---|---|
| 1 | First spell before initiative | Dragon (all three fights, in its tables) |  |
| 2 | First strike on a foe that cannot see it coming | Dragon (cave and vault, in its tables) | about 0.8 (records and simulator) |
| 3 | Foe asleep at the start | Dragon, Mill, Goblin, Pirates, Pantry, Mine, Library, Map Shop, Clockwork, Stargazer (the optional fight) | about 0.8 (records and simulator) |
| 4 | Trap or snare laid by the party | Dragon (cave: Possible) |  |
| 5 | Hide first | Dragon (cave and vault, in its tables) |  |
| 6 | Talk it down, or talk the climax down | Mill, Goblin, Crowfoot, Ridge (the climax) |  |
| 7 | Choose your ground | Dragon (cave) |  |
| 8 | Foes ambush the party | Dragon (the road) | 1.5 on hit points lost against a fight from talk (records) |
| 9 | More than one way in | Dragon, Mill, Goblin, Crowfoot, Ridge |  |
| 10 | The optional fight: guards a reward, or can be walked round | every map but the Siege |  |
| 11 | Lantern's blessing (temporary hit points) | not yet checked map by map |  |

## On the squares

| # | Variable | Where it is known to be used | Multiplier (provisional) |
|---|---|---|---|
| 12 | Half or three-quarters cover | not yet checked map by map |  |
| 13 | Height: Raised and Low squares | not yet checked map by map |  |
| 14 | Squares that hide | Dragon (the road and the cave, in its tables) |  |
| 15 | Difficult ground | not yet checked map by map |  |
| 16 | Walls, doors and choke points | not yet checked map by map |  |
| 17 | Blocking tokens and things to push or topple | not yet checked map by map |  |
| 18 | Water, pits and drops | not yet checked map by map |  |
| 19 | Light and dark | not yet checked map by map |  |
| 20 | Standing hazard on a square | not yet checked map by map |  |
| 21 | Things to use in the fight | not yet checked map by map |  |

## Foe traits

| # | Variable | Where it is known to be used | Multiplier (provisional) |
|---|---|---|---|
| 22 | Leader and followers | all sixteen |  |
| 23 | Pack hunter | Crowfoot, Clockwork, Stargazer, Circus |  |
| 24 | Ranged followers | Ridge |  |
| 25 | Two kinds of follower | Goblin, Cake, Pirates, Ridge, Clockwork, Stargazer, Circus |  |
| 26 | A foe that runs, or runs for help | not yet checked map by map |  |
| 27 | Special moves | not yet checked map by map |  |
| 28 | Weakness, resistance or immunity | not yet checked map by map |  |
| 29 | A boss on four squares | not yet checked map by map |  |
| 30 | Foes that heal or come back | not yet checked map by map |  |

## During the fight

| # | Variable | Where it is known to be used | Multiplier (provisional) |
|---|---|---|---|
| 31 | One challenge in the fight (reach and act, or beat a named foe in time) | Dragon, Clockwork, Stargazer, Circus (the climax) |  |
| 32 | A timer inside the fight | not yet checked map by map |  |
| 33 | Waves | Siege |  |
| 34 | Summons | not yet checked map by map |  |
| 35 | Someone to protect | Siege (townsfolk), Dragon (Pim the clerk) |  |
| 36 | Foes spread over the area | Mine (the climax) |  |
| 37 | Reinforcements if the alarm is raised | not yet checked map by map |  |
| 38 | The fight changes part way (collapse, flood, fire spreading) | not yet checked map by map |  |

## Between fights

| # | Variable | Where it is known to be used | Multiplier (provisional) |
|---|---|---|---|
| 39 | Traps on the way | all sixteen, one to four before a fight |  |
| 40 | Hazards on the way | Dragon (the vault), Ridge (four) |  |
| 41 | The clock and its deadline | all sixteen |  |
| 42 | Rest allowed or not | not yet checked map by map |  |
| 43 | Loot and kit finds on the way | not yet checked map by map |  |
| 44 | Search picks that pay off (locks, old script, beasts, climbs) | not yet checked map by map |  |

## What the records say so far

| Variable | Multiplier | From |
|---|---|---|
| Foe asleep, with the first strike it allows | About 0.8 on hit points lost | Old Slurp met asleep four times and awake twice (0.78); the simulator on a lone boss (0.8 to 0.9). An earlier 0.3 to 0.5 compared sleeping beasts with a harder monster and is withdrawn |
| First spell; first strike; snare laid; choose ground; hide first | 0.85 to 0.9; 0.7 to 0.9; 0.75 to 0.9; 0.75 to 1.0; about 1.0 | Simulator, both hero level 1 maps. Two together multiply |
| Foes ambush the party | About 1.5 on hit points lost, about 2.5 on falls, against a fight that starts from talk | 25 ambushes against 32 from talk, size taken out |
| Waves and someone to protect (the Siege) | The plain sum undersells it most of all: the smallest fights by size, the most costly | 7 fights |

Not yet in any simulator: cover, difficult ground, hiding, light. In the older engine: walls, height, blocking tokens, traps and hazards on the way, one challenge, waves, summons, the blessing.
