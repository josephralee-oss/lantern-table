# Lantern Table: making a map

Version 7, 10 December 2026 (optional fights and the fanatic example changed 16 December 2026; foe targeting added 17 December 2026). For anyone building a map file, and for a Lantern who has to build a mission on the spot because the table wants one that has no map yet. A finished map file follows the shape of the ready map files (fetch one, such as `maps/library-lost-things.md`, to see a complete example).

## 1. If you are a Lantern building a map in the middle of a game

Do this quietly, then play it as if the map had always existed. Never show the players these numbers.

1. Choose the mission's story from the mission pool in `campaign.md` (its synopsis, opponent and clock), or make a short one that fits the campaign stage.
2. Choose 3 to 5 areas, each one or two map tiles, joined by doors, stairs or ladders. Give each area two or three things to find and one way onward.
3. Choose 2 to 4 kinds of opponent (section 3) and write their numbers at the heroes' level.
4. Set two fights on every route (a **main** fight, then the **climax**) and at most one **optional** fight (section 4), using the recipe in section 6 for the heroes' number and the difficulty.
5. Give every opponent a Nature line (section 3) and every fight a "where and when" and a list of squares for the tokens.
6. Set a clock (section 7), three exits (win, partial, lose) and the loot (section 11).
7. Keep it in your head as a map file, and play.

## 2. What a map file holds

