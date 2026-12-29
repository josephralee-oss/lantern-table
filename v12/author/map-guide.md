# Lantern Table: making a map

Version 8, 23 December 2026: fights are sized by the fight simulator (sections 3, 5, 6, 8 and 9 rewritten). Version 7 was 10 December 2026 (optional fights and the fanatic example changed 16 December 2026; foe targeting added 17 December 2026). For anyone building a map file, and for a Lantern who has to build a mission on the spot because the table wants one that has no map yet. A finished map file follows the shape of the ready map files (fetch one, such as `maps/giants-pantry.md`, to see a complete example). Section 2 was rewritten on 29 December 2026 to match the layout every map now has.

## 1. If you are a Lantern building a map in the middle of a game

Do this quietly, then play it as if the map had always existed. Never show the players these numbers.

1. Choose the mission's story from the mission pool in `campaign.md` (its synopsis, opponent and clock), or make a short one that fits the campaign stage.
2. Choose 3 to 5 areas, each one or two map tiles, joined by doors, stairs or ladders. Give each area two or three things to find and one way onward.
3. Choose 2 to 4 kinds of opponent (section 3), on the plain base for the hero level.
4. Set two fights on every route (a **main** fight, then the **climax**) and at most one **optional** fight (section 4), sized from a ready map's rating page as section 6 says (Building a mission on the spot).
5. Give every opponent a Nature line (section 3) and every fight a "where and when" and a list of squares for the tokens.
6. Set a clock (section 7), three exits (win, partial, lose) and the loot (section 11).
7. Keep it in your head as a map file, and play.

## 2. What a map file holds

A map file has a title, one line of facts about it, and four parts. The app, and Lantern, use one part at a time, so a section must sit in the right part.

| Part | Sections, in this order | Used |
|---|---|---|
| `# PART 1: BEFORE PLAY` | Synopsis. Hook. Start (for the setup sheet). Mission information (for sale before the mission). App | Until the mission's opening has been told |
| `# PART 2: IN PLAY` | Opponent. Opponent numbers. Fights. Party rating. Clock. Areas. Links between levels. Any section special to this map. The shard, or The location. Twist. The map's own kit find. The longer nights | On every reply of the mission |
| `# PART 3: THE ENDING` | Exits and rewards | At the ending |
| `# PART 4: AUTHOR NOTES` | Combat difficulty. Kit check. Notes moved out of play. Loot table | Never in play |

**Rules for writing one**

| Rule | Detail |
|---|---|
| Part 2 is read on every reply | Every line in it must earn its place. No history of how the map was built, no notes to other authors: those go in Part 4 |
| Say each thing once | A rule that is in `lantern.md` is not repeated in a map, not even as a reminder. A map gives only what is special here: a number, a square, a script, a change to a rule. A map marks a foe **Ranged** or **Pack hunter** and stops there |
| Point by name, never by number | "`lantern.md`, Going down", not a section number |
| A table for anything Lantern looks up | Lantern goes to one entry at a time (`lantern.md`, Which part of the map file to use, and when). Label rows by what they are and when they apply |
| Every square named must exist on the tile named | Check each against the printed grid on the kit page |
| Words | "Hero level" or "campaign step", never a bare "level". "Setting" for Easy, Normal and Hard. "Hand to hand", not "melee". No em dashes |

**The layout of Part 2.** Every map uses these shapes. Copy them from a ready map.

| Section | Shape |
|---|---|
| Opponent | One paragraph: who, and what they want. A **Tone** line. Any "never name" rule |
| Opponent numbers | One table: Opponent, Token, Attack, Move, Armour class, Hit points, To hit, Damage, Attacks a turn, Saves. For a map with several hero levels, two tables: one of Token, Attack and Attacks a turn; one of Opponent by Hero level. Then "Anyone else who fights uses...". Then a **Nature lines** table (Who, Nature). Then **Not an opponent** for anyone who is never fought |
| Fights | For each: a **Where and when** paragraph; a Token and Square table, in placing order, heroes last; a **Starting distance** line; a Special rule and Detail table, with rows named by when they apply ("At the end of round 4", "When the leader falls", "After the fight"); for an optional fight, a "Two ways past without a fight" table |
| Party rating | A table of rating pages; the two-sentence row rule; the expected loot as final figures only |
| Clock | A Setting and Deadline table; **To win**; a table of what takes time on this map |
| Areas | For each: a **Lay** line; one scene paragraph, saying in bold which fight happens here; one two-column table with rows labelled People, Furnishings, Trap (n), Way on, To find, Nothing. A choice with several ways (a toll, a bargain, a locked chest) gets its own Way, Check, Result table |
| Links between levels | A Link, Down, Up table |
| The shard | An Order, Where, How table of the places it can be, then the four standing bullets |
| The map's own kit find | Where it is, what to write on the blank card while unknown, and the item in full with its value |

