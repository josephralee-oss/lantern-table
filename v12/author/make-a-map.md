# How to make a new map

For whoever builds a map: a person or an AI. This page is the whole job, in order, from the brief to a map a table can play. Follow it step by step and do not skip the checks. It was written while building The Stargazer's Tower (29 December 2026), which is the worked example throughout.

Words: a **campaign step** is a mission's place in the campaign (1.1 to 3.3). A **hero level** is the heroes' level (1 to 6). Never write a bare "level". No em dashes. British English. Short sentences, and tables wherever a reader would otherwise have to hunt.

## What you make

A playable map is five things. A map file on its own is not a map.

| # | Thing | Where | Made in step |
|---|---|---|---|
| 1 | The map file | `v12/maps/<slug>.md` | 2 |
| 2 | The simulator file, with the same squares as the map file | `dev/sim/<name>.py` | 4 |
| 3 | The rating page, written by the simulator | `v12/maps/<slug>-rating-<hero level>-<heroes>.md` | 5 |
| 4 | The mission's line in the campaign page's Mission pool | `v12/campaign.md` | 6 |
| 5 | A clean run of the checker | `v12/build/maplint.py` | 3 and 7 |

`<slug>` is the title in small letters with hyphens, without "the" (`stargazers-tower`). `<name>` is one short word (`stargazer`).

## What you read first

| Read | For |
|---|---|
| `v12/maps/stargazers-tower.md` | The model. Copy its layout exactly: same parts, same headings in the same order, same table shapes |
| `v12/author/map-guide.md` | What makes a good map: opponents, fights, traps, clocks, loot |
| `v12/kit-10.md`, sections 1 to 3 and 5 | The 24 tile faces as printed, what each square does, and how many of each token the kit has |
| `v12/campaign.md`, Mission pool and Kit finds | The mission's one-line idea, and what loot a mission at this step may hold |
| `v12/campaign-easy.md`, `campaign-normal.md`, `campaign-hard.md` | Which hero level a campaign step is played at, and what win, partial and lose give there. The three settings differ (at step 2.6 a Normal partial still brings the shard home, and a Hard partial does not), so Part 3 must cover all three |
| `v12/maps/giants-pantry.md`, section "The shard" | Only for a Get mission: see "A Get mission" below |
| `dev/sim/stargazer.py` | The model simulator file |

Never copy a story, a foe or a set piece from another map. Copy only the layout.

## Step 1. The brief

Write these down before anything else. If a person asked for the map, agree them with that person.

| Item | The Stargazer's Tower |
|---|---|
| Mission, from the Mission pool | The Stargazer's Tower: "Find the star that dimmed when the shard fell beneath it" |
| Type and campaign step | Locate, step 2.5 |
| Hero level and party size | Hero level 4, 4 heroes |
| Audience | All ages |
| Length and size | About 90 minutes: 5 areas (4 to 6, each normally two faces, linked in more than one way, with a change of level: `map-guide.md`, Size and shape) |
| The goal, and what makes it half done | Look through the telescope and find the star. Half if the lens cracks or the eyepiece is never found |
| The opponent, and why they are in the way | Brother Snuff, an acolyte, cracking the lens with a black candle |
| Fight shape | A main fight, a climax, one optional beast that is asleep |
| What the fights are, matching the story | Gargoyles (hand to hand, with two Ranged ones), smudges (Pack hunters) with their leader, a bear |
| The timed event in the climax, if any | The candle cracks the lens at the end of round 2 unless a hero reaches the dais |
| The clock, worked out from the time the map needs (`map-guide.md`, The clock) | Opens at one in the morning. Normal: 3 hours 50 minutes. Hard: 3 hours. Easy: none |

Rules for the brief:

- One **main** fight, one **climax**, and at most one **optional** fight. The optional fight is never needed to win and always guards something.
- Every foe is a plain foe: a follower, a leader (twice a follower's hit points, two attacks) or a beast (three times, two attacks). Followers may be marked **Ranged** or **Pack hunter**. Never invent a new ability for a foe: the simulator cannot play it, so the fight cannot be sized.
- The tone and the "nobody dies" line follow the audience.

## Step 2. Write the map file

Copy `stargazers-tower.md` and replace every word of story. Keep every heading and table shape. The four parts:

| Part | Holds | Lantern needs it |
|---|---|---|
| Part 1: Before play | Synopsis, Hook, Start, Mission information, App | Until the opening has been told |
| Part 2: In play | Opponent, Opponent numbers, Fights, Party rating, Clock, Areas, then Links between levels and the map's own puzzle sections | On every reply |
| Part 3: The ending | Exits and rewards | At the ending |
| Part 4: Author notes | Everything only an author needs | Never |

Part 2 is carried on every reply of the mission, so every sentence in it costs money about 130 times a game. Put nothing in Part 2 that Lantern does not act on. Notes on how the map was built, why a number is what it is, and the loot table all go in Part 4.

**Tiles.** Choose the faces from the kit page's printed grids.

- A map has 4 to 6 areas. Each is normally two faces; one or three where the story needs it. A whole map uses each face once.
- The areas link in more than one way, and the map has at least one change of level.
- Never use both faces of one tile: check the tile numbers (Swan and Badger are both tile 4).
- Join faces edge to edge so that a doorway or an open edge really connects them. A doorway is only ever the middle square of an edge (C1 north, E3 east, C5 south, A3 west).
- Describe each face as what it is in the story, and use its printed features: a hearth is a fire, a counter is a sideboard, a pillar is a post. Never describe a feature the tile does not print unless a token goes down for it.

**Squares.** Every token, hero, trap and find that has a place gets a square, written as the face and the square: `Hawk C4`. Check each one on the printed grid as you write it:

- A token or a hero never goes on a Blocked square (wall, pillar, shelves, hearth, statue, hedge, well).
- A trap is never on a square a hero starts a fight or the mission on.
- At the start of a fight nobody stands next to a hero, except in an optional fight the party chose to start.
- In a fight, list followers in the order they are placed, nearest to the heroes first. With fewer foes, only the first ones listed are placed, so the first three or four must make a sensible fight on their own.

**Each area** has, in this order: the heading `### A1. Name (Face, Face; Ground)`, a `**Lay:**` line saying where each face goes, one short paragraph to read out, then one table with these row labels and no others:

| Row | Rule |
|---|---|
| People | Who is here, with a token and a square. Leave this row out of the starting area: its people are in Start |
| Furnishings | Tokens to lay, within the kit's counts. Leave this row out of the starting area: its furnishings are in Start, and naming them twice counts them twice |
| Trap (n) | At least one an area, at most the hero level. The first row gives the count. Each trap is on a feature or a way the heroes must pass, with its square |
| Way on | Every way out, with the link token and square if it changes level. Two where the story allows |
| To find | What a search turns up, or what a person tells. Gold and cards come only from these rows |
| Nothing | One or two places that look worth a search and are not |

**After the areas.** A `## Links between levels` table, only if the map has more than one level. Then the map's own puzzle section (the model's is "Finding the star"), then what the party brings home, then Twist and The longer nights.

**A Get mission** brings home a shard, not a clue. In place of the model's "The location" section write a "The shard" section in the shape of `giants-pantry.md`'s: where the shard is, what picking it up does (the scripts are on the campaign page: The first shard, The later shards), and what the save records. Take the exits from the campaign tables for the step, for all three settings.

**The clock.** Work the deadlines out from the time the map needs: the must-do time plus half of the rest on Normal and Hard, no limit on Easy (`map-guide.md`, The clock). Then write a `| Setting | Deadline |` table with Easy, Normal and Hard rows, a `**The goal is met**` line saying exactly when option A becomes "finish the adventure", a line for what happens if the clock runs out, and a table of anything that takes an unusual time. Never give a time for an empty search: every search is ten minutes.

**Loot.** Follow `map-guide.md`, Loot, and the campaign page's Kit finds for the step. There is no loot budget for hero level 4 yet: match the model's totals (about 24 gold placed and about 120 gold of one-use cards at shop price, plus one fine and one rare kit find). Then work out the expected loot and write it in the Party rating section and in Part 3, the same numbers in both: 25 gold for each hero (the win reward), plus two thirds of the gold placed, plus a third of the shop price of the one-use cards placed (prices are on the kit page). Kit finds are not counted.

**The Party rating section** names the rating page even though it does not exist yet.

## Step 3. Run the checker

```
python3 -I v12/build/maplint.py v12/maps/<slug>.md
```

It will say the rating page does not exist. Every other ERROR must be fixed now, and every warning read. See "The checker" below for what it tests. It cannot tell whether the story is any good or whether a square makes sense in the story: read the map through once against the printed grids yourself.

## Step 4. Write the simulator file

The simulator plays each fight thousands of times on the map's own squares. Copy `dev/sim/stargazer.py` to `dev/sim/<name>.py` and change:

