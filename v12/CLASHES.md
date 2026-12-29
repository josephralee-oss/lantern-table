# v12: decisions made without Joe, for him to overturn

Each was decided so the work could go on. "Was" is what the level1 files said.

## New things in the rules

| # | Decision | Was | Why |
|---|---|---|---|
| 1 | **STATE line.** Every fight reply ends with one unspoken line: round, who is next, each foe's square and hit points | Foe hit points lived only in Lantern's thinking | The thinking logs showed Lantern rebuilding these facts on every reply. Joe earlier ruled out a separate call to record them; this is not a separate call |
| 2 | **Tips by counter.** One ordered list of 14. Lantern remembers the last tip given. Three times round, then no more | Vital and other tips alternated; a tip retired after being used twice, given three times, or known | Choosing the tip was about 10% of thinking, mostly tallying |
| 3 | **The route** is the last section of `lantern.md`, and also `route.md` for the app to place last | Not in the rules | 25% to 39% less thinking and no real mistakes in 15 fight-start replies |
| 4 | **Card rulings table** (Hunter's Mark moving for free, Shield, Healing Word, scrolls, potions, thrown weapons) | Scattered or absent | Lantern re-derived Hunter's Mark in six of six logged replies |
| 5 | **Dice already rolled stand** | Implied | One reply in five re-rolled a hit that had been rolled before a Shield question |

## Rulings Joe had not given

| # | Decision | Was |
|---|---|---|
| 6 | Shield's new armour class is used but never said aloud | "Work the new number out once, say it" against "never say an armour class" |
| 7 | On Hard, only difficulties Lantern sets itself are 2 higher. Trap and hidden-find numbers stay as given | Setup table: "all DCs 2 higher" on Hard. Traps: "on Easy every one is 2 lower", nothing for Hard |
| 8 | A "To find" place is found by searching, with no roll, unless the map gives a difficulty | Not stated (approved by Joe for the DM 11 draft, never merged) |
| 9 | No reaction question when it cannot change the result | Not stated (approved for DM 11, never merged) |
| 10 | Fights are built only from the rating page. The Easy, Normal and Hard tables in each rated map moved to the map's Part 4, author notes | Fallback to the tables when a save had no party rating or 1 or 2 heroes |
| 11 | The Challenge play page no longer gives "two extra options for a coin on Easy" or an extra Fate token to a hero playing alone | Clashed with rulings 1 and 13 |
| 12 | A Fate token tip is only given to a hero with a coin left; the spells tip only to casters | Same intent, now marked on the list |

## How files are found and laid out

| # | Decision | Was |
|---|---|---|
| 13 | Pages are named by file name, under one base address given in `stage-setup.md` | Every address written out in full; "never build an address" |
| 14 | Each hero's creation page and level-up picks page are one file, `heroes/<hero>.md`, in two parts | Two files a hero |
| 15 | The two camp pages are sections 2 and 3 of `stage-base.md` | Two files |
| 16 | The setup HTML is its own page, `stage-setup-widgets.md`, used only where there is a widget tool | Appendices of the DM file, carried all through setup |
| 17 | The tile, feature, token and injury look-ups are in `kit-10.md` | In the DM file |
| 18 | The campaign pool has no "Built on" column, and the campaign page no longer repeats what the save records | Author's notes in Lantern's page; the save described in two places |
| 19 | Map files are in four parts: before play, in play, the ending, author notes | One run of sections; the app cut by a list of headings |
| 20 | Rating pages are copied as they are | The simulator writes them, so their layout is not mine to change |

## Not decided: needs Joe

- **The step raise** (party rating plus a per-step number, dev guide section 5): planned but not in the rules. Left out.
- **Dropping old thinking.** With the STATE line in place this could be tested safely. It was the single biggest saving ever measured (about 73 cents a game) and was ruled out only because foe hit points were lost.
- **Tips given by the app.** If the app adds the tip, Lantern never thinks about it. The rules allow for this (a line in Tips) but do not assume it.
- **Clockwork Informant and the Siege** are marked Draft in the pool. The Siege has no rating page, so its difficulty tables stay in play.

## Found on the second pass

| # | File | What | Decided |
|---|---|---|---|
| 21 | `lantern.md`, Laying an area | Each "say Lantern, continue" is a whole paid call. In Rob's family game 36 replies only answered "continue" | In an app game whose note says it handles pauses, Lantern writes all the steps in one reply with `[PAUSE]` lines between them, and the app waits for the table. Without that note, one step a reply as before. The marker's exact form is for the other chat to confirm |
| 22 | `lantern.md`, Searching and finds | The rules for choosing where kit finds go (kinds of place, mixing) were carried on every reply but are only used when the mission is chosen | Moved to `stage-base.md`. What happens when a find is found, or missed, stays in `lantern.md` |
| 23 | `lantern.md`, Starting a fight | "Note every foe's numbers", "note the two strongest", "note the timetable" had no place to be noted | They go in the first STATE line |
| 24 | `lantern.md`, Fights | "Status line" (spoken, each round) and "STATE line" (unspoken) were too alike | The spoken one is now "the round call" |
| 25 | `lantern.md`, Starting a fight | Tokens at a fight's start: the old rules' two-step find list (find, wait, place) was written for laying areas, and test replies placed fight tokens in one go | At a fight's start, name each token and its square in the same reply, with no wait |
| 26 | `kit-10.md` deck against the hero creation tier pools | Alchemist's fire was described two ways: "1d4 fire now, and 1d4 more each turn until it or a creature beside it puts it out" and "1d4 fire at the start of each turn until it spends an action" | The fuller wording (damage at once as well) is in the kit page. The tier pool entry in `stage-heroes.md` should point to the kit page; to be fixed in R4 |
| 27 | `kit-10.md` deck | Card 2, Dagger: "two copies" in the list, "printed three times" two lines later | Three, as the later sentence explains (every hero who starts with one has their own) |
| 28 | `kit-10.md` | Cards 17 to 31 had no effects on the page carried in play: it said "effects are in the tier pools", which is a page only loaded for hero creation. An earlier thinking log showed Lantern unable to say what a Smoke pellet does | Every printed card now has its effect and value in one table on the kit page |
| 29 | `kit-10.md` | Rules for an older 9d kit (no printed values, four heroes only) | Removed: only kit 10 is offered at setup. The note about older printed character cards is kept, since some are in use |
| 30 | `maps/goblin-market.md` against `kit-10.md` | The map gives its Cloak of Elvenkind a value of 18; the kit page's list says 20. The same for the Spectacles on The Dragon's Tax Bill (18, not on the kit list) | Not a conflict: the kit page says a map's own value wins. Left as they are |
| 31 | Every map | A paragraph on Ranged foes, a paragraph explaining To hit, Saves and Damage, and "attacks the nearest hero every turn" in every Nature line all restate rules in `lantern.md` | Removed from maps as each is rewritten; listed in each map's Part 4 |
| 32 | `lantern.md`, Exploring | Nothing told Lantern which part of a map file to look at for a given moment, so it had every reason to re-read and re-weigh the whole map each turn (Joe's question, 29 December: is there a 'how to process this' for the map and other pages?) | A table, "Which part of the map file to use, and when", in `lantern.md`. Map entries are being laid out to match: rows labelled Trap, Way on, To find, Nothing; fight rules labelled Each round and After the fight |
| 33 | `maps/library-lost-things.md`, F2 | When Brother Ashe falls: the swarm's Nature and the fight's rule say the swarms fight on; the summoning paragraph said every swarm falters for one round "(see their Nature)", which says no such thing | The swarms fight on, with no falter. Two statements against one, and it is the simpler rule |
| 34 | `maps/library-lost-things.md`, kit find | The blank card example for the grey boots said "Unknown silver ring" (copied from another map) | "Unknown grey boots" |
| 35 | `lantern.md`, Starting a fight; every map's Part 4 | A new game has no save, so no party rating: the starting rating was only on `stage-ending.md`. Lantern fell back to the maps' old difficulty tables and ran the first fight one row too hard (smoke test, replies 31 to 55) | Starting ratings (500, 900, 1450) stated in Starting a fight. The old tables in Part 4 retitled "author record only: never used in play", and Part 4 opens by saying Lantern never uses it |
| 36 | `lantern.md`, Going down | Nothing said what happens to a hero still on death saves when the fight ends; Lantern invented a question | A friend steadies them at once, no roll, no time: stable, up on 1, no injury |
| 37 | `lantern.md`, Searching and finds | A map find can be a printed card a hero already took at creation (one copy in the kit) | The finder writes the card's number and name on a blank card; it works as the printed card |
| 38 | `lantern.md`, Starting a fight | "A big one does 1 more damage" against rating rows that already give a big foe's damage, and a foe merely named "big thug" | The row's numbers are used as given; the plus 1 applies only if the row gives a big foe no damage of its own; a name with "big" in it changes nothing |
| 39 | `lantern.md`, `stage-base.md`, `campaign.md` | Where kit finds go was on `stage-base.md`, which a new game never loads | Moved to `campaign.md`, Kit finds, Where they go; both other pages point there |
| 40 | `lantern.md`, Laying an area | "Name every token to fetch" made Lantern ask for hidden foes' tokens before an ambush | Tokens of hidden foes are asked for only when they appear |
| 41 | `stage-heroes.md` | Two lines disagreed on when the roll is asked for after the loadout | With a choice: after the answer. With no choice: in the same reply |
| 42 | `stage-setup.md` | The plain-text setup sheet needed one paragraph from the widgets page, so a text game fetched 24,600 characters for it | The paragraph is now in `stage-setup.md` |
| 43 | `maps/giants-pantry.md`, A4 | The skill was called "Handle Animal" here and "Animal Handling" on every other page (one word per thing) | "Animal Handling" |
| 44 | `maps/siege-lantern-tavern.md` | The watchtower roof was Seal B1, C1, D1 in one place, "Seal A1 to C1" in another, and Pell stood on Seal A1. The printed tile has raised floor on B1, C1, D1 and a fence on A1 | The roof is Seal B1, C1, D1. Pell stands on Seal B1, the west end |
| 45 | `maps/siege-lantern-tavern.md` | "The Smother pours over the wall without stopping" against "not over the Tavern wall: it comes in through a gate" | Through a gate only: it is the bold statement, and the barricade rule depends on it |
| 46 | `maps/siege-lantern-tavern.md` | Ash-Captain Varn was "her" in the text and "he" in the loot table | "she" |
| 47 | `maps/siege-lantern-tavern.md` | The scripted first two rounds of the final wave quote Normal's numbers only (100 of 120, crush 40, drink 20) | Kept, with a line saying to use the setting's own hit points and crush on Easy and Hard |
| 48 | `maps/aside/brambleford-well.md` | Fight tables still had rows for 1 and 2 heroes | Removed (ruling 13: parties are 3 or 4 heroes). The old rows are kept in the map's author notes |
| 49 | The four maps in `maps/aside/` | Each blank-card example said "Unknown silver ring" whatever the item was | Each now names its own item |
| 50 | Map headers | Talking Map Shop said "Level 3 (levels 4 and 5 to follow)" and Mole King's Mine "Levels 2 and 3 (level 4 to follow)", but each has a rating page for hero level 4 with 4 heroes. Headers also said bare "Level" | Headers now say "Hero level" and match the rating pages that exist |
| 51 | Every map, Mission information | The same paragraph of rules (10 gold each, at most three of four, whose voice) was copied into all 18 maps, in three wordings, and is also on `stage-base.md` | One line in each map pointing to `stage-base.md`, which keeps the rule |
| 52 | `stage-heroes.md` against `kit-10.md` | The tier pools repeated the effect of 16 cards, in wording that differed from the kit page (Alchemist's fire above all: clash 26) | The pools now give card number and name only. The kit page is the one home for what a card does, and Lantern reads the effect from there when offering it |
| 53 | `stage-heroes.md` | "Lantern, defaults" was explained twice in different words; the kit-finds rule was repeated from the campaign page; a note for map authors sat among Lantern's steps | One table for the two commands; a pointer to `campaign.md`, Kit finds; the author note moved to `author/map-guide.md` |
| 54 | `stage-levelup.md` | Every class feature that is only spell cards was listed twice (in the hero's summary line and again in the feature list); the pool roll rule and the defaults commands were copied from `stage-heroes.md`; a stray second page header sat in the middle | Spell cards appear once, in each hero's table; the pool roll and defaults point to `stage-heroes.md`, which is always loaded with this page; the stray header is gone |
| 55 | `heroes/*.md`, Part 2 | Level-up picks pointed at other heroes' pages ("As for Pip", "As for Hilda", "As for Brannoc", "As for Sereth"), but Lantern is told never to use the page of a hero who is not in the game. Sereth and Corin had **no** full entry for Extra slot at all; Tamsin and Corin had some picks twice (a pointer and a full entry) | Every hero page now carries every one of its 15 level-up picks in full, in pool order with the entry number. No page points to another hero |
| 56 | `heroes/pip.md` against `stage-heroes.md` | Two different picks are both called Undead bane: the creation pick (plus 1d4 damage against undead) and Pip's level-up pick 14 (Turn Undead difficulty plus 2). The rule "skip any they already have" would wrongly skip the second | Kept both, as they are printed that way. Pip's entry 14 now says it is a different pick and is never skipped for that reason. For Joe: rename one of them? |
| 57 | `campaign.md`, Mission pool against the maps' App blocks | Three missions had two different "in a few words" lines: Goblin Market, The Wake at Crowfoot Inn and the Siege. The app shows the map's; Lantern says the pool's in the handback | The pool now uses the map's wording, and so does the handback example |
| 58 | The three campaign tables against `maps/siege-lantern-tavern.md` | A full win at 2.4 said "a captured acolyte reveals where shard 4 is"; on the map the win is three leashed shard-hounds, which lead the party to shard 4 | The tables now say the leashed shard-hounds lead the party to shard 4 |
| 59 | Hero levels and the shards | The same paragraph (which shard gives which hero level) was in `campaign.md`, all three campaign tables and `stage-levelup.md` | Kept in `campaign.md` and `stage-levelup.md` (the two pages that act on it); the three tables point to `campaign.md` |
| 60 | Every page | "Difficulty" means two things: Easy, Normal or Hard, and the number to roll for a check | `lantern.md`, Words, now defines **setting** as Easy, Normal or Hard, and the rewritten pages use it. The save's field is still called Difficulty, because the app reads it. For R9: use "setting" on the pages not yet rewritten |
| 61 | `campaign.md`, Kit finds | The pointer for recording kit finds in the save was to `stage-heroes.md`, which says nothing about the save | Points to `stage-ending.md`, the save |
| 62 | `stage-base.md`, Missions with no map yet | It said to follow "every rule in this section", where `campaign.md` says to follow `author/map-guide.md`. It also pointed to "C6 costs" (an old section number) and to a Ready map's "Fights tables", which are now rating pages | Follows `author/map-guide.md`, keeps the short summary as a table, and points to `lantern.md`, Time, and to the rating page |
| 63 | `stage-ending.md` | The order of work was not stated: the scorecard must be done before the speech (the save is part 8 of it), but its section came after. The handback pointer led to `lantern.md` | A five-step "The ending, in order" at the top; the handback pointer goes to `campaign.md`, Handback |
| 64 | `stage-setup.md`, the way-of-playing table | It still said fights come from "the Easy column of each map file's Fights" and the like, and "all DCs 2 lower". Fights now come from the party rating and the rating page | The table gives each setting's starting party rating (500, 900, 1450) and says "every difficulty you set is 2 lower" or higher. A difficulty a map prints for a setting is used as printed |
| 65 | `stage-setup.md` against `stage-base.md` | For an existing game the setup page said the next mission "is named (Easy) or chosen (Normal and Hard)"; the base page and the Easy table say Adventure mode also gets a choice of three | "Chosen during play, at the base" for every setting |
| 66 | `stage-setup-widgets.md` | Three stale pointers in the prose: "6e or 6f", "`lantern.md`, Rolls, B2", and starting cards "from `stage-heroes.md`" | Fixed. No code was changed. Its 24 tile grids were checked by script against the kit page: all match |
| 67 | `author/map-guide.md` against the maps | The guide told authors to copy the Ranged and Pack hunter rule lines into each map, and to end every Nature line with "It attacks the nearest hero every turn". Its own section 2 says say each thing once, and the maps no longer do either | The guide now says: mark the foe and stop; never write the nearest-hero rule in a Nature line, only what differs |
| 68 | `author/map-guide.md` | It still gave limits for 1 and 2 heroes, described fight tables inside the map, a "Special rules" list, a Loot table in Part 2 and a "Built on" column that no longer exists | Brought into line with ruling 13 and with the layout every map now has. Section 2 rewritten with a table of the shapes each section takes |
| 69 | `author/map-guide.md` against `stage-ending.md` | The simulator's targets are party ratings 600, 1000 and 1450 (Easy, Normal, Hard). The party rating starts at 500, 900 and 1450 and settles at 700, 1100 and 1450 | Left as it is: the targets sit between the starting and settled ratings on Easy and Normal, which looks intended. For Joe to confirm |
| 70 | Rating pages | Each is 9,000 to 35,000 characters, carried on every reply, though a mission only ever uses one row a fight (the party rating does not change during a mission). Lantern also re-read the table at each fight start | `lantern.md` now tells Lantern to find the three rows once, as the mission opens, and note them. Cutting the page down to those rows is for the app: handed over in `MOVED.md`. The pages themselves are the simulator's output and were not changed |
| 71 | `heroes/pip.md`, `stage-levelup.md` | Two different picks were both called Undead bane (clash 56): the hero creation pick adds 1d4 damage against undead; Pip's level-up pick 14 raises his Turn Undead difficulty by 2 | Joe, 29 December: rename one so they do not match. Pip's level-up pick is now **Stern turning**, with the same effect. The creation pick keeps the name Undead bane. The note on Pip's page is gone, as it is no longer needed |

## Found by flow test 2 (29 December, `test/smoke-report-2.md`)

| No. | Where | The fault | Decided |
|---|---|---|---|
| 72 | `maps/dragons-tax-bill.md` A3; `lantern.md`, Laying an area | SERIOUS in run 2. Pennick had told the party about the smoke vent, but Lantern still offered a ten-minute search for it and laid no Shaft token | The map row now says what to do in each case. New general row "What the party already knows": anything someone has told or shown the party is laid and offered, never searched for |
| 73 | `lantern.md`, Closing a mission and Options | "Finish the adventure" was offered on every turn of the last fight, once the receipt was in hand. No page said what taking it mid-fight does | Never in a fight. The fight is played out first; option A appears on the first turn after it |
| 74 | `lantern.md`, People, against Morale | Options named results the foe's Nature line barred ("tell him to surrender"). Nothing said what a passed check on a foe does in a fight | In a fight it takes the action and a pass makes the foe falter, nothing more unless its Nature line or the fight's entry allows it. Never word an option as a barred result |
| 75 | `lantern.md`, Dropped cards | A thrown dagger nobody went back for was handed back free at the ending. Not in the rules | When a fight ends, every dropped card in the area comes back free. One dropped where the party cannot return is a lost card |
| 76 | `lantern.md`, Sleep | A sleeping thug was tied up with no check and counted as beaten. No rule | **Joe, 29 December: no.** Far too strong for Sleep, never done before, and it would break the simulator's sizing. A sleeping foe cannot be tied up, disarmed or carried off: trying wakes it. (My first fix allowed it; that was withdrawn the same morning) |
| 77 | `stage-ending.md` against `kit-10.md` and `stage-base.md` | The scorecard needs the shop price of one-use cards. The ending page said they were on the kit page; they were only on the base page, which a mission does not hold. Lantern fetched the base page at the ending | The buying prices of the 18 one-use cards are now a Price column on the kit page, their one home. The base page points there. No extra page at the ending |
| 78 | `stage-setup.md`, Question 1 against its pages table | A pasted save sent Lantern to `stage-ending.md`, so every existing game carried the ending page from its first reply | The pointer is gone: the save names its own fields |
| 79 | `stage-ending.md`, field 13 | The save kept only each pick's card line ("Rally. Once a fight, bonus action, friend within 6 squares"). What the pick does is on pages a later chat never loads | Field 13 now saves each pick as name, card line and what it does in a few words. A pick that only changes a number is marked "in Numbers" |
| 80 | `lantern.md`, What players can say against Traps | "Lantern, check for traps" as a command keeps the turn; as a lettered option it ended the turn and moved the hero | One rule: from where the hero stands, no move, and the hero keeps their turn, however it was asked for |
| 81 | `lantern.md`, Ask and Traps | "You need 9 or more" was said for a check for traps, so a failed roll told the table it had failed | A check for traps asks only for the roll. Fail and nothing-there get the same sentence |
| 82 | `lantern.md`, Time against Options | Travel options carried no time, and the rules' own example had none | The example now has one, and a travel option names the map's time |
| 83 | `lantern.md`, Time | A To find search cost 10 minutes and any other search 5, so the price showed which places were empty | Every search costs 10 |
| 84 | `lantern.md`, Laying an area against Searching | A Special token was put on a To find place, marking it as worth searching | Never on a To find place, a hidden find or a trap |
| 85 | `lantern.md`, Laying an area | The map gives no hero squares for some areas and none for Biter. Lantern chose | Rule added: with no squares given, heroes go side by side at the way in they came by; a person or animal with no square stands where its entry puts it. The maps were not given new squares (layout and wording only) |
| 86 | `lantern.md`, Card rules | Caltrops refused on a pit or an occupied square; card 21 does not say | Only on an empty floor square. The card's own text is unchanged |
| 87 | `lantern.md`, Starting a fight | No rule for a tie in initiative, or for what a foe adds to its roll | Hero before foe, heroes in hero order, foes in token order. Foes roll a plain d20 |
| 88 | `lantern.md`, Card rules | A handaxe thrown with both hands full | Allowed: nothing held is put away or dropped |
| 89 | `lantern.md`, Companions | No rule for companions' tokens in a fight | They never attack and are never attacked. Anyone may pass through their square, nobody ends on it |
| 90 | `stage-heroes.md`, Two commands for picks | "Defaults for everyone" said at the loadout question | It covers the loadout too: the first one listed |
| 91 | `lantern.md`, Time | Nothing said when talk becomes "a proper conversation" (15 minutes) | 15 when talking to a named person is the option chosen. Talk that follows from another action is free |
| 92 | `stage-base.md`, sections 1 and 4 | No "say Lantern, continue" after the trade | "Lantern, we're done" is the pause for step 4 |
| 93 | `stage-setup.md`, Question 1 | The table's first message already said it was carrying on from a save; Lantern skipped the question | Allowed and written down |
| 94 | `stage-ending.md`, field 16; `lantern.md`, Tips | Tips began again at tip 1 in the new chat | The save now holds the last tip number and the times through the list |
| 95 | `maps/wake-at-crowfoot.md`, Start against A1 | Pell "holding the torn will" on Raven A2, and the will on the coffin lid | The will is on the coffin lid (A1 and its To find row agree). The words are gone from Start |
| 96 | `campaign.md`, Kit finds, against `kit-10.md` | Cloak of Elvenkind: the campaign page left out "Foes have disadvantage to spot you" | Added, to match the kit page |
| 97 | Smaller points from run 2 | The clock drifted five minutes from rounding; the table was asked to clear areas nobody had called full; the pages table and the route disagreed on when the hero pages and rating page are fetched | Round only what is said, never the record. "Never ask the table to clear an area when a new one is laid." The pages table now says hero pages before the setup sheet and the rating page straight after the map file |

## Found by flow test 3 (29 December, `test/smoke-report-3.md`)

No serious fault. 20 of the 26 fixes from test 2 confirmed in play.

| No. | Where | The fault | Decided |
|---|---|---|---|
| 98 | `lantern.md`, ending the fight | No page said what a foe at 0 hit points is. Lantern invented a knockout attack that lengthened a fight by two rounds, then refused a request to tie the man up | A foe at 0 is beaten by any attack and its token comes off; dead or out cold is story only. After the fight a beaten person is bound with no option, roll or time, and can be questioned if the map lets it talk. (A sleeping foe still cannot be tied up: clash 76) |
| 99 | `lantern.md`, Traps | A trap on a ladder whose square is on a tile not yet laid could never be found from above | A check within 4 squares of a ladder, shaft, stairs or trapdoor covers its whole length |
| 100 | `lantern.md`, Tips; `stage-ending.md`, field 16 | The count of times through the tips was lost: tips ran a fourth round and the save had the wrong count | Two numbers kept together in the record ("tips: last 9, round 2") and saved as that line |
| 101 | `lantern.md`, Time | Unclear whether a travel option's time includes the ten minutes for the new area | It does. Any other way into a new area says its ten minutes in the option |
| 102 | `lantern.md`, Ask | A roll sent with the choice, before Lantern asked | It stands as the d20. If a second d20 is needed, ask for it. The table never decides advantage for itself |
| 103 | `lantern.md`, Card rules; `stage-ending.md`, field 13 | Bardic Inspiration was run as a choice after the roll; the Ask rule folds it in before. The saved line lost its ten-minute limit | Used before the d20, folded in, then spent whatever the die shows. The save keeps any limit of time or uses |
| 104 | `lantern.md`, People | No difficulty for talking at a foe | The find number for the hero level, unless the map gives one |
| 105 | `lantern.md`, Starting a fight | What a hero adds to initiative | A plain d20, plus or minus only what a trait or injury names |
| 106 | `lantern.md`, Closing a mission | Only one map has a "The goal is met" line | Fallback rule: with no such line, the goal is met when the Win or Partial exit's condition comes true. The maps were not given new lines |
| 107 | `lantern.md`, A foe's turn | A foe moved between its two attacks. Heroes cannot | A foe moves, then attacks. A second attack goes to another hero already in reach, or is lost. FOR JOE AND THE SIMULATOR: check this matches how the simulator plays two-attack foes |
| 108 | `lantern.md`, People and Options | A named person told the party something not in her To find row; options named people nobody had mentioned | A person tells what their entry gives and plain local facts, never what the map keeps for a search. An option names only what the party has seen or heard of |
| 109 | `stage-base.md`, Specials | A special on sale was the chosen map's own kit find | The maps' own finds are listed on the base page as never to be offered |
| 110 | `stage-base.md`, Trade | "How much is it?" closed the sale | A price question gets only the price |
| 111 | `maps/goblin-market.md`, Start | "One starting card from each hero": a later chat cannot tell which cards were starting cards | "One carried card". The limits that follow are unchanged |
| 112 | Four maps' Clock against `lantern.md`, Time | Goblin Market, Duck Pond, Wedding Cake and the Wake still said "Searching a red herring takes five", undoing clash 83 | Sentence deleted from all four, in both map versions |
| 113 | `stage-base.md`, step 5, against the wake word rule | "Tell me which one, by letter": the table said "A" and was rightly ignored | "Say Lantern, and the letter" |
| 114 | `lantern.md`, Dark places | Corin's hero page says he sees in the dark; the rule named only Hilda and Sereth | Corin added |
| 115 | `stage-setup.md`, pages table | Map file fetched early when information is bought; rating page fetched later than "straight after" | Table now allows both: sooner for bought information, and the rating page any time before the opening |
| 116 | `stage-ending.md`, The party rating | Two rounding ties in the scorecard gave ratings of 960, 964 or 969 | Nearer step, higher when halfway; rating worked exactly and rounded once, halves up |
| 117 | Small wording | The round call read like initiative; "where is everyone" named no foes; unclear who goes first after a fight | Round call says "Hit points:"; foes listed in a fight; next turn is the hero after the one who acted last |
| 118 | NOT CHANGED, for Joe | Thornwick Mill: Rubble and Player 3 both on Heron D2; Crake described as seen from the green though the hedge rule hides Lynx B1. Goblin Market: long grass "gives partial cover" (the rules know half and three-quarters only). Cloak of Elvenkind value 18 on its map, 20 on the kit page | Squares and cover feed the simulator, so left alone and listed for Joe. The cloak is not a clash: the kit page says a map's own value wins |

## From the simulator check (29 December, midday)

| No. | Where | The fault | Decided |
|---|---|---|---|
| 119 | `lantern.md`, Starting a fight | v12 had every foe roll its own initiative. The simulator (and Lantern in the play tests it was matched to) uses one roll for the leader and one shared by all the other foes | v12 now says so. Fewer rolls too. Left as it is: heroes roll a plain d20 in v12; the simulator gives them +1 to +3. Small, and ties going to heroes roughly offsets it |
| 120 | The step raise | I told Joe the step raise should go into the rules. Wrong: the newest decision (27 December, late, `dev/sim/steptest/RESULTS.md`) is one page per map and step, with that map's own measured raise built into the page. All 13 pages for hero levels 2 to 4 (4 heroes) are built that way | No step raise rule in v12. New maps are sized the same way: for the step they are played at, with their own measured raise built in. Not covered: steps 1.1 and 1.2 (+20 and +40 on Normal) are applied nowhere; small, left for Joe |
| 121 | `lantern.md`, Moving | Foes passed through each other (a ruling of 28 December, in the old rules file and the simulator's default). The 13 pages for hero levels 2 to 4 were sized before it, with foes blocking each other, and play much harder with it (Map Shop 2.35 heroes down against a target of 1.5) | **Joe, 29 December, 12:22: foes do not pass.** A foe is blocked by other foes. So the pages as sized are right and no re-size is needed for this. The simulator must be run with `OPT foeblock` (its old rule), which is not its default on level1 |
| 122 | `lantern.md`, Moving | Clash 121 made foes block each other | **Joe, 29 December, 13:35: reversed. Foes pass through each other again,** as the rule of 28 December and as heroes do. His reasons: blocking adds little to play and a lot of complexity, it moves away from the base rules, and its effect swings too widely from room to room to allow for (measured the same day: a quarter of a hero down a mission in the Pantry, most of a hero in the Map Shop). Consequences: the simulator's default is passing again; the two new maps are being re-sized; the 13 pages for hero levels 2 to 4 were sized with blocking and are now too hard, so they need the re-size |