**Part 4** keeps everything an author needs and Lantern does not: how the fights were sized, the kit check, anything cut from Part 2 with the reason, and the full loot table with values.

**Two versions of each map (29 December 2026).** `maps/` holds version A: the map as a plain look-up. `maps-route/` holds version B: the same map with a numbered "How to use this page" at the head of Part 2 and a "Used at step N" line under each section. Version B is built from version A by `build/make_route_maps.py`: write and change version A only, then run the script. The micro tests decide which version is kept.

## 3. Opponents

**Numbers: the plain base.** Every foe starts from the plain base for the hero level, and the fight simulator then sizes each fight (section 6). Write the base into the map's Opponent numbers; the rating rows replace it in play.

| Hero level | Armour class | Hit points (follower) | To hit | Damage (average) |
|---|---|---|---|---|
| 1 | 12 | 8 | +4 | 1d6+1 (4.5) |
| 2 | 13 | 13 | +4 | 1d6+2 (5.5) |
| 3 | 14 | 18 | +5 | 1d6+3 (6.5) |
| 4 | 14 | 22 | +5 | 1d6+4 (7.5) |

Hero levels 5 and 6 are not set yet. Saves: followers +0, leaders +1 or +2.

**Sizes.** A **follower** is the base, one attack a turn. A **leader** has twice a follower's hit points and two attacks a turn. A **beast** (a lone optional foe) has three times a follower's hit points and two attacks a turn, and uses a boss token on four squares. Nothing else changes a foe's numbers: shape a fight with its types (below), its squares and its story, and let the simulator do the sizing.

**Range, speed and abilities.** Say in the attack whether it is melee or has a range ("shortbow, range 16"), give its Move, and say if it flies, burrows or swims. Write any special ability plainly in its note, with a difficulty for any save. These all count towards how hard it is (section 6).

**Foe types: Ranged and Pack hunter (tested December 2026).** Most fights should mix hand-to-hand foes with one of these. Mark them in the foe's row ("**Ranged**", "**Pack hunter**"). The rule itself is in `lantern.md`, A foe's turn, and is never copied into a map. For the author, the rules are:
- **Ranged:** shoots the nearest hero it can see; steps back out of reach first if a hero is next to it (giving a free swing), or shoots at disadvantage if it cannot. Give the range ("range 12"). **Start ranged foes on Raised squares** where the area has them (a gallery, a stage, a cart), written into the fight's start positions: they get +2 to hit from there (`lantern.md`, Moving), and the fight simulator sizes the fight with that in.
- **Pack hunter:** attacks with advantage when another foe that is not incapacitated is next to the same hero. Best for animals and swarms, in groups of three or more.
Both are sized in the fight simulator like everything else, so never add one to a fight without re-sizing it.

**Traps (December 2026).** Every area holds at least one trap, and at most as many as the hero level: a hero level 1 map has one an area, a hero level 3 map one to three. Choose the number area by area to fit the story, so some maps are heavily trapped and others light; say it in each area's entry ("Traps: 2, the doorway and the chest"), with a word on what each is (a falling flour bag, a snare, a loose stair, a dart in the lock). Never give a trap's numbers: the rules (`lantern.md`)'s trap table sets them by hero level. Put traps where a trap makes sense: on a feature (a chest, crate, lever, door, trapdoor) or a way the heroes must pass (a doorway, stair, bridge, narrow path), never on open ground with nothing to hide it. Heroes find traps only by checking for them (`lantern.md`, Rolls); the simulator counts each trap as 25% of the most it can do, and give kids' maps funny traps (a flour bomb, a mousetrap, a bucket of custard). The fight simulator takes the expected trap damage off the heroes before each fight, so a map's traps must be written before its fights are sized.

