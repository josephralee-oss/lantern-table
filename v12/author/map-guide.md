# What a good map is

For anyone writing a map file. This page gives the rules a map must keep: its size, opponents, traps, fights, clock and loot. The steps for making one, with every command, are in `make-a-map.md`. The model to copy is `maps/stargazers-tower.md`.

Lantern never reads this page. A mission with no map file is built from `stage-build.md`, which keeps the same rules in short.

Words: **campaign step** (1.1 to 3.3) or **hero level** (1 to 6), never a bare "level". **Setting** for Easy, Normal and Hard. "Hand to hand", never "melee". No em dashes.

## 1. Writing rules

| Rule | Detail |
|---|---|
| Four parts, one layout | Part 1 before play, Part 2 in play, Part 3 the ending, Part 4 author notes. Same headings, same order, same table shapes as the model. The checker (`make-a-map.md`, The checker) holds every map to it |
| Part 2 is carried on every reply | Put nothing in it that Lantern does not act on. History, reasons and the loot table go in Part 4 |
| Say each thing once | A rule in `lantern.md` is never repeated in a map, not even as a reminder. A map gives only what is special here: a number, a square, a script, a change to a rule |
| Point by name | "`lantern.md`, Going down", never a section number |
| A table for anything Lantern looks up | Label rows by what they are and when they apply |
| Every number a player could question is written down | Save difficulties, hazard damage, what an ability does |
| A departure is recorded | If a map breaks a rule here on purpose, say so in Part 4 under "Kept as it is", with the reason. The checker then passes it |

## 2. Size and shape

| What | Rule |
|---|---|
| Areas | 4 to 6 |
| Faces in an area | Normally two. One or three where the story needs it |
| Faces in a map | Each face once. Never both faces of one tile |
| Links | The areas link in more than one way, so the party has a choice of route |
| Levels | At least one change of level (stairs, a ladder, a trapdoor, a shaft) |
| Finds | Two or three things to find in each area, and one or two places with nothing |
| Ways on | Every way out of an area is written. Two where the story allows |

The ready maps made before 30 December 2026 keep the tiles they have. Their fights were sized on them.

## 3. Opponents

**The plain base.** Every foe starts from it, and the simulator then sizes each fight. Write the base in Opponent numbers; in play the rating rows replace it.

| Hero level | Armour class | Hit points (follower) | To hit | Damage |
|---|---|---|---|---|
| 1 | 12 | 8 | +4 | 1d6+1 |
| 2 | 13 | 13 | +4 | 1d6+2 |
| 3 | 14 | 18 | +5 | 1d6+3 |
| 4 | 14 | 22 | +5 | 1d6+4 |

Hero levels 5 and 6 have no base yet. Saves: followers +0 or +1, leaders +1 or +2.

| Size | Hit points | Attacks a turn | Token |
|---|---|---|---|
| Follower | The base | One | One each |
| Leader | Twice a follower's | Two | One |
| Beast (a lone optional foe) | Three times a follower's | Two | A boss token on four squares |

| Type | Mark it | For the author |
|---|---|---|
| Ranged | "**Ranged**", with its range | Start it behind the hand to hand foes, on a Raised square where the area has one |
| Pack hunter | "**Pack hunter**" | Animals and swarms, in groups of three or more |

- Nothing else changes a foe's numbers. Never invent an ability: the simulator cannot play it, so the fight cannot be sized.
- The rule for each type is in `lantern.md`, A foe's turn. A map marks the foe and stops there.
- Give each foe an attack (hand to hand, or its range), a Move, and whether it flies, swims or burrows.

**Nature lines.** One line for each opponent on how it behaves when a fight turns: fights on, falters, flees or surrenders (`lantern.md`, Morale).

| Do | Never |
|---|---|
| Write only what differs from the rule: "In round 1 he stays under the hedge" | Say a foe attacks the nearest hero. Every foe does |
| Let a foe leave only when it is itself badly hurt, inside the limits in `lantern.md`, Morale | Make a foe leave or give up because of how its side is doing ("gives up when the leader falls") |
| Say a lone beast fights until it is beaten once the fight has begun | Let a beast flee |

## 4. Traps

| What | Rule |
|---|---|
| How many | At least one in each area, and never more than the hero level |
| Where | On a feature (a chest, a lever, a door) or a way the heroes must pass (a doorway, a stair, a bridge). Never on open ground, and never on a square where a hero starts the mission or a fight |
| How it is written | A `Trap (n)` row for each, with one line on what it is and its square |
| Numbers | None. `lantern.md`, Traps, sets them by hero level |
| Tone | Young family maps get funny traps: a flour bomb, a bucket of custard |
| Order of work | Write the traps before the fights are sized: the simulator takes their expected damage off the heroes before the next fight |

A hazard that is not a trap (a fall, freezing water, smoke) is written the same way, with its save and damage, and is counted the same way.

## 5. Fights