| In the file | Set it to |
|---|---|
| Each board | The fight's faces, with the right-hand face at `(6, 1)` or the lower face at `(1, 6)`. If they meet at a doorway, give it as `doors=[((5, 3), (6, 3))]`: the two squares either side of the join, counted from the top left of the whole board. If they meet along two open edges, give `open_joins=True` and no doors |
| `role` | `main`, `climax` or `optional` |
| `leader`, `minion` | The names exactly as in the map's rating rows: the leader, and the follower's name in the singular and the plural |
| `minion_kind` | `dict(pack=True)` for Pack hunters. `[None, dict(range=12)]` makes every second follower Ranged: the second, fourth and sixth placed, so the map's token table must name all three. Leave it out for plain followers |
| `min_followers` | `3` for Pack hunters, always: a pack of one or two is no pack. Otherwise only if the leader must never have fewer than this many |
| `foes` | The leader's square first, then the followers' squares in the map's order |
| `heroes` | Player 1 to 4's squares in the map's order |
| `challenge` | Only for a timed event a hero ends by reaching a square: the squares, the round whose end is the deadline, and `remote` if it can be done from that many squares away |
| `traps` | For each fight, the number of traps in the areas the party passes through before it and after the fight before |
| `asleep` | `True` for an optional foe that starts asleep (the party gets a free first strike). Leave it out for one that is awake |

Then add the map to `TITLE` in `dev/sim/pages2.py`: `'<name>': ("The Title", '<slug>')`.

Check it loads and that no token is on a Blocked square:

```
cd dev/sim
python3 -c "
import <name> as S
for k, v in S.MAP.items():
    b = v['board']
    print(k, [b.sq[q] for q in v['foes']], [b.sq[q] for q in v['heroes']])"
```

Every character printed must be `.` or another square a creature can stand on. A `KeyError` means a square is off the board.

**The squares in this file and in the map file must be the same, square for square.** Write them into the map file's Part 4 under "Simulator file", as the model does, so the next person can compare them.

## Step 5. Size the fights and write the rating page

Foe numbers only ever come from the simulator. Never choose, round or nudge one by hand.

Foes pass through each other's squares, as heroes pass through friends. That is the simulator's default: `OPT = {}` near the top of `dev/sim/mapsim.py`. Check nothing has set `foeblock` before sizing.

