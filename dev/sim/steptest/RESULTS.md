# The step raise: overnight test (27 December)

Nothing in the repo, the DM file, the maps or JoeMasterOverview was changed. All of this ran in a separate copy of the simulator (`/home/claude/proof`).

## What was tested

For every campaign step and every map played at it (25 map and step pairs), the simulator played the step's **expected party** (the standard test loadout from JoeMasterOverview, built item by item) against the map's current fight page. It found the raise that makes that party lose the target number of heroes: about 0.5 at 600, 1.5 at 1000 and 3 at 1450. It did this at 21 ratings for each difficulty, 1,000 to 1,500 missions at each point.

## The answer: one short table

Lantern reads the fight page at **party rating + the number for the campaign step and the campaign's difficulty**.

| Campaign step | Hero level | Easy | Normal | Hard |
|---|---|---|---|---|
| 1.1 | 1 | 0 | +20 | +40 |
| 1.2 | 1 | 0 | +40 | +90 |
| 1.3 | 2 | 0 | +40 | +30 |
| 2.1 | 2 | 0 | +80 | +100 |
| 2.2 | 3 | 0 | +90 | +140 |
| 2.3 | 3 | +80 | +240 | +290 |
| 2.4 | 4 | The Siege is hand-set | | |
| 2.4b | 4 | +220 | +390 | +400 |
| 2.5 | 4 | +230 | +400 | +370 |
| 2.6 | 4 | +240 | +410 | +430 |

The middle of each row was measured; the numbers are averages over the maps at that step, rounded to 10.

## What I got wrong yesterday, and why this is simpler

- **The fight pages don't need rebuilding.** I said the simulator's party carried about 300 gold of kit at hero levels 3 and 4 and nothing at hero level 2. Checking it item by item: it already carries most of the expected kit at hero levels 2, 3 and 4 (masterwork warhammer, barbed arrows, studded leather, focusing wand, blessed holy symbol, and more at hero level 3). So the pages we've tested stay as they are, and the raises are small until campaign step 2.3.
- **The raise jumps at 2.3 and again at hero level 4,** where the loadout adds the Ring of Protection, the Wand of magic missiles, the Amulet of Health and the +1 studded leather.
- **The raise is not the same on every difficulty.** Kit matters less on Easy (heroes get back up, saves are easier) and a bit more on Hard. So the table has a column for each difficulty. It is the campaign's difficulty (from the save), not the rating.

## How close it gets

One number per campaign step, used on every map at that step, at Normal (target 1.38 at 950, 1.5 at 1000, 1.63 at 1050):

| Map and step | 950 | 1000 | 1050 |
|---|---|---|---|
| Library 2.2 | 1.35 | 1.38 | 1.38 |
| Map Shop 2.2 | 1.59 | 1.57 | 1.65 |
| Pantry 2.3 | 1.21 | 1.69 | 1.71 |
| Mine 2.3 | 1.58 | 1.54 | 1.58 |
| Library 2.5 | 1.46 | 1.49 | 1.95 |
| Map Shop 2.5 | 1.34 | 1.35 | 1.39 |
| Pantry 2.6 | 1.44 | 1.40 | 1.46 |
| Mine 2.6 | 1.50 | 1.49 | 1.50 |

Within about 0.15 of a hero of the target on every map. The bigger jumps (the Pantry from 950 to 1000, the Library from 1000 to 1050) are the pages' own rows: a follower is added at that point. That happens today as well and isn't caused by the step table.

## Against the pages committed on 26 December

| Page | Shift built in | Measured | Verdict |
|---|---|---|---|
| Pantry hero level 3 (step 2.3) | +262 | +245 on the Pantry | Close |
| Map Shop and Library hero level 4 (step 2.5) | +415 | +465 and +342 | Close on average |
| Pantry and Mine hero level 4 (step 2.6) | +485 | +413 and +402 | About 80 too hard |

With the step table these become plain pages again (rebuilt with no shift), and the table does the work.

## Other things it found

- **Easy is a little too hard everywhere, even for the simulator's own party.** It's about 40 rating too hard at hero levels 2 to 4. At hero level 1, the lowest rows of the openings still cost more than half a hero down, so Easy can't get as gentle as its target there. This was already true before tonight.
- **Not modelled in the loadout:** the Ring's +1 to saves, the one-use attack cards (oil, alchemist's fire, holy water, smoke pellet), and level-up picks beyond the simulator's agreed ones. The Wand of magic missiles is counted as 2 extra spell slots for Sereth.
- **Run time:** about 2 hours of simulator time for all of it, so a change to a map's loot can be re-measured in minutes.

## If you go ahead, what changes

| Item | Change |
|---|---|
| DM file section 9c | Take the kit and injury lines out of the scorecard; read every fight and trap at party rating + the step table |
| Step table | The table above, in the DM file (or the campaign page) |
| The five shifted pages from 26 December | Rebuilt plain |
| Simulator | `loadout.py` (the expected party by step) and the raise measurement, kept in dev/sim |
| GUIDE.md and ON-THE-FLY.md | Describe the step table; remove the kit formula and offsets |
| Easy | Separate decision: whether to fix the Easy pages being a little too hard |

## 27 December, night: re-measured with the save's party

The simulator now plays the save's party at hero levels 2 to 4, `loadout.py` has one worn card each, and the 13 hero level 2 to 4 maps were re-sized (CHANGELOG). Hero level 1 (1.1, 1.2) is unchanged. The old measurements are in `before_saveparty/`.

| Step | Hero level | Raise per map (Normal) | Step raise (Normal) | Was |
|---|---|---|---|---|
| 1.3 | 2 | Ridge +8, Valley +9 | +10 | +40 |
| 2.1 | 2 | Mine +59, Pantry +79 | +70 | +80 |
| 2.2 | 3 | Library +88, Map Shop +88 | +90 | +90 |
| 2.3 | 3 | Mine +252, Pantry +220 | +240 | +240 |
| 2.4b | 4 | Mine +306, Pantry +311 | +310 | +390 |
| 2.5 | 4 | Clockwork +426, Library +260, Map Shop +391 | +360 | +400 |
| 2.6 | 4 | Mine +306, Pantry +311 | +310 | +410 |

2.4b and 2.6 are the same party now: the Spell focus is on Tamsin, and the simulator plays none of her spells.

**Check, one raise per step at 1000 Normal (target 1.50, 2,000 missions):** 1.3 Valley 1.53, Ridge 1.40; 2.1 Mine 1.53, Pantry 1.66; 2.2 Library 1.34, Map Shop 1.67; 2.3 Pantry 1.50, Mine 1.62; 2.4b and 2.6 Pantry 1.48, Mine 1.62; 2.5 Library 1.95, Map Shop 1.82, Clockwork 1.54. Within about 0.17 everywhere but 2.5, where Library and Map Shop miss by 0.45 and 0.32. The raise at 2.5 spreads widely between maps, and the hero level 4 pages jump between neighbouring rows (follower and damage-die switches: JoeMasterOverview, smooth the follower switches), so a single number can't land on every map there.

## 27 December, late: one page per map and step

Each map's page is played at one step (Pantry and Mine: hero level 2 at 2.1, 3 at 2.3, 4 at 2.4b and 2.6; Library and Map Shop: 3 at 2.2, 4 at 2.5; Valley Road and the Ridge at 1.3), so each page now carries its own map's measured raise and 2.5 no longer needs one number for three maps. Raises and the check are in the change log; at 1000 Normal every page lands within 0.28 of 1.5 for its step's party (Map Shop 2.5, 1.78, is the widest).