| Role | Where | What it is |
|---|---|---|
| Main (F1) | On every route, before the climax | It should matter but not decide the mission |
| Climax (F2) | On every route, last | The hardest fight, with the opponent from the story |
| Optional (F3), one at most | Off the route, clearly avoidable | One lone beast. It always guards something worth having, and it may have a peaceful way past |

Every ready map is also a template for missions built on the spot (`stage-build.md`), so keep F1 the main fight and F2 the climax.

| What | Rule |
|---|---|
| Most foes on the board | 6 for 4 heroes, 5 for 3 |
| Token table | In placing order, nearest the heroes first, heroes last. List more squares than the largest row needs. The first three or four must make a sensible fight on their own |
| Starting distance | 2 to 3 squares between the sides. Nobody starts next to a hero, except in an optional fight the party chose |
| Every way in | Write a start for each way into the fight's area, and say which is the main one |
| A second place | A fight that can happen in two places has both layouts in full |
| Weak foes at hero levels 1 and 2 | At least one foe in each must-do fight can take two hits (the leader, or a beast) |

**What keeps a fight as hard as its rating.** The simulator assumes every foe is on the board from the start and attacks on each of its turns until it is beaten. Each rule below comes from a play test where a map broke that.

| Rule | Detail |
|---|---|
| No hiding or waiting | Cover for a leader holds for round 1 at most. From round 2 he comes out, and he does not go back |
| The fight ends when no foe is left | Never when the leader falls. Followers fight on |
| The story removes one plain foe at most | Proof, talk or a trick may take one plain foe off the board, once. Never the leader. It never makes foes hang back, lose a turn or change sides |
| Abilities are used | If a foe's special attack is counted, say when it uses it |
| Hazards say exactly what they do | The squares, the damage, when it is taken, whether it can be crossed, whether it blocks sight. A hazard never walls a foe off from the heroes |
| Cover says who can target whom | Name the squares a hero must stand on to attack the foe behind it |
| A room is never cut in two | A pit, a chasm or a wall across a room says in plain words how to get round it, naming the open squares |
| One table for the special rules | Read each row and ask: does it take a foe's turn, take a foe off the board, or end the fight early? If yes, cut it back or size the fight with it |
| Story items | For anything the party must bring away, say where it is, who holds it, where it goes at the end and what the save records |

These limits are for the map file. In Adventure mode Lantern may still let a clever idea end a fight at the table (the Adventure play page). Never write that into a map.

**One challenge inside a fight, at most.** The simulator plays it, so the fight is sized with it.

| Kind | Example | Write |
|---|---|---|
| Reach and act | A hero must stand on given squares and spend an action by the end of a round | The squares, the action, the round, and what failing does to the exits |
| Beat a named foe in time | A named foe must be beaten by the end of a round | The foe, the round, and what failing does |

The round is the dial, never the foes. Aim for it failing about 1 game in 20 on Easy, 1 in 6 on Normal and 1 in 3 on Hard.

**Waves and summons** change how a fight plays, so the simulator must know them before the fight is sized.

| What | Rule |
|---|---|
| Only from a rating of 1400 | A row rated below 1400 has every foe on the board at the start |
| A wave | Comes on a timetable of rounds: warned at the end of round N minus 2, arrives at the end of round N minus 1, acts from round N. At least two rounds apart. At hero levels 1 and 2 the first acts from round 3 |
| A cleared board | The next wave arrives at once and acts from the next round. No wave is ever missed |
| A way to stop them | Good to have: topple the shelves, bar the door. A wave already warned still comes |
| A summons | The leader's bonus action on fixed rounds (2, 4, 6). The new foe appears next to the leader and acts from the next round. It stops when the leader falls |
| The Lantern's blessing | The leader gains 20 to 40 temporary hit points that never heal back |

## 6. How hard

A fight is sized by the simulator, never by hand (`make-a-map.md`, Step 5). The target is **heroes down over the main fight and the climax together**, for 4 heroes, counting each hero's first two drops only.

| Setting | Party rating | Heroes down, 4 heroes | With 3 heroes | Feels like |
|---|---|---|---|---|
| Easy | 600 | 0.5 | Three quarters of that | A story with some scrapes. The party almost never loses |
| Normal | 1000 | 1.5 | Three quarters of that | Real danger, but the party wins: it loses under 1 game in 20 |
| Hard | 1450 | 3.0 | Three quarters of that | Heroes drop often. The party loses about 1 game in 3 |

| Rank | Name | Party rating |
|---|---|---|
| 1 | Gentle | Up to 650 |
| 2 | Light | 650 to 850 |
| 3 | Steady | 850 to 1150 |
| 4 | Tough | 1150 to 1350 |
| 5 | Hard | 1350 to 1700 |
| 6 | Brutal | More than 1700 |