In this order: Synopsis, Hook, Opponent, Opponent numbers (with a Nature line for each), Combat difficulty, Fights, Clock, Start (for the setup sheet), Areas, Links between levels, The location, Twist, Exits and rewards, Loot, Mission information (for sale at the Lantern Tavern), The longer nights, Kit check, App (for the Lantern Table app's screens: Title, Type, Audience, Style, Length, In a few words, Description and Reward, the same as the mission's row in the campaign page's pool, with no secrets in it).

- **Areas** name their tiles and faces, their level (Ground, Upper 1, Cellar and so on), the ways onward, and the finds. Every square named anywhere must exist on the tile named.
- **Fights** each give where and when, the squares for tokens in order, and a table of who fights for 1 to 4 heroes on Easy, Normal and Hard.
- **Combat difficulty** gives the rank for each setting (section 5).

## 3. Opponents

**Numbers.** Write each opponent at level 1 on Normal, then scale to the heroes' level:

| What | How it grows with the heroes' level |
|---|---|
| Armour class, to hit, saves | +1 at level 3, +1 more at level 5 |
| Hit points | level 1 hit points x (1 + 0.6 for each level above 1), rounded |
| Damage | the dice stay the same; the flat bonus goes up by 1 for each level above 1 |
| Attacks | one a turn; a **leader** makes two a turn from level 4 |

Good level 1 starting points: a weak minion has armour class 12 to 13, 7 to 9 hit points, +4 to hit and 1d4+1 to 1d6+1 damage. A sturdy one has 10 to 12 hit points. A leader has 20 to 25 hit points and 1d8+2. A brute has 30 to 35 hit points and 2d6+1.

**Big ones.** A **big** minion has half as many hit points again and does 1 more damage. Use it to fine-tune a fight without adding a token.

**Range, speed and abilities.** Say in the attack whether it is melee or has a range ("shortbow, range 16"), give its Move, and say if it flies, burrows or swims. Write any special ability plainly in its note, with a difficulty for any save. These all count towards how hard it is (section 6).

**Foe types: Ranged and Pack hunter (tested December 2026).** Most fights should mix hand-to-hand foes with one of these. Mark them in the foe's entry, and copy the rule line from the DM file (section 4g) so Lantern has it in front of it:
- **Ranged:** shoots the nearest hero it can see; steps back out of reach first if a hero is next to it (giving a free swing), or shoots at disadvantage if it cannot. Give the range ("range 12"). **Start ranged foes on Raised squares** where the area has them (a gallery, a stage, a cart), written into the fight's start positions: they get +2 to hit from there (DM file 6i), and the fight simulator sizes the fight with that in.
- **Pack hunter:** attacks with advantage when another foe that is not incapacitated is next to the same hero. Best for animals and swarms, in groups of three or more.
Both are sized in the fight simulator like everything else, so never add one to a fight without re-sizing it.

**Traps (December 2026).** Every area holds at least one trap, and at most as many as the heroes' level: a level 1 map has one an area, a level 3 map one to three. Choose the number area by area to fit the story, so some maps are heavily trapped and others light; say it in each area's entry ("Traps: 2, the doorway and the chest"), with a word on what each is (a falling flour bag, a snare, a loose stair, a dart in the lock). Never give a trap's numbers: the DM file's trap table sets them by level. Put traps where heroes are likely to go or to search, and give kids' maps funny traps (a flour bomb, a mousetrap, a bucket of custard). The fight simulator takes the expected trap damage off the heroes before each fight, so a map's traps must be written before its fights are sized.

**Nature line.** Every opponent gets one line saying how it behaves when a fight turns, using the four responses in the DM file: fight on, falter (one round of holding back with disadvantage), flee (on its own turn, free swings unless it backs off carefully), surrender (only if it can talk). Examples:

- A fanatic leader: "Never surrenders, never falters and never flees. He fights until he is beaten."
- A summoned or mindless swarm: "Never flees or surrenders. If its master falls, it falters for one round, then fights on."
- A selfish minion: "Paid, not loyal. Badly hurt (a quarter of its hit points or less), it flees on its turn, within the limits on fleeing in the DM file. Nothing else makes it run."
- A hungry beast: "Badly hurt, or fed, it flees on its turn."

**Targeting.** Every foe's Nature line ends by saying it attacks the nearest hero every turn ("It attacks the nearest hero every turn."). Fights are sized in the fight simulator with foes going for the nearest hero, so a foe left to pick its own target plays harder or easier than its rating. An optional beast can say it from the moment it wakes ("Woken, it attacks the nearest hero every turn."). A shooter shoots the nearest hero it can see, stepping away first if a hero is next to it.

Never write a Nature line that makes a foe leave or give up because of how the fight is going for its side ("fights while its side outnumbers the heroes", "gives up when the leader falls", "runs when half are down"). One kill then empties the board, and the fight is far easier than its rating. A foe leaves only when it is itself badly hurt, inside the DM file's limits on fleeing: nobody before the end of round 2, never the two strongest foes, never more than half the starting foes.

## 4. Fights

**Roles.**

- **Main:** on every route, before the climax. It should matter but not decide the mission.
- **Climax:** on every route, the hardest fight, with the opponent from the story.
- **Optional:** only if the party chooses it (a side room, a sleeping beast). It must be clearly avoidable, and it always guards something worth having: a named item, or gold and cards. The map may give a clever way to reach the prize without fighting (a sneak, a lure, winning the beast over), or it may not. A fight with nothing behind it is not worth a table's time.

**Shapes.** A swarm (many weak foes), a squad (a few regulars), a boss (one leader with helpers) or an elite (one or two strong foes). Mix shapes across the mission.

**Most foes on the board at once:** 2 for 1 hero, 4 for 2 heroes, 5 for 3 heroes, 6 for 4 heroes. More can come later only as reinforcements (section 6).

**Placing tokens.** List more squares than the largest row needs, in the order to use them, with big ones on the last squares used. Never place a foe next to a hero at the start unless the story says it is an ambush. Place foes who shoot or cast further back than those who fight hand to hand, behind them where the ground allows. How far apart the two sides should start has not been settled: it needs more play tests, so for now note each fight's starting distance in the map and record in every test how many rounds passed before each group of foes first attacked.

**These limits are for the map file and for Challenge mode.** They say what a map may write into a fight, so that its rating holds. In Adventure mode the fights are built the same way, but at the table Lantern may let a player's clever idea take foes out or end a fight (the Adventure play page, A clever idea in a fight). Never write that into the map.

**Keeping a fight as hard as its rating.** The sums in section 6 assume that every foe in the row is on the board and attacks on every one of its turns until it is beaten. Each rule below comes from a play test where a map broke that assumption and the fight turned out far easier than its number. (At Thornwick Mill, raising the party rating from 900 to 1150 gave an easier game, strain 19 against a target of 30, because of the map's own rules and not its numbers. With the rules below applied, the same rating gave strain 32.)

- **No hiding or waiting.** No foe spends a round only waiting, watching or hiding. If the story wants a leader behind cover (a hedge, a pillar, a balcony), the cover holds for round 1 at most: write that from round 2 he comes out and fights like any other foe, and that he does not go back.
- **The story never removes or freezes foes.** Proof, persuasion, a bribe or a clever trick may take **one plain foe** off the board, once, never the leader and never a big one. It never makes foes hang back, lose a turn or change sides, and it never ends the fight. Anything stronger than that must be counted in the sums as a smaller fight.
- **The fight ends when no foe is left.** Never write "the fight ends when the leader falls" or "his men give up when he drops". Followers fight on and leave only by their own Nature lines. Otherwise the party kills one foe and skips the rest, and the leader's hit points become the whole fight.
- **Abilities in the sums are used.** If a foe's special attack, lamp, breath or spell is counted in its numbers, say when it uses it: "the first turn he has a clear throw at two or more heroes, or at one if that is the best he will get".
- **Hazards say exactly what they do.** For fire, smoke, a pit or a flood give: the squares, the damage and when it is taken (once a turn, on entering or starting a turn there), whether it can be crossed, whether it blocks sight, and how long it lasts. A hazard never walls a foe off from the heroes.
- **Terrain that blocks sight says who can target whom.** Name the squares a hero must stand on to attack the foe behind it. It must not shelter a foe for more than round 1.
- **Every number a player could question is written down.** Save difficulties, hazard damage and anything a foe's ability does go in the map file. A number left to memory gets changed at the table.
- **At levels 1 and 2 a fight is not all weak foes.** One hit kills a weak foe and one Sleep can drop several, so at least one foe in each must-do fight has enough hit points to take two hits (a big one, a beast or the leader).
- **One box for the special rules.** Put everything unusual about a fight in a short list headed "Special rules for this fight". Before the map is finished, read each one and ask: does it take a foe's turn away, take a foe off the board, or end the fight early? If yes, cut it down to the limits above or count it in the sums.
- **Say where story items end up.** For anything the party must come away with (a shard, a letter, a key), say where it is found, who holds it, where it goes when the mission ends and what the save should say.

## 5. How hard: the targets and the rank

Difficulty is set by **heroes going down over the whole mission** (every drop to 0 hit points counts, the same hero more than once), for 4 heroes with normal kit, and by how often the party loses:

| Setting | Heroes down, 4 heroes | Party loses | Feels like |
|---|---|---|---|
| Easy | about 0 to 1 | almost never | a story with some scrapes |
| Normal | 1 to 2 | almost never (under 1 in 20) | real danger, but the party wins |
| Hard | 3 to 6 | about 1 game in 3 | heroes drop often; a real chance of losing |

Maps are balanced for **3 or 4 heroes**. For 3 heroes, set the fights so the **party loses about as often** as 4 heroes would on that setting. They then have fewer heroes going down, which is right: one hero down is a bigger share of a small party. Rows for 1 and 2 heroes are a rough guide only: scale the 3-hero row down and don't spend time tuning them.

**Kit.** Normal kit is what heroes have after the opening missions: their level's cards, a healing potion or two, a few picks. A party with less will see more heroes down; a party with more, fewer.

**Rank.** Each map file gives a rank for each setting and level. It comes from the size of the must-do fights (their adjusted XP added together, section 6) compared with the Normal size for that party and level (the anchor, section 6, step 5):

| Rank | Name | Size compared with Normal | Expected heroes down, 4 heroes |
|---|---|---|---|
| 1 | Gentle | up to 0.65 times (Easy is 0.6) | half a hero or fewer |
| 2 | Light | 0.65 to 0.85 | up to 1 |
| 3 | Steady | 0.85 to 1.15 (Normal is 1.0) | 1 to 2 |
| 4 | Tough | 1.15 to 1.35 | 2 to 3 |
| 5 | Hard | 1.35 to 1.7 (Hard is 1.45) | 3 to 6 |
| 6 | Brutal | more than 1.7 | more than 6 |

The heroes-down column is what each rank should feel like; play tests check it.

## 6. Setting the fights: the numbers

These are the D&D 2014 encounter rules, which matched our play tests best of the methods tried. No simulation is used: fights are sized by these sums alone. They give a fight's size in **adjusted XP**, to compare with the party's thresholds.

**Step 1: each opponent's XP.** Work out a challenge rating from its numbers at the heroes' level. Find the row for its hit points (add any temporary hit points) and the row for its damage per round (average damage x attacks). Move the hit point row up one for every 2 points of armour class above the row's armour class (down one for every 2 below), and the damage row likewise for to hit. Average the two rows.

**Read the table smoothly, not in whole rows.** A foe with hit points a third of the way from one row's top to the next sits a third of the way between the two rows, and the same for damage; armour class and to-hit shift the row by the difference divided by 2, without rounding. Its XP is read the same way between the two rows' XP. So every extra hit point or point of damage adds a little XP: there are no jumps, and a fight can always be made a little harder or easier. (balance/model.py does this as adjusted_xp_c.)

Special abilities count before you look up the rows:

| Ability | Counts as |
|---|---|
| Damage it deals once a fight (a breath, a thrown lantern, burning squares) | the average total damage to everyone it's likely to hit (about 2 heroes; three quarters of that if a save halves it), divided by 3, added to damage per round |
| Flies and attacks at range | +2 armour class |
| A defensive trick (hides, slips away, a minion takes a hit, a cloud that blinds attackers) | +1 armour class |
| Holds a hero who fails a save (they lose their turn) | +1 armour class, +2 if it also attacks |
| Blinds or inks a hero it hits (disadvantage on their next attack) | +1 armour class |
| A shove or knock prone on a hit | +half a point of armour class |
| Gives every foe advantage for a round (like Ashe's black lantern) | a third of the whole group's damage per round, divided by 3, added to its own damage per round |
| Takes double damage from fire or areas | no change (the heroes have to have and use the right spell) |

| CR | XP | Hit points | Armour class | Damage per round | To hit |
|---|---|---|---|---|---|
| 0 | 10 | 1 to 6 | 13 | 0 to 1 | +3 |
| 1/8 | 25 | 7 to 35 | 13 | 2 to 3 | +3 |
| 1/4 | 50 | 36 to 49 | 13 | 4 to 5 | +3 |
| 1/2 | 100 | 50 to 70 | 13 | 6 to 8 | +3 |
| 1 | 200 | 71 to 85 | 13 | 9 to 14 | +3 |
| 2 | 450 | 86 to 100 | 13 | 15 to 20 | +3 |
| 3 | 700 | 101 to 115 | 13 | 21 to 26 | +4 |
| 4 | 1100 | 116 to 130 | 14 | 27 to 32 | +5 |
| 5 | 1800 | 131 to 145 | 15 | 33 to 38 | +6 |
| 6 | 2300 | 146 to 160 | 15 | 39 to 44 | +6 |

**Step 2: reinforcements and summons.** They come on a timetable of rounds (section 7). Count each wave's XP at a share set by the round it first acts:

| First acts in round | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Can't be stopped | 100% | 80% | 64% | 51% | 41% | 33% | 26% |
| Can be stopped | 100% | 80% | 60% | 40% | 20% | 0% | 0% |

A leader's summons can be stopped (by felling the leader). Assume a fight lasts about 6 rounds.

**Step 3: the multiplier.** Multiply the total by the number for the size of the **starting group** (not counting later waves): 1 foe x1, 2 foes x1.5, 3 to 6 foes x2, 7 to 10 foes x2.5. For 1 or 2 heroes use the next number up (so 1 foe x1.5, 2 foes x2, 3 to 6 foes x2.5).

**Step 4: compare with the party.** Each hero's thresholds, by level (multiply by the number of heroes):

| Level | Easy | Medium | Hard | Deadly |
|---|---|---|---|---|
| 1 | 25 | 50 | 75 | 100 |
| 2 | 50 | 100 | 150 | 200 |
| 3 | 75 | 150 | 225 | 400 |
| 4 | 125 | 250 | 375 | 500 |
| 5 | 250 | 500 | 750 | 1100 |
| 6 | 300 | 600 | 900 | 1400 |

A fight below the Easy line is Trivial; from the Deadly line up it is Deadly.

**Step 5: set each fight's size (the anchor).** The anchor comes from the Library of Lost Things: Joe's hand-set Hard fights, played in tests 8 to 10, priced smoothly (2709 adjusted XP for 4 level 3 heroes).

- **Normal:** the main fight's size is 0.87 times the Hard line; the climax's is 0.87 times halfway between the Hard and Deadly lines. The optional fight sits halfway between the two.
- **Easy:** 0.6 times the Normal sizes. **Hard:** 1.45 times. Any party rating is the same sum: the Normal size times the rating over 1000.
- The climax is always the bigger one.

Adjusted XP per hero (multiply by the number of heroes):

| Level | Easy main | Easy climax | Normal main | Normal climax | Hard main | Hard climax |
|---|---|---|---|---|---|---|
| 1 | 40 | 45 | 65 | 75 | 95 | 110 |
| 2 | 80 | 90 | 130 | 150 | 190 | 220 |
| 3 | 115 | 165 | 195 | 270 | 285 | 395 |
| 4 | 195 | 230 | 325 | 380 | 470 | 550 |
| 5 | 390 | 480 | 650 | 805 | 945 | 1165 |
| 6 | 470 | 600 | 780 | 1000 | 1135 | 1450 |

**Step 6: build the fight to its size, big changes first, then small ones.**

1. **Big changes** set the shape of the fight. Each map lists, for each fight, the big changes that suit its story, in the order to use them: adding or removing a foe, making minions big or plain, the leader a level up or down, a wave or summons that can be stopped, the Lantern's blessing, a hazard (section 8). Start from the plainest lineup and apply big changes, in the map's order, while the fight is still more than about 10% below its size. Stop at the lineup nearest the size.
2. **Small changes** close the rest exactly: raise or lower every foe's hit points and damage together by the same share, until the fight's adjusted XP equals its size. Damage moves by its flat bonus (round to the nearest whole number); hit points to the nearest whole number. Both move together so a harder fight hits harder rather than just lasting longer.
A wave or summons is a big change only in rows rated 1400 or more (section 7).

3. **Easier works the same way in reverse:** take big changes away first (the last added goes first), then lower hit points and damage.

There is no top or bottom: a party rating of any size is the same two steps. Keep the Normal lineup plain (no more than 5 foes on the board for 4 heroes, no tool at its limit), so there is room both ways.

Build each fight this way for every level the map can be played at (get missions: levels 2, 3 and 4; locate missions: levels 3, 4 and 5; the campaign tables' Level played at column) and for 3 and 4 heroes. Each level gets its own table: opponents' numbers grow more slowly than the heroes, so one table scaled up does not work. The optional fight costs about the same as the main fight (17 December 2026).

The numbers are a guide, not a promise: the same fight played three times has cost a party anything from a tenth of its hit points to nearly everything, depending on dice and tactics. Aim for the band, then trust the play tests.

## 7. Reinforcements, summons and clocks

**Reinforcements** come on a timetable of rounds. Beating foes never brings a wave early, with one exception: a cleared board (below). For a wave that acts from round N: warn the table at the end of round N minus 2, in one sentence at the place they come from; they arrive at the end of round N minus 1 at that place, never next to a hero if another square is free; they act from round N. Waves are at least two rounds apart, only one at a time. Write the round for each wave in the fight table ("then 2 waves of 2 ink imps, acting from rounds 3 and 5").

**Only from a rating of 1400.** A fight row rated below 1400 never has reinforcements or summons: every foe is on the board when the fight starts. Below 1400, extra rating is spent on more foes (up to the most on the board at once), big ones, a foe a level up, and then hit points and damage. At levels 1 and 2, where a hero's hit kills most foes outright, prefer tougher foes to more foes. Rows rated 1400 or more may add waves and summons. So the Easy and Normal columns never have them, and the Hard column may. At levels 1 and 2 the first wave acts from round 3, because fights there are short. (Play tests 15 and 17: at ratings of 900 and 1150 the fights lasted 2 to 5 rounds and waves set for round 5 never arrived, though the sums had counted them.)

**If the board is cleared early.** Waves keep their rounds. But if every foe on the board is beaten while a wave is still to come and has not been stopped, the next wave arrives at once and acts from the next round, so the fight carries on and no wave is ever missed. Any later wave keeps its own round, or comes the same way if the board is cleared again.

**A way to stop them** (optional but good): something on the map the heroes can do, such as topple the shelves they pour from (an action, strength check difficulty 12), bar the door, or fell the one who calls them. Once done, no later wave is warned; a wave already warned still comes. If the heroes never stop them, every wave comes, and a fight can be lost that way. That is fine.

**Summons:** a leader can summon on its own turn as a bonus action, on a fixed timetable (for example rounds 2, 4, 6). The new foe appears next to the leader and acts from the next round. When the leader falls, the summoning stops.

**Clock:** give each setting a start time and a deadline in story terms. Normal has about 3 hours 50 minutes of game time, Hard about 3 hours, and Easy no clock. A fight takes ten minutes; searching an area ten; a proper conversation fifteen.

## 8. Tools for a tougher climax

Use these instead of piling on more foes:

- **Next level up:** the leader uses the next level's row of its numbers, or two levels up (at level 4 it gains a second attack).
- **The Lantern's blessing:** the leader gains 20 to 40 temporary hit points that never heal back.
- **Summons** on a timetable (section 7).
- **The fall of the leader** makes its followers falter for one round (their Nature line), giving the party a moment to turn the fight.
- **Terrain:** something heavy to topple (2d6 damage at level 3, 3d6 at level 5), a narrow door to hold, a ledge to fall from.

**Anchor lineups for the party rating** (agreed, not yet in play). Each must-do fight gets lineups built to these sizes (the Normal anchor times the share below), for 3 and 4 heroes and each playable level. Between two neighbouring lineups, scale every foe's hit points by the rating played divided by the lower lineup's rating, never by more than about 1.2 times: beyond that a fight stops feeling bigger and just becomes a slog. Spend the extra in this order:

| Anchor rating | Share of baseline XP | Typical lineup changes from the baseline |
|---|---|---|
| 600 | 0.6 | fewer minions, no waves, leader with fewer hit points |
| 800 | 0.8 | one minion fewer, or the big ones made plain |
| 1000 | 1.0 | the Normal table as balanced |
| 1200 | 1.2 | minions made big, or a wave that can be stopped |
| 1450 | 1.45 | the Hard table as balanced |
| 1700 | 1.7 | leader one level up, a second wave |
| 2000 | 2.0 | the Lantern's blessing, summons |
| 2500 | 2.5 | a tougher opponent type or a second leader |

Above 2500, build from the XP sums in section 6: the baseline adjusted XP times the rating over 1000, spent in the same order. The most foes on the board at once still applies.

## 9. Checking a map

There is no simulation. A map is checked in two ways:

1. **The sums:** every must-do fight lands close to its anchor size (section 6, step 5) for each playable level, for 3 and 4 heroes, on all three settings, and the rank in the Combat difficulty section matches.
2. **Play tests:** AI play tests (and Joe's tests at the table) show whether the setting feels right: heroes down and losses as in section 5. If several play tests disagree with the sums in the same direction, change the anchor for every map, not just that map.

**Reading a play test.** For each must-do fight, write down how many rounds it lasted, how much damage the heroes took, how many foes left without being beaten, and the round in which each group of foes first attacked. A must-do fight that is over in 2 rounds, or costs the heroes less than about a tenth of their hit points, was too easy whatever the sums say. Before touching any number, look for the rule that took turns away (the list in section 4): a leader who hid, foes who fled or stood aside, a wave that never came. Fix the rule first and test again. Change the anchors only when a fight that was played as written still misses.

**One change at a time.** Between two play tests of the same map, change either the rating or the design, never both, or the result cannot be read. Test a map at the setting it will mostly be played at: a map tested only on Hard says nothing yet about Normal.

**What has been tested so far.** The Library of Lost Things: Hard only, at level 3. Ashes at Thornwick Mill: Normal at level 1, at ratings of 900 and 1150. The level 1 anchors are an extrapolation, and nothing below Hard has been tested at level 3.

Each map file says which version of the method it was built on (see the mission pool's Built on column).

## 10. Checklist

- Every route reaches a main fight and the climax; the optional fight is clearly optional, and it guards something worth having.
- Every must-do fight equals its anchor size for each playable level (get missions: levels 2, 3 and 4; locate missions: levels 3, 4 and 5), big changes first, then hit points and damage.
- Every opponent has numbers at the heroes' level, a range, a Move, its abilities with any save difficulty, and a Nature line.
- Every fight has where and when, token squares in order, and a full table for 1 to 4 heroes on all three settings (3 and 4 balanced, 1 and 2 a rough guide).
- Reinforcements give a round, a warning and an entry point; summons give a timetable. No row rated below 1400 has either.
- Shooters and casters are placed behind the hand-to-hand foes; no foe hides or waits after round 1.
- No Nature line makes a foe leave because of how its side is doing; the fight ends only when no foe is left.
- The story can remove at most one plain foe, once. Nothing freezes foes or ends the fight early.
- Every hazard and special ability gives its squares, damage, timing and when it is used; every fight's special rules are in one list and each has been checked against the three questions in section 4.
- Each must-do fight at levels 1 and 2 has at least one foe that can take two hits.
- Every story item says where it ends up and what the save records.
- Every square named exists on its tile; the clock and exits are set.
- A room with a pit, a chasm or a wall across it says in plain words how to get round it, naming the open squares, and says it never cuts the room in two (unless it is meant to, and then it names the way across).
- A route exists from every foe's start square to every hero's start square: walk each one on the tile and confirm it.
- The loot fits the budget for the map's level (section 11), the map states its expected loot, and it names no more kit finds than the mission has.
- No em dashes in any player-facing text; plain words a child can follow.

## 11. Loot

Loot changes how hard the next mission is: gold buys potions, and the supplies part of the scorecard is measured against each map's expected loot. So every map of the same level gives about the same. Only level 1 has a budget so far; the other levels are still to be set.

**Level 1 budget (opening missions).** New on 10 December 2026 and not yet play-tested. For scale: a level 1 hero starts with 8 to 15 gold, and a healing potion costs 20 to buy.

| What | Budget | Notes |
|---|---|---|
| Win reward | 20 gold for each hero | Partial win 10 each. Lose nothing. |
| Coins placed | 10 gold for each hero (30 for 3 heroes, 40 for 4) | In three or four places. A purse taken from a beaten foe counts. A typical party finds about two thirds. |
| One-use cards placed | 4 or 5 printed cards, about 90 in shop price together | No single card with a shop price over 30. So no Greater healing, Potion of fire breath, Scroll of Revival or Mending salve at level 1. |
| Kit finds | 2 a mission | Picked at the new game (campaign page, section Kit finds) and placed by Lantern. Anything the map names counts as one of the 2. A map's own find at level 1 has a shop price of 60 to 80 and gives no lasting bonus to armour class, to hit, damage or saves. |

**Expected loot** is what a typical party brings home, not everything on the map: nobody finds it all. State it in the map file: the win reward for the whole party, plus two thirds of the coins placed, plus one third of the shop price of the one-use cards placed (a found card counts at half its shop price in the scorecard). Kit finds are not counted. At level 1 that is about 110 for 3 heroes (60 + 20 + 30) and about 137 for 4 (80 + 27 + 30). Where the number of heroes changes the coins, give the expected loot for 3 and for 4.

**Values.** The Value column of a map's Loot table is what the trader pays: a quarter of the shop price, rounded up. Buying costs the shop price.

**Kit finds.** Lantern picks every mission's kit finds at the new game and keeps them in the save: 2 a mission, and 3 at level 3 (the table on the campaign page). Lantern also chooses where they are, by the rules in the DM file (section 8c): obvious loot, guarded by a must-do fight, on the tile, in a furnishing, or hidden behind a check, no two in the same kind of place. **Most maps need say nothing about them.**

A map file may name a spot or an item where the story wants one:

- **A named spot:** give the tier and the place, "a fine kit find in the chest behind the leader". Lantern puts the step's pick of that tier there.
- **A find of its own:** a named item with its place and what it does, such as the Mirror of true faces behind the portrait. List it in the Loot table with its value.

Each one named uses up one of the mission's kit finds, so never name more than the mission has, and never name a tier the level does not have (the table on the campaign page). A named find may sit behind the optional fight: that is what the fight is for. A party that skips it goes without, and that is fine. Parties are allowed to do well or badly, and the party rating catches up over time.

**Where it goes.** Spread the finds across the areas so that a party that skips one area still finds most of it. List every find in the Loot table with its area and value.

