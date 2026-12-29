# v12 smoke report 2: links and a whole first mission (29 December 2026)

Tested: branch rewrite-full at 165b8f5, folder v12. The branch did not move during the run. Part A by script (`test/linkcheck.py`, kept for the next run). Part B and Part C by pairs of AI agents: a Lantern on Sonnet at low effort and a table of four players, text only, no paid calls. Whole transcripts: `run2-transcript-b.md` and `run2-transcript-c.md`.

How the test was run, where it differs from a real chat:

- Lantern's brief was `lantern.md` word for word, read from a copy of the file, plus the one line about having no widget tool and asking the test runner for pages. Three sentences of test plumbing were added (reply only with what Lantern would say; pages arrive as files; open no other file).
- Each page was handed over as a copy of the branch file, only when Lantern asked for it by name. The shell could fetch the raw addresses, and 15 pages were compared with the clone: all the same. Lantern was given the clone's copies.
- The Lantern agent had a shell, so it rolled its own dice by code. All 16 DICE lines match real commands that were run. The table rolled 24 real d20s in 18 commands and reported every one honestly (two natural 20s were real).
- After the games, four more agents checked every reply against the pages. I checked their main findings against the files myself before listing them.

## 1. Result

The game worked as expected, from the first question to the save, and then through the whole base visit in a new chat. Part B finished The Dragon's Tax Bill in 102 Lantern replies: setup, hero creation, four areas, both fights, the ending speech and the save, with no failed fetch and no stuck point. Part C took 24 replies from the pasted save to the first turn prompt of The Wake at Crowfoot Inn. The serious fault of the first report is fixed: both fights used the row at or below 900, with the extra hit points worked out correctly, and no sum in either game was wrong. What is left is one map line that Lantern did not act on, a handful of rule gaps, and small clashes between pages.

## 2. Part A: link failures

78 game pages checked. All 364 backticked file names exist, bar the two below. 154 heading pointers: 130 resolve exactly, 24 only as a shortened name, none fail. All 18 maps have the four PART headings in order. Every rating page named exists, and every map on the campaign pages exists. No "DM file", "A21", "C6", "section 4g", "Appendix" or /main/ address is left anywhere on the game pages.

| File | Line | What is wrong |
|---|---|---|
| `author/map-guide.md` | 162, 166 | Names `dev/GUIDE.md`, which is not under v12. The line now says so ("outside v12"), so this is known |
| All 18 maps (the 4 in `maps/aside` included) | 19 to 28 | Pointer "`stage-base.md`, Trade". The heading is "4. Trade (step 4)". It resolves only as a shortened name |
| `stage-base.md`, `stage-heroes.md` | 16, 76; 20 | Pointer "`stage-setup.md`, Step 3". It lands on the bold run-in "Step 3: the story." It resolves only as a shortened name |
| `stage-ending.md` | 8; 10, 27 | Pointers "`campaign.md`, Next adventures" and "`campaign.md`, Handback". The headings are "Next adventures (for the save)" and "Handback (games played through the app)". Shortened names |
| `maps/siege-lantern-tavern.md`, and the 4 maps in `maps/aside` | | Name no rating page. Each page says so itself, and the four set-aside maps are never offered, so these are known gaps, not broken links |

The leftovers of the first report are gone: the two old section numbers in `author/map-guide.md`, "A21" in `stage-setup.md`, the stray second header in `stage-heroes.md`, the square brackets in the map guide, and the inexact "What players can say" pointer.

## 3. Problems in play

B is the first mission, C is the next chat. Marks: Serious, Rule gap, Clash, Minor.