**Nature line.** Every opponent gets one line saying how it behaves when a fight turns, using the four responses in the rules (`lantern.md`): fight on, falter (one round of holding back with disadvantage), flee (on its own turn, free swings unless it backs off carefully), surrender (only if it can talk). Examples:

- A fanatic leader: "Never surrenders, never falters and never flees. He fights until he is beaten."
- A summoned or mindless swarm: "Never flees or surrenders. If its master falls, it falters for one round, then fights on."
- A selfish minion: "Paid, not loyal. Badly hurt (a quarter of its hit points or less), it flees on its turn, within the limits on fleeing in the rules (`lantern.md`). Nothing else makes it run."
- A hungry beast (an optional fight): "Fed, it wanders off. Once it fights, it fights until it is beaten." A lone beast never flees once the fight has begun (the rules (`lantern.md`)'s limits on fleeing).

**Targeting.** Every foe attacks the nearest hero every turn: that is the rule in `lantern.md`, and fights are sized in the fight simulator with foes doing exactly that. So a Nature line never says it. Write only what differs ("In round 1 he stays under the hedge", "She only fights if a hero goes for the nest").

Never write a Nature line that makes a foe leave or give up because of how the fight is going for its side ("fights while its side outnumbers the heroes", "gives up when the leader falls", "runs when half are down"). One kill then empties the board, and the fight is far easier than its rating. A foe leaves only when it is itself badly hurt, inside the rules (`lantern.md`)'s limits on fleeing: nobody before the end of round 2, never the two strongest foes, never more than half the starting foes.

## 4. Fights

**Roles.**

- **Main:** on every route, before the climax. It should matter but not decide the mission.
- **Climax:** on every route, the hardest fight, with the opponent from the story.
- **Optional:** only if the party chooses it (a side room, a sleeping beast). It must be clearly avoidable, and it always guards something worth having: a named item, or gold and cards. The map may give a clever way to reach the prize without fighting (a sneak, a lure, winning the beast over), or it may not. A fight with nothing behind it is not worth a table's time.

**Shapes.** A swarm (many weak foes), a squad (a few regulars), a boss (one leader with helpers) or an elite (one or two strong foes). Mix shapes across the mission.

**Most foes on the board at once:** 5 for 3 heroes, 6 for 4 heroes. More can come later only as reinforcements (section 6).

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
- **At hero levels 1 and 2 a fight is not all weak foes.** One hit kills a weak foe and one Sleep can drop several, so at least one foe in each must-do fight has enough hit points to take two hits (a big one, a beast or the leader).
- **One table for the special rules.** Put everything unusual about a fight in its Special rule table. Before the map is finished, read each one and ask: does it take a foe's turn away, take a foe off the board, or end the fight early? If yes, cut it down to the limits above or count it in the sums.
- **Say where story items end up.** For anything the party must come away with (a shard, a letter, a key), say where it is found, who holds it, where it goes when the mission ends and what the save should say.

## 5. How hard: the targets and the rank

Difficulty is set by **heroes going down over the whole mission** (every drop to 0 hit points counts, the same hero more than once), for 4 heroes with normal kit, and by how often the party loses:

| Setting | Heroes down, 4 heroes | Party loses | Feels like |
|---|---|---|---|
| Easy | about 0 to 1 | almost never | a story with some scrapes |
| Normal | 1 to 2 | almost never (under 1 in 20) | real danger, but the party wins |
| Hard | 3 to 6 | about 1 game in 3 | heroes drop often; a real chance of losing |

Maps are balanced for **3 or 4 heroes**. For 3 heroes, set the fights so the **party loses about as often** as 4 heroes would on that setting. They then have fewer heroes going down, which is right: one hero down is a bigger share of a small party. Parties are always 3 or 4 heroes: write nothing for 1 or 2.

**Kit.** Normal kit is what heroes have after the opening missions: their hero level's cards, a healing potion or two, a few picks. A party with less will see more heroes down; a party with more, fewer.

**Rank.** Each map file gives a rank for each setting, from the party rating the fights are sized for:

| Rank | Name | Party rating | Expected heroes down, 4 heroes |
|---|---|---|---|
| 1 | Gentle | up to 650 (Easy is 600) | half a hero or fewer |
| 2 | Light | 650 to 850 | up to 1 |
| 3 | Steady | 850 to 1150 (Normal is 1000) | 1 to 2 |
| 4 | Tough | 1150 to 1350 | 2 to 3 |
| 5 | Hard | 1350 to 1700 (Hard is 1450) | 3 to 6 |
| 6 | Brutal | more than 1700 | more than 6 |

The heroes-down column is what each rank should feel like; play tests check it.

## 6. Setting the fights: the fight simulator

Since December 2026 every fight is sized by the **fight simulator**, not by a table. (Earlier versions of this guide used the D&D 2014 encounter sums: challenge ratings, XP and multipliers. They are no longer used.) The simulator plays each fight thousands of times by the SRD 5.2 rules and the rules (`lantern.md`), on the map's own boards and starting squares, with the standard party (Hilda, Pip, Tamsin and Sereth, at the map's hero level), foes going for the nearest hero, and each area's traps taken off the heroes before the fight that follows them. It then sets the foes' numbers so the mission costs the target number of heroes down.