1. **Give the search somewhere to start.** In `dev/sim/cal2.json`, copy the entry of any map at the same hero level to a new key `<name>@<hero level>` (The Stargazer's Tower started from `clockwork@4`). It is only a starting point for the search: the choice does not change the answer.
2. **Find the sizing factors and the curve** (about 10 to 20 minutes on two cores; run it in the background and wait for `DONE` in the log; `stepcurve.py` in the next step prints `done` when it finishes):
   ```
   cd dev/sim
   NOWARM3=1 F3X=5 H=4 python3 fastsize.py <name>:<hero level> > /tmp/size.log 2>&1 &
   ```
   `F3X=5` sizes an optional fight to cost about two and a half heroes at rating 1000: it always guards a reward (`map-guide.md`, Fights). Leave both `NOWARM3` and `F3X` out if the map has no optional fight.
3. **Measure the map's own raise for its campaign step.** A party at step 2.5 carries more kit than the simulator's plain party, so the page is shifted by the amount that brings the expected party back to the target:
   ```
   CN=1000 CS=50 python3 stepcurve.py <name> <step>
   python3 stepraise.py <name> <step>
   ```
   Start with the number printed for `Normal 1000`, rounded to 5. The numbers jump about from one rating to the next (The Stargazer's Tower printed 294 at 1000 and 400 at 1050), so the check in the next step decides: if the middle number is off, try the average of the Normal rows from 900 to 1100 and keep whichever checks closer to 1.5.
4. **Write the page and check it:**
   ```
   python3 kitpages.py <name> <hero level> 0 off=<raise>
   python3 -c "
   import stepcheck as SC
   print([round(SC.drops('<name>', '<step>', r, <raise>, n=3000), 2) for r in (600, 1000, 1450)])"
   ```
   The page is written to `/tmp/newpages/`. The three numbers are the heroes down in a mission at ratings 600, 1000 and 1450, for the party expected at the step. **The target is 0.5, 1.5 and 3.0.** The middle number must be within 0.2 of 1.5. The outer two are usually a little high and low, because Easy and Hard use the Normal raise: within 0.5 is acceptable today. Record all three on the page whatever they are: do not hide a high Easy number.
   To check the plain page with no raise, run `python3 kitpages.py <name> <hero level> 0 check`. Record those three numbers in the map's Part 4 too.
5. **If the check fails,** the cause is almost never the numbers. Look for a doorway that foes clog, heroes who start too far from a timed event to reach it, or a fight with too few squares. Change the squares in the map file and the simulator file together, and size again. Never edit the page.
6. **Copy the page** to `v12/maps/<slug>-rating-<hero level>-<heroes>.md`. Check its title says "hero level". In its header, replace the simulator's standard note with one paragraph saying: the date, that foes pass through each other, the campaign step it is sized for, the raise built in, and the three check numbers.

One map takes about half an hour of computer time. The Stargazer's Tower: factors 2.5 minutes, curve 11 minutes, raise curve 9 minutes, each check about 1 minute. Its results on 29 December, with foes passing: raise 355, check 0.99, 1.51 and 2.89.

## Step 6. Add the mission to the campaign

In `v12/campaign.md`, Mission pool, change the mission's row:

| Column | Put |
|---|---|
| Synopsis | The App block's Description, then "Likely reward: " and the App block's Reward, word for word |
| Map file | `maps/<slug>.md` |
| Status | `Draft` until the map has been played and compared with the simulator. Then `Ready` |
| In a few words | The App block's "In a few words", word for word |

## Step 7. Check everything again

```
python3 -I v12/build/maplint.py v12/maps/<slug>.md
```

It must now say `ok` with no ERROR. Then confirm by hand:

| Check | How |
|---|---|
| The map file and the simulator file agree | Compare every fight's squares with Part 4, "Simulator file" |
| The rating page's foe names are the map's | Each `## F1.` heading and every foe named in a row appears in the map's Opponent numbers |
| Part 2 has nothing Lantern does not act on | Read it once as Lantern: could you run the mission from Parts 1 to 3 alone? |
| Nothing is invented | Every reward is in a To find row; every foe is in Opponent numbers; every square is on a printed tile |

## Step 8. Hand over

Commit the five things together. Say in the commit message what was sized and the three check numbers. The map is a **draft** until it has been played: its header says "not yet play-tested" until an AI-to-AI test has been run and compared with the simulator.

## The checker

`v12/build/maplint.py` reads the tiles and token counts from the kit page. An ERROR fails the map.

| It checks | ERROR or warning |
|---|---|
| The four PART headings, exactly as the model has them, and the "How this file is used" line | ERROR |
| The header names the file and says the hero level | ERROR |
| Part 1 has Synopsis, Hook, Start, Mission information and App, in that order | ERROR |
| Mission information has the pointer to the Trade rules and exactly four numbered lines | ERROR |
| The App block has its eight fields in order | ERROR |
| Part 2 has Opponent, Opponent numbers, Fights, Party rating, Clock and Areas, in that order | ERROR |
| Opponent numbers has its two tables and the Nature lines table | ERROR |
| Every fight has Where and when, and a Token and Square table | ERROR |
| No token or hero in a fight, at the start, or as a person or furnishing is on a Blocked square | ERROR |
| No trap is on a square where a hero starts the mission or a fight | ERROR |
| The rating page exists, carries the map's name, has the same fights in the same order, and its ratings rise | ERROR |
| The clock table has Easy, Normal and Hard, and gives no time for an empty search | ERROR |
| The clock has a "The goal is met" line | warning |
| Every area names its faces, has a Lay line, at most three faces, and a Way on | ERROR |
| Every area has a trap, the count matches the rows, and there are no more traps than the hero level | ERROR ("Trap (0)" with "None", on an older map, is a warning) |
| An area has only one Way on, or no To find | warning |
| No two faces of the same tile are used | ERROR |
| Every square named exists | ERROR |
| Furnishings are within the kit's counts, links are real link tokens, monster tokens stop at M14 | ERROR |
| More than one level has a Links between levels table | ERROR |
| Part 3 has Win, Partial and Lose | ERROR |
| Part 4 opens by saying Lantern never reads it | ERROR |
| Expected loot is the same wherever it is given | ERROR |
| No em dash | ERROR |
| A bare "level", or "melee" | warning |
| An ERROR that Part 4 lists under "Kept as it is" | Passed, and shown as a warning. For a departure made on purpose: write what the checker says, word for word from its start, and why it stays |

It does not check the story, the simulator file, or whether a square makes sense. Those are steps 2, 4 and 7.

## What is not sized yet

Say so in the map file, as the model does, and do not guess:

- **3 heroes.** Run step 5 again with `H=3` for a 3-hero page.
- **Other hero levels.** Each needs its own step 5 and its own page.
- **A fight worked out without the simulator.** There is no formula.