| Reply | What happened | File and heading most likely at fault | Suggested fix | Mark |
|---|---|---|---|---|
| B66 to B69 | The smoke vent was hidden again after it had been given away. Farmer Pennick told the party about it at B57 ("there's a smoke vent high above the cave"). The map says the vent is "found by a search here or pointed out by Farmer Pennick". Lantern still offered "B. Look for the smoke vent, ten minutes" on four turns, and laid no Shaft token at B65. Nobody chose it, so nothing was lost here. A table that did would pay ten minutes for a thing it already knew | `maps/dragons-tax-bill.md`, A3, Way on. The condition is in the middle of a long row, and nothing at "Laying an area" tells Lantern to check what the party already knows | In the A3 entry: "If Pennick told them, lay Shaft 1 down on Badger E1 when the area is laid, and offer the climb, not a search" | Serious (the only script not followed) |
| B82 to B101 | "A. Take the receipt to the guards, finishing the adventure" was offered from round 1 of the Corvin fight, with Corvin on 18 of 18 and both thugs up, and on every turn after. That is what the pages say: the map's Clock ("From then on option A is always...") and `lantern.md`, Closing a mission. But nothing says what happens if a player takes it in the middle of a fight. It clashes with "In a fight, every lettered option uses the hero's action", with "The fight ends when no foe is left", and with the win exit, where Corvin is arrested. It also uses up one of the four options on every fight turn | `lantern.md`, Closing a mission and Options; the map's Clock | Add: "In a fight, the finish option waits until the fight is over" | Clash |
| B48, B51 (and B41, B50) | Talk in a fight had no fixed result, so Lantern made one up. It offered "E. Tell him to surrender and name his paymaster" (B48, the table's own idea, after a Fate token) and "C. Order him to drop the cudgel" (B51). The thug's Nature line and the fight's rule ("Talking does not stop them") bar surrender, and he did not surrender. But on a passed roll at B50 Lantern had him name Corvin while still standing (his Nature line keeps that for when he is caught) and falter for a turn. Its STATE line at B52 says "success makes him falter again, no surrender". B41 offered a scare ("D. Roar at the big thug to scare him"), not taken. An offer that fails is fair play. The gap is that nothing says what a pass buys, so a different Lantern could give more, up to ending the fight | `lantern.md`, People, opponents and companions ("Talking to a foe ... is a check"); Sleep, and ending the fight | See section 7: talk in a fight does only what the map's fight entry says, and a foe leaves the board only in the ways the rules and the map name | Rule gap |
| B102 | "Brannoc, take back your dagger. Turn card 2 upright, and put Dropped marker 1 away." The dagger lay on Newt C1 and no hero went there. The rule is "To pick it up the hero must be on that square", so by the save rules it was a lost card. Lantern made up a free return at the ending. Sensible, but not in the rules | `lantern.md`, Abilities, spells and cards (Dropped cards); `stage-ending.md`, field 15 | Say that dropped and thrown cards in an area the party holds come back free when the fight or the mission ends | Rule gap |
| B96 to B98 | "ties the thug up with his own belt ... Take token M6 off the board. The fight is won!" No rule says a sleeping foe can be tied up with no check, or that this beats him | `lantern.md`, Sleep, and ending the fight | One line for tying up a sleeping or helpless foe | Rule gap |
| B101, B102 | At the ending Lantern asked for `stage-base.md`, which the pages table does not list for the ending. It searched it for prices. The scorecard's Supplies part needs "the shop price of every one-use card", and `stage-ending.md` says prices are "on the kit page and the trader's price list". The kit page has only values. The price list is only on `stage-base.md` | `stage-ending.md`, The party rating | Put the buying prices of one-use cards on the kit page beside their values, or add `stage-base.md` to the ending's pages | Clash |
| C1, C2 | At the pasted save Lantern asked for `stage-ending.md`, which the pages table lists only "When the mission closes". Question 1 sent it there: "Restore everything in it (`stage-ending.md`, The save)". So every existing game loads the ending page at the start | `stage-setup.md`, section 2 table against Question 1 | Add "or when a save is pasted" to the table row, or put the list of save fields on the setup page | Clash |
| C, whole chat | An existing game fetches no hero page and no `stage-heroes.md`, as the pages table says. But the save holds only the card lines ("Rally. Once a fight, bonus action, friend within 6 squares."). What Rally, Shield bash, Beast friend and Treasure sense do is only on `stage-heroes.md`. Not reached in the 24 replies. Lantern will have to make it up when one is used | `stage-setup.md`, pages table; `stage-ending.md`, field 13 | Save each pick's Does line, or fetch `stage-heroes.md` in an existing game too | Rule gap |
| B29, B30 | Brannoc's player said the free command "Lantern, check for traps". Lantern ran it as option C: moved him to Owl B3, asked for the roll, then passed the turn. The command row says "Then repeat the options", so the hero should keep his turn. The Traps section also says to offer the check as a lettered option, which ends the turn. The two meet when the words match both | `lantern.md`, What players can say at any time against Traps, Offering it | Say which wins, and whether a check for traps taken as an option ends the turn | Clash |
| B29, B74 | "You need 9 or more" was said for a check for traps. A failed 8 then told the table the check had failed, not that the chest was clean. The Ask table's row for a secret names only "noticing something hidden" | `lantern.md`, Rolls, Ask | Say that a check for traps asks only for the roll | Rule gap |
| B33 to B36, B57 to B62, B68 to B76 | Whole-party travel options carried no time: "D. Set off north for Ember Peak, everyone." (two hours), "D. Set off up the goat track, everyone." (four hours). The time was charged correctly afterwards. The rules' own example option has no time either | `lantern.md`, Time ("Say the cost at the end of the option") against Options (the example "D. Set off for Ember Peak, everyone.") | Put a time in the example, and say travel options name the map's time | Clash |
| B58, B61, B76 | "Search the haystack, ten minutes" and "Search the scorched old armour, ten minutes". Both are the map's Nothing rows, so the Time table gives 5. Following the table would show which places are empty by their price. Not chosen | `lantern.md`, Time | One price for every search, or say that Nothing rows cost 10 as well | Clash |
| B65, B72 | "The Special token goes on Bear A2" and "on Eel D3", with no word on what either was. At B73 the find became "D. Search the coins at the marker". That marks a find as searchable | `lantern.md`, Laying an area (Points of interest) against Searching and finds ("Nothing is marked as searchable") | Say whether a To find place may carry a Special token | Clash |
| B65, B72, B39 | The map gives no hero squares for A3 or A4, and no square or token for Biter. Lantern chose them all (legal squares). After the goat track the map says the party arrives "on the high rocks at Badger's east edge"; Lantern put the heroes on Badger C3 to D4 | `maps/dragons-tax-bill.md`, A3, A4, and Biter's row | Give arrival squares for each way in, and a square for Biter | Rule gap |
| B86 | Caltrops refused: "Caltrops only bite someone stepping onto them, and there's no empty floor beside Hilda." True on the grid (Corvin, Brannoc, two pit squares and a wall). But card 21 says only "Cover one square beside you" | `kit-10.md`, card 21 | Say whether a pit or an occupied square can be covered | Rule gap |
| B41, B81 | Ties in initiative (Sereth 17 and a thug 17; Brannoc 19 and Corvin 19) went to the hero each time. There is no tie rule, and no rule for a foe's initiative bonus | `lantern.md`, Starting a fight | Add a tie rule | Rule gap |
| B41 | "B. Throw a handaxe at the thug on D2", with warhammer and shield filling both hands. "Drawing it is part of the throw" does not say what happens to the weapon already held | `lantern.md`, Abilities, spells and cards | Add a ruling | Rule gap |
| B89 | Pim and Biter stood on squares that left the thug one square to reach Sereth. No rule says whether a foe may pass or attack a companion's token | `lantern.md`, A foe's turn | One line on companions in a fight | Rule gap |
| B17, B18, B20 | "Lantern, defaults for everyone" was said at Hilda's loadout question. Lantern took the first loadout for Hilda and for Brannoc: "I'll take the first choice for everyone." The rule covers the picks, not the loadout. It also changed the scripted line to "which picks you'll get" | `stage-heroes.md`, Two commands for picks | Add "the loadout included: take the first" | Rule gap |
| B57, B67, B68 | Untying Pennick and hearing him out cost no time. So did the talk with Scorchmaw up to "Go and find my receipt". "Ask Scorchmaw about his payment" then cost fifteen minutes. Nothing says when talk becomes "a proper conversation" | `lantern.md`, Time | Define it | Rule gap |
| C21 | No "Say Lantern, continue" between the trade and the choice of adventure. On "Lantern, we're done" Lantern went straight on: "The pedlar shuts his cart and wishes you good night. Now choose your adventure." Section 1 says to pause after each step | `stage-base.md`, section 1 against section 4 | Say that "Lantern, we're done" is the pause for step 4 | Clash |
| C1 | The welcome and "New game or existing game?" were skipped, because the table's first message said it was carrying on from a save: "Lovely, welcome back to Lantern Table. Paste your save from last time." Sensible. No rule allows it | `stage-setup.md`, Welcome and Question 1 | Add: "If the first message already says new or existing, take it as the answer" | Rule gap |
| C24 | Tips began again at tip 1 in the new chat. The save has no field for the last tip given, so "three times through the list" cannot be kept from chat to chat | `stage-ending.md`, save fields; `lantern.md`, Tips | Save the last tip number, or say tips restart each chat | Rule gap |
| C23, C24 | The Wake map disagrees with itself: Start has Pell "holding the torn will" on Raven A2, and area A1 has the will on the coffin lid (Raven A3). Lantern's square, B2, touches both | `maps/wake-at-crowfoot.md`, Start against A1 | Pick one | Clash |
| C14 | Cloak of Elvenkind: the campaign page says "Advantage on Stealth". The kit page adds that foes have disadvantage to spot the wearer. Lantern read the campaign wording | `campaign.md`, Kit finds, against `kit-10.md` | Make the two match | Clash |
| B43 | "D. Back away and dodge (to Lynx C5)" for Sereth. Brannoc was on Lynx C5. The only illegal square in either game. Not chosen | Lantern, not a file | None needed | Minor |
| B73 to B100 | The clock ran five minutes fast. The true time after B69 was 16:55. Lantern said "about five o'clock" and then counted on from five: "ten past five" (true 17:05), "entered 17:35" (true 17:30). Every time-left figure stayed inside fair rounding | `lantern.md`, Time | "Round only what you say, never the record" | Minor |
| B37, B63 | "Clear the Counting House off the table." and "Clear the farm off the table." Nobody had said the table was full, and the new tiles were not the backs of the old ones | `lantern.md`, Laying an area, Areas stay on the table | Move that rule up into the numbered steps | Minor |
| B91 | Potion of resistance: "For this fight, fire only does Brannoc half damage." The card says the player names the type. Lantern chose fire and did not ask | Lantern, not a file | None needed | Minor |
| B88, B90, B96 | The hero's die was not told back: "Hilda's hammer thumps into Corvin's ribs: 9 damage." The rule is the die, the result, what happens | Lantern, not a file | None needed | Minor |
| B46, B89, B93 | Dice were rolled for turns that never came (a thug already down; Corvin's two strikes after he fell). One dice command a reply makes this hard to avoid. No harm | `lantern.md`, Roll | None needed | Minor |
| B35, B36, B99 | Three options needed a move and gave no end square ("C. Search the counter drawers, ten minutes.") | Lantern, not a file | None needed | Minor |
| B12 to B26 | Page timing. The map file was asked for after B14, not "as soon as the mission is chosen" (B12). The rating page came after B25, not "with the map file". Both were in hand before they were needed. The hero pages were asked for before the setup sheet, sooner than the table says, because the sheet needs each hero's starting cards | `stage-setup.md`, section 2 table against section 4, step 1; `lantern.md`, "The mission opens: the rating page, once" | Make the three agree | Minor |
| B26, C24, B102 | Lengths. A first-mission opening of 9 sentences plus 2 for the clock (the rule is 6 to 8). A second-mission opening of 16 (10 to 15). Ending parts 1 to 4 in 7 sentences (4 to 6) | Lantern, not a file | None needed | Minor |
| B102 | The save folds Sereth's Skilled pick into the Numbers line (Investigation +5, Perception +3) and also lists the trait. A later chat could add the 2 twice | `stage-ending.md`, field 13 | Say whether a pick that changes a number is written into Numbers | Minor |

Worked well, in one line each. Both fights used row 888 of the rating page, and Corvin got his one extra hit point (17 to 18). Every one of 31 fight replies ended with a STATE line that matched the story. Ambush tokens were named only when the thugs stepped out. A map find whose printed card was already held went on a blank card three times, with no rules read aloud. The widgets page was never asked for. "Lantern, repeat" came back word for word. A player's own idea was refused by the play page's rule and then offered as a Fate option. Both refusals that looked wrong (a potion carried to Hilda; caltrops) were right on the Newt grid. The scorecard and the new rating (1027) were worked out correctly and never said. The base visit ran in order at a campfire, with a pedlar, the right prices, the week 2 line word for word, and no mention of the Lantern Tavern.

## 4. Each fault from report 1

| Fault in report 1 | Now |
|---|---|
| Wrong foe numbers in the first fights (the 1000 row and the old difficulty tables) | Fixed. F1: big thug 15, two thugs 7, 1d6+1 (row 888, extra 12/30.4, rounds to 0). F2: Corvin 18, two thugs 8, 2d4 (row 888, extra 12/19.7, rounds to 1). The trap also used the row's 1d6+1. No other fight table was used |
| `stage-setup-widgets.md` fetched with no widget tool | Fixed. Never asked for in B or C. Both setup sheets gave the "One person can set the table" paragraph from `stage-setup.md` |
| A find whose printed card is already in a hero's hands | Fixed. B23 (Caltrops at hero creation), B58 and B100 (Flask of oil): "take a blank card. Write 22, Flask of oil". The card's rules were not read out |
| A hero still on death saves when the fight ends | Not reached. No hero dropped to 0. The rule is now on the page |
| The big thug and "1 more damage" | Not reached in play: he fell to a critical hit before he acted. Lantern's STATE line carried the row's numbers for him with no extra |
| Kit finds: the placing rule was on a page a new game never loads | Partly seen. The rule is now on `campaign.md`, which a new game holds, and the save lists two kit finds for step 1.1 (the spectacles and a light crossbow), so they were picked. Where the crossbow was put never shows: the party did not search its spot, and both are saved as "missed". Not confirmed either way |
| The ambush given away by the token list | Fixed. B38 asked only for scenery, the farmer and the dog. The thugs' tokens were named at B40, as they appeared. Same in the vault at B78 and B80 |
| Loadout question without the request for the roll | Fixed. The page now puts the request after the loadout answer, and Lantern did that |
| Opening too long | Not fixed, and still small: 9 sentences plus the clock against 6 to 8 |
| Three adventures offered "at random" with no dice | Unchanged. Not a problem in play |
| Free Hunter's Mark with nothing to write | Not reached. Tamsin was not at the table |
| The silent-reply rule was not tested | Tested this time: 7 of 7 correct |

## 5. Counts

- Lantern replies: 102 in B (setup 1 to 15, welcome 16, hero creation 17 to 25, Counting House 26 to 36, farm and first fight 37 to 62, cave mouth 63 to 69, hoard 70 to 76, vault and second fight 77 to 101, ending and save 102). 24 in C (setup 1 to 5, base visit 6 to 23, opening and first turn prompt 24). Neither limit was reached.
- Pages asked for: 14 in B, 9 in C. All exist, all were given word for word, none failed. One in B was not on the stage's list (`stage-base.md` at the ending) and one in C (`stage-ending.md` at the paste). Lantern opened no file it had not asked for by name.
- Replies that only answered "Lantern, continue": 17 in B (10 of them the tile, find and place steps of laying four areas), 2 in C.
- Fights: 2, of 2 rounds each. The optional fight was not chosen: the beast was only heard, and its token went down face down. No waves in this map's rows.
- Heroes dropped to 0: none. Lowest point: Sereth on 2 of 7.
- Silent replies: 7 given correctly (B27, B45, B60, B97, C7, C9, C22), none missed. They covered chatter, a bare answer to a question, a bare dice roll and a bare "Yes".
- Turn prompts: 43 in B, 1 in C. All named the hero and gave four lettered options (seven after the Fate token). One illegal end square (B43). 16 had one of the small faults listed above (a travel option with no time, a search priced at ten, an end square missing).
- Arithmetic: about 70 attack, save, heal, damage and "you need" sums checked, and 13 gold sums. None wrong. The clock drifted five minutes once.
- Squares: about 105 checked against the kit grids. One illegal (an occupied square, in an option nobody took).
- Things the table did: explored, searched, talked to people, a dog and a dragon, tried one idea of its own, checked for traps twice, cast eight spells, drank a potion, spent a Fate token, and asked for repeat, status, time and where is everyone.

## 6. The most important fixes, in order

1. Say what the finish option does while a fight is running (`lantern.md`, Closing a mission). The map and the rules now put "finish the adventure" on every turn of the last fight, and no page says what follows if a player takes it.
2. Close the ways a fight can end early on Lantern's own ruling (section 7). This run had three: a passed scare roll costing a foe a turn (B50), a sleeping thug on full hit points tied up and taken off the board with no check (B96 to B98), and the finish option in fix 1.
3. In `maps/dragons-tax-bill.md`, A3, make the vent a known way on once Pennick has spoken, with its token laid. Check the other maps for a way on that is "found by a search or told by someone".
4. Close the two page clashes that cost a fetch in every game: buying prices for the scorecard (`stage-ending.md` against the kit page) and the save's fields at the paste (`stage-setup.md` against its own pages table).
5. Carry pick effects into the next chat: save each pick's Does line, or load `stage-heroes.md` in an existing game. This will bite the first time Rally or Shield bash is used in a second mission.
6. Small rulings that Lantern had to make up: thrown weapons at the end of a fight, tying up a sleeper, ties in initiative, a check for traps (free command or option, and no number said), one price for every search, and a time on travel options.

Not tested by this run: a hero going down, waves, a kit find being found, a level-up, and the optional fight.

## 7. Proposed wording for fix 2 (agreed with Joe after the run)

The aim: what ends a fight, or costs a foe a turn, is written in the map, so the simulator can size it. Lantern never decides it. The author guide already binds map writers this way (`author/map-guide.md`: "The fight ends when no foe is left"). `lantern.md` has no matching line for Lantern.

No game page was changed by this test. These are suggestions.

**In `lantern.md`: two edits, about 40 words more in all, no new section and no new row in the look-up table.**

1. People, opponents and companions. Replace the "Talking to a foe" line with: "**Talking to a foe** to scare, trick or calm it is a check (Intimidation, Deception or Persuasion). In a fight it does only what the fight entry's Talk row says. With no Talk row there is no roll: the foe answers in character and fights on."
2. Sleep, and ending the fight. After "The fight ends when no foe is left on the board and no wave is still to come", add: "A foe leaves the board only at 0 hit points, by its Nature line, or by a way its fight entry names."

**In a map: nothing, unless the author wants talk to matter in that fight.** Then one Talk row in the fight entry, in the form F3 already uses for its two ways past (Way, Check, On a pass, Limit). For example: "Scare a hired thug | Intimidation, difficulty 13, an action | He falters for one turn | Once a thug. Never the big thug". A fixed row is something the simulator can price.

**Why this should not push thinking up.** It takes decisions away. Today Lantern has to choose a skill and a difficulty, weigh the Nature line and invent a result, and it carried that reasoning in its STATE line at B52. With the edit, a fight with no Talk row needs no roll and no ruling. The fight entry is already what Lantern reads when a fight starts, so there is no new look-up. I dropped an earlier idea of a "no surrender" note in the STATE line, because that would add a step to every fight.

**Not measured.** This test did not count thinking tokens. Before keeping the edit, run the fight-start and single-attack moments in `README.md` (k2 31 and k2 41) on a bundle with and without it, and keep it only if thinking is no higher and mistakes are no more.