| What | Rule |
|---|---|
| A map is ready when | Normal checks within 0.2 of 1.5. Easy and Hard use the Normal raise today: within 0.5 is accepted, and the real figures are always written on the page |
| An optional fight | Sized on its own, on top of the mission: about two and a half heroes down at rating 1000 |
| Parties | 3 or 4 heroes. Write nothing for 1 or 2 |
| Sized for the expected party | Each rating page is sized for the party expected at its campaign step, with that map's own raise built in. Lantern reads the row at the party rating and adds nothing |
| Re-size | Whenever a fight's foes, types, squares, board or traps change, or a rule in `lantern.md` changes how fights play. Never change a foe's numbers by hand afterwards |

**What the simulator needs from the map:** each fight's faces, every foe's square in order, the heroes' squares, the leader's name, the followers' kind and type, and the traps the party passes on the way in. How it plays is in `dev/GUIDE.md`.

The numbers are a guide, not a promise: the same fight has cost a party a tenth of its hit points one day and nearly everything the next.

## 7. The clock

The deadline is worked out from the time the map needs. It is the same rule Lantern uses for a mission built on the spot.

| Step | Rule |
|---|---|
| 1. Count the must-do time | The shortest route that wins: its travel, both must-do fights, and only the searches and talks the win needs. A new area ten minutes, a fight ten, a search ten, a proper conversation fifteen (`lantern.md`, Time), plus the map's own times: a walk, a climb, a bargain |
| 2. Count the time to do everything | Every area, search, talk and fight, the optional fight too, by the longest sensible route |
| 3. Normal and Hard | The must-do time plus half of the rest, from the opening to the deadline. Hard has no shorter clock of its own for now |
| 4. Easy | No time limit. Give it a story reason |
| 5. Say it in story terms | "The cock crows at ten to five: three hours and fifty minutes" |

| The Clock section holds | Rule |
|---|---|
| A Setting and Deadline table | Easy, Normal, Hard |
| **The goal is met** | Exactly when option A becomes "finish the adventure" |
| If the clock runs out | What happens, as a loss or as a worse start to the climax |
| Takes time on this map | Only what is unusual. Never a time for an empty search |

The ready maps keep the deadlines they have, Hard ones included. This rule is Joe's starting point of 30 December 2026: check it against the clock figures in each play test's records.

## 8. Loot

Loot changes how hard the next mission is, so every map of a hero level gives about the same.

| What | Hero level 1 budget |
|---|---|
| Win reward | 20 gold each. Partial 10 each. Lose nothing |
| Coins placed | 10 gold for each hero, in three or four places. A purse on a beaten foe counts |
| One-use cards placed | 4 or 5 printed cards, about 90 in shop price together, none over 30 |
| A map's own kit find | Shop price 60 to 80, with no lasting bonus to armour class, to hit, damage or saves |

Hero levels 2 to 4 have no budget yet: match a ready map of the same hero level, with a win reward of 25 gold each and 12 for a partial.

| What | Rule |
|---|---|
| Expected loot | The win reward for the whole party, plus two thirds of the coins placed, plus one third of the shop price of the one-use cards placed. Kit finds are not counted. Give it for 4 heroes and for 3, in Party rating and in Part 3, the same figures in both |
| Where loot comes from | Only the To find rows. Spread it so a party that skips one area still finds most of it |
| Values | On the kit page. The full loot table, with values, goes in Part 4 |
| Kit finds | Lantern picks and places them (`campaign.md`, Kit finds). Most maps say nothing about them |
| A named spot | "A fine kit find in the chest behind the leader". It uses up one of the mission's finds |
| A find of the map's own | A named item, in its own section, with its value. It uses up one too |
| Limits | Never name more finds than the mission has, or a tier the hero level does not have (`campaign.md`, Kit finds) |
| Behind the optional fight | Good. A party that skips it goes without |
| Picks that pay off later | Give each map a moment or two for them: an old script, a climb or a swim, a locked door, a beast, a potion of unknown use |

## 9. Checking a map

| Check | Where |
|---|---|
| The checker passes with no ERROR | `make-a-map.md`, The checker |
| The simulator's three figures are on the rating page | `make-a-map.md`, Step 5 |
| A route exists from every foe's start to every hero's start | Walk each one on the printed tile |
| Every route reaches F1 and F2, and F3 is clearly optional | Read the Way on rows |
| Part 2 has nothing Lantern does not act on | Read it once as Lantern |
| A play test, mirrored | `run-a-test.md`. Compare the hit points lost in each fight with the simulator's figure: it is steadier than counting heroes down |

| Reading a play test | Rule |
|---|---|
| Too easy, whatever the sums say | A must-do fight over in 2 rounds, or costing less than about a tenth of the party's hit points |
| Look first for | The rule that took turns away: a leader who hid, foes who fled or stood aside |
| One change at a time | Between two tests of a map, change the rating or the design, never both |
| Several tests lean the same way | The simulator is playing the heroes differently from real players. Fix how it plays and re-size every map, never just one |