**The target.** Heroes down over the main and climax fights together, counting only each hero's first two drops, for 4 heroes:

| Party rating | Heroes down (4 heroes) | With 3 heroes |
|---|---|---|
| 600 (Easy) | about 0.5 | three quarters of that |
| 1000 (Normal) | about 1.5 | three quarters of that |
| 1450 (Hard) | about 3 | three quarters of that |

An optional fight (one lone beast) is sized to cost about as much as the main fight, whenever the party chooses it.

**Running the simulator** (for map designers, not Lantern): the steps and commands are in the development guide, `dev/GUIDE.md` (in the repository's dev folder, outside v12).

**What the simulator needs from a map.** For each fight: its board (tiles and faces), every foe's starting square in order, the four heroes' starting squares, the leader's name, the followers' kind and types (Ranged with its range, Pack hunter with its minimum of 3), and how many traps the party passes on the way in. Write all of these in the map file first (Placing tokens, Traps); the simulator reads them from the map's own module.

**Read for the expected party (27 December 2026).** Real parties carry more kit as the campaign goes on. Pages stay plain (one per hero level and party size), and Lantern reads them at party rating + the step raise for the campaign step (the development guide, `dev/GUIDE.md` section 5).

**What it gives back.** For each hero level and for 3 and 4 heroes:

- **The rating pages** (`maps/<map>-rating-<level>-<heroes>.md`): for each fight, rows that climb in small steps, each a complete fight (every foe's hit points, damage and attacks), with the rating it is sized for and the rating per extra hit point for fine tuning. Lantern takes the row at or below the party rating and adds the extra hit points (the map's Party rating section says how).
- **A note for Part 4:** the map's Combat difficulty says what was sized and when. A map carries no fight tables of its own: in play every fight comes from the rating page.
- **A check:** heroes down at 600, 1000 and 1450 against the target, and the hit points lost in each fight as a share of the party's. A map is ready when every setting lands within about a tenth of its target.

**Challenges inside a fight.** A fight may hold one challenge besides beating the foes, and the simulator plays it the way real players do, so the fight is sized with it in:

- **Reach and act:** a hero must stand on given squares and spend an action by the end of a given round (the Dragon's burning box). The best-placed hero goes for it, fighting through any foe in the way; if that hero drops, the next goes.
- **Beat a named foe in time:** a named foe must be beaten by the end of a given round (the Library's page). The party turns on that foe first.

Write the squares, the action and the deadline in the fight's special rules, and what failing it does to the exits. The deadline is the dial for how hard the challenge is, never the foes: aim for it failing about 1 game in 20 on Easy, 1 in 6 on Normal and 1 in 3 on Hard (the simulator reports it), and give Easy and Hard their own deadlines if one round does not suit all three. The squares must be reachable in time from where the heroes start.

**Hazards on the way.** Damage that is not a trap (a smoke-filled vent, a fall, freezing water) counts like a trap: give it in the area's text with its save and damage, and the simulator takes the expected damage off the heroes before the next fight, by how likely the party is to meet it (a side route half the time, the only way always) and the chance of failing the save. Traps and hazards land before the party patches up, so they can be healed like any other damage.

**How the simulator's heroes play (23 December 2026).** They play as the AI-to-AI tests showed real tables play: the party goes for the leader first, Hilda steps into the front line next to as many foes as she can, heroes walk through each other's squares (never foes'), and initiative is one roll for the leader and one for all the followers, with no bonus, as Lantern rolls it. Tamsin has Steady aim only once she takes it at hero level 2. Replayed with the real dice from the tests, the simulator matched the real fights.

**How fights start, in the simulator and at the table (from the 49 recorded test fights, 23 December 2026).** Foes always start on their written squares. Heroes start by the kind of fight:
- **Foes waiting, or a timed event** (the party walks in, reaches a square, or a time comes): on the written start. Write one start for every way in to the fight's area, with Player 1 to 4 squares, and say which is the main way; the simulator plays each way in about as often as parties use it (an equal share unless one is hidden or out of the way).
- **Started by talk or a choice** (refusing a price, an accusation, the stone leaving the throne): the written start about two times in three, otherwise the heroes are wherever they were in the area, within about 3 squares of it.
- **An optional beast, asleep or guarding**: the party picks its ground. A sleeping beast gives one free first strike before initiative (`lantern.md`, Fights); an awake one does not.
A fight that can happen in a second place (Pell in the taproom or the vault, Crake at the gallows or Fenn Hall) writes both layouts in full, and the simulator sizes against both.


**Re-size whenever anything a fight depends on changes:** a foe's type, a starting square, a board, a trap count, or a rule in the rules (`lantern.md`) that changes how fights play (Sleep and high ground did, in December 2026). Never change a foe's numbers by hand afterwards.

**Building a mission on the spot (a Lantern, mid-game).** There is no simulator to hand. Use a sized map of the same hero level as the template: fetch its rating page for the number of heroes, and take its F1 row at the party rating for the main fight and its F2 row for the climax, with that map's foe counts, hit points and damage, renamed for your story. An optional beast is three times a follower's hit points with two attacks, at the base damage for the hero level. Keep foes on plain squares, 2 to 3 squares from the heroes, as the sized maps do.

The numbers are a guide, not a promise: the same fight played three times has cost a party anything from a tenth of its hit points to nearly everything, depending on dice and tactics. Aim for the band, then trust the play tests.

## 7. Reinforcements, summons and clocks

**Reinforcements** come on a timetable of rounds. Beating foes never brings a wave early, with one exception: a cleared board (below). For a wave that acts from round N: warn the table at the end of round N minus 2, in one sentence at the place they come from; they arrive at the end of round N minus 1 at that place, never next to a hero if another square is free; they act from round N. Waves are at least two rounds apart, only one at a time. The rating row gives the round for each wave ("waves of 2 ink imps from rounds 3 and 5"); the fight's entry gives the warning, the place and how to stop them, as a When and What happens table.

**Only from a rating of 1400.** A fight row rated below 1400 never has reinforcements or summons: every foe is on the board when the fight starts. Below 1400, extra rating is spent on more foes (up to the most on the board at once), big ones, a foe a hero level up, and then hit points and damage. At hero levels 1 and 2, where a hero's hit kills most foes outright, prefer tougher foes to more foes. Rows rated 1400 or more may add waves and summons. So rows at Easy and Normal ratings never have them, and rows at Hard ratings may. At hero levels 1 and 2 the first wave acts from round 3, because fights there are short. (Play tests 15 and 17: at ratings of 900 and 1150 the fights lasted 2 to 5 rounds and waves set for round 5 never arrived, though the sums had counted them.)

**If the board is cleared early.** Waves keep their rounds. But if every foe on the board is beaten while a wave is still to come and has not been stopped, the next wave arrives at once and acts from the next round, so the fight carries on and no wave is ever missed. Any later wave keeps its own round, or comes the same way if the board is cleared again.

**A way to stop them** (optional but good): something on the map the heroes can do, such as topple the shelves they pour from (an action, strength check difficulty 12), bar the door, or fell the one who calls them. Once done, no later wave is warned; a wave already warned still comes. If the heroes never stop them, every wave comes, and a fight can be lost that way. That is fine.

**Summons:** a leader can summon on its own turn as a bonus action, on a fixed timetable (for example rounds 2, 4, 6). The new foe appears next to the leader and acts from the next round. When the leader falls, the summoning stops.

**Clock:** give each setting a start time and a deadline in story terms. Normal has about 3 hours 50 minutes of game time, Hard about 3 hours, and Easy no clock. A fight takes ten minutes; searching an area ten; a proper conversation fifteen.

## 8. Tools for a tougher climax

Use these instead of piling on more foes. Each one changes how the fight plays, so the simulator has to know about it before the fight is sized (section 6):

- **The Lantern's blessing:** the leader gains 20 to 40 temporary hit points that never heal back.
- **Summons** on a timetable (section 7).
- **Terrain:** something heavy to topple (2d6 damage at hero level 3, 3d6 at hero level 5), a narrow door to hold, a ledge to fall from.

The party rating needs no special lineups: the rating pages climb in small steps for any rating (section 6).

## 9. Checking a map

A map is checked in two ways:

1. **The simulator's check** (section 6): heroes down at 600, 1000 and 1450 within about a tenth of the target, for 3 and 4 heroes, and the expected hit points lost in each fight.
2. **Play tests:** AI play tests (and Joe's tests at the table) show whether the setting feels right. Compare the **hit points lost in each fight**, as a share of the party's, with the simulator's figure: it is far steadier than counting heroes down, which one lucky round can swing. If several play tests disagree with the simulator in the same direction, the simulator is playing the heroes differently from real players: fix how it plays and re-size every map, never just one.

**Reading a play test.** For each must-do fight, write down how many rounds it lasted, how much damage the heroes took, how many foes left without being beaten, and the round in which each group of foes first attacked. A must-do fight that is over in 2 rounds, or costs the heroes less than about a tenth of their hit points, was too easy whatever the sums say. Before touching any number, look for the rule that took turns away (the list in section 4): a leader who hid, foes who fled or stood aside, a wave that never came. Fix the rule first and test again. Change the anchors only when a fight that was played as written still misses.

**One change at a time.** Between two play tests of the same map, change either the rating or the design, never both, or the result cannot be read. Test a map at the setting it will mostly be played at: a map tested only on Hard says nothing yet about Normal.

**What has been tested so far (23 December 2026).** The six hero level 1 openings, each played once as step 1.1 and once as 1.2 in six chain tests on Normal with 4 heroes: main fights cost 29% of the party's hit points on average, against the simulator's 37%, because real players kill a sleeping leader at once and the simulator's heroes did not. Older tests: the Library of Lost Things on Hard at hero level 3, and the Giant's Pantry and the Valley Road on the earlier rules.

Each map file's header line says which version of the method it was built on.

## 10. Checklist

- Every route reaches a main fight and the climax; the optional fight is clearly optional, and it guards something worth having.
- Every fight is sized by the simulator for each playable hero level (get missions: hero levels 2, 3 and 4; locate missions: hero levels 3, 4 and 5), for 3 and 4 heroes, its check is within about a tenth of the target, and the rating pages come from that run.
- Every area has its traps (section 3), with a square for each, none on a foe's or hero's starting square.
- An optional beast is on four squares, offers its peaceful ways, and fights until beaten.
- Every opponent has numbers at the hero level, a range, a Move, its abilities with any save difficulty, and a Nature line.
- Every fight has where and when, a token table in placing order, a starting distance, and a rating page for each hero level and for 3 and 4 heroes.
- Reinforcements give a round, a warning and an entry point; summons give a timetable. No row rated below 1400 has either.
- Shooters and casters are placed behind the hand-to-hand foes; no foe hides or waits after round 1.
- No Nature line makes a foe leave because of how its side is doing; the fight ends only when no foe is left.
- The story can remove at most one plain foe, once. Nothing freezes foes or ends the fight early.
- Every hazard and special ability gives its squares, damage, timing and when it is used; every fight's special rules are in one table and each has been checked against the three questions in section 4.
- Each must-do fight at hero levels 1 and 2 has at least one foe that can take two hits.
- Every story item says where it ends up and what the save records.
- Every square named exists on its tile; the clock and exits are set.
- A room with a pit, a chasm or a wall across it says in plain words how to get round it, naming the open squares, and says it never cuts the room in two (unless it is meant to, and then it names the way across).
- A route exists from every foe's start square to every hero's start square: walk each one on the tile and confirm it.
- The loot fits the budget for the map's hero level (section 11), the map states its expected loot, and it names no more kit finds than the mission has.
- No em dashes in any player-facing text; plain words a child can follow.

## 11. Loot

Loot changes how hard the next mission is: gold buys potions, and the supplies part of the scorecard is measured against each map's expected loot. So every map of the same hero level gives about the same. Only hero level 1 has a budget so far; the other hero levels are still to be set.

**Hero level 1 budget (opening missions).** New on 10 December 2026 and not yet play-tested. For scale: a hero level 1 hero starts with 8 to 15 gold, and a healing potion costs 20 to buy.

| What | Budget | Notes |
|---|---|---|
| Win reward | 20 gold for each hero | Partial win 10 each. Lose nothing. |
| Coins placed | 10 gold for each hero (30 for 3 heroes, 40 for 4) | In three or four places. A purse taken from a beaten foe counts. A typical party finds about two thirds. |
| One-use cards placed | 4 or 5 printed cards, about 90 in shop price together | No single card with a shop price over 30. So no Greater healing, Potion of fire breath, Scroll of Revival or Mending salve at hero level 1. |
| Kit finds | 2 a mission | Picked before the mission (campaign page, Kit finds) and placed by Lantern. Anything the map names counts as one of the 2. A map's own find at hero level 1 has a shop price of 60 to 80 and gives no lasting bonus to armour class, to hit, damage or saves. |

**Expected loot** is what a typical party brings home, not everything on the map: nobody finds it all. State it in the map file: the win reward for the whole party, plus two thirds of the coins placed, plus one third of the shop price of the one-use cards placed (a found card counts at half its shop price in the scorecard). Kit finds are not counted. At hero level 1 that is about 110 for 3 heroes (60 + 20 + 30) and about 137 for 4 (80 + 27 + 30). Where the number of heroes changes the coins, give the expected loot for 3 and for 4.

**Values.** A card's value is what the trader pays: a quarter of the shop price, rounded up. Buying costs the shop price. Values are on the kit page; a map's full loot table, with values, goes in Part 4.

**Kit finds.** Lantern picks each mission's kit finds at the base before that mission and keeps them in the save: 2 a mission, and 3 at hero level 3 (the table on the campaign page). Lantern also chooses where they are, by the rules on the campaign page (`campaign.md`, Kit finds, Where they go): obvious loot, guarded by a must-do fight, on the tile, in a furnishing, or hidden behind a check, no two in the same kind of place. **Most maps need say nothing about them.**

A map file may name a spot or an item where the story wants one:

- **A named spot:** give the tier and the place, "a fine kit find in the chest behind the leader". Lantern puts the step's pick of that tier there.
- **A find of its own:** a named item with its place and what it does, such as the Mirror of true faces behind the portrait. Give it its own section, The map's own kit find, with its value.

Each one named uses up one of the mission's kit finds, so never name more than the mission has, and never name a tier the hero level does not have (the table on the campaign page). A named find may sit behind the optional fight: that is what the fight is for. A party that skips it goes without, and that is fine. Parties are allowed to do well or badly, and the party rating catches up over time.

**Where it goes.** Spread the finds across the areas so that a party that skips one area still finds most of it. List every find in the Loot table with its area and value.


**Moments for the "pays off later" picks.** Make sure each map has occasional moments where the picks from the heroes' Later pools can matter: a written clue in an old script, a climb or swim, a trap, a locked door, a beast, a potion of unknown use. (Moved here from the hero creation page, where Lantern did not need it.)
