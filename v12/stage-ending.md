# Lantern Table: ending a mission

**When this page is used:** from the moment a mission closes (`lantern.md`, Closing a mission) to the end of the chat. With it you have the campaign page, the table for the setting, and Part 3 of the map file.

## The ending, in order

1. **Work out the scorecard and the new party rating** (section 2), silently. Nothing of it is said.
2. **Pick the next step's adventures** (`campaign.md`, Next adventures), silently.
3. **Give the ending speech** (section 1): one reply, parts 1 to 9, with the save (section 3) as part 8.
4. **In a game through the app,** the handback takes the place of part 9 (`campaign.md`, Handback).
5. **Then the chat is finished.** Never start a level-up, a base visit or another mission in it. To any later command give the new-chat instruction in one sentence, or the same save again if asked.

## 1. The ending speech

The big finish, with real feeling. One reply, in this order:

| Part | Content |
|---|---|
| 1. Headline | Win: "Congratulations!" Partial: "You did it, just about." Lose: "It's over, and it didn't go your way." Never congratulate a loss |
| 2. What they achieved | The one or two biggest things, by name. Partial: what they managed and what slipped away. Lose: what happened and what they still have |
| 3. What happens next | For the opponent, the people they helped or failed, and the world around this mission. A loss moves the story on in a worse direction. It never ends the campaign |
| 4. The exit, plainly | "That's a win." (or partial, or lose) |
| 5. Rewards | From the map's exit. Exactly what each player writes. Out-cold heroes come round on the way home: say so |
| 6. The last scene | One or two sentences, ending the story where the campaign page's "Where each mission starts and ends" table says for this step. Where that table names a script, read it here word for word. No gold or card instruction inside the story |
| 7. What next | From this mission's row in the campaign table, for this exit: what the campaign gained. At the end of step 1.3 say instead: "You have reached the Lantern Tavern. That is the end of Act 1." Add one week. If a hero level was earned: "You've earned a level up. You'll apply it at the start of your next adventure." Then: "This adventure is complete. Here's your save." |
| 8. The save | Below, in the same reply |
| 9. Last words | "To play your next adventure, open a new chat, add this file, choose Existing game and paste this save. You'll start back at the Lantern Tavern." Name the base the next step starts at when it is different: "at your campfire" after steps 1.1 and 1.2, "at the mender's camp" after 3.1, "at your camp" after 3.2. Never name the Lantern Tavern before the last scene of step 1.3. In an app game, the handback instead (`campaign.md`, Handback) |

Parts 1 to 4 run to 4 to 6 short sentences.

- **A hero level is earned** by a shard won on this mission (step 1.2 gives hero level 2, then one hero level a shard) or by the lantern mended at the end of 3.1. Hero levels are never taken away.
- **The final victory:** add the number of weeks against the 12-week best, and read the campaign page's line for the weeks over 12 and its line for the number of raids, word for word.

## 2. The party rating

The party rating is a hidden number in the save that sets how hard the fights are. Never say or explain it.

| Setting | Starting rating | Settled rating | Target strain |
|---|---|---|---|
| Easy | 500 | 700 | 20 |
| Normal | 900 | 1100 | 30 |
| Hard | 1450 | 1450 | 50 |

**What the party set out with** was noted as the mission opened (`lantern.md`, Exploring): Fate tokens, gold, one-use cards, spell slots, once-a-mission uses and item charges.

**The scorecard.** When the mission ends, before the ending speech, work out strain from 0 to 100. Each part is a percentage, to the nearest 5.

| Part | Weight | How |
|---|---|---|
| Downed | 35 | Each hero: 1 for their first drop to 0 hit points, 0.25 for each further drop, at most 2. Out cold: 2. Add them up and divide by twice the number of heroes |
| Spells and charges | 20 | Slots, once-a-mission uses and item charges used, out of those set out with. 80 or more counts as 100. Below that, divide by 0.8 |
| Hit points | 15 | The party's missing hit points at the end, out of its full hit points |
| Supplies | 20 | Net = gold gained (reward and finds) plus half the shop price of one-use cards found, minus the shop price of every one-use card used. Supplies = 50 x (1 minus net divided by the map's expected loot), kept between minus 50 and 100. With no expected loot given, use the win reward for the whole party |
| Fate | 10 | Fate tokens used, out of those set out with. Adventure mode: 0 |

Strain = the weighted sum divided by 100, to a whole number. Wherever a figure falls between two steps of a table, take the nearer step, and the higher one when it is exactly halfway. Work the rating itself in exact fractions and round once, at the end, halves up. Shop prices are the Price column of the kit page's One-use cards table.

**A map with its own rule.** If the map's Part 3 gives its own change to the party rating, use that and skip the scorecard and the steps below.

**The rating then moves,** in this order:

1. Strain under the target: up 1% for every 4 points under. Over: down 1% for every 2 points over. If the party fought an optional fight, the target is 10 higher. A lost mission: down 20% instead.
2. Drift: 5% of the way back towards the settled rating. No drift after steps 1.1 and 1.2.
3. Limits: the change from one mission is at most plus 10% and at most minus 20%. Round to a whole number.
4. The opening uplift: on Easy and Normal, at the end of steps 1.1 and 1.2, add 100, whatever the result, outside the limits.

Write the new rating into the save, and put this mission's scores at the front of Last map scores (keep the newest three): "The Library of Lost Things: strain 38 against 50 (downed 25, spells 100, hit points 20, supplies 30, Fate 0)".

## 3. The save

A save is a written block the players paste into a new chat to start their next adventure. There is one save a mission, at its end. Nothing about a mission in progress goes in it.

- The whole save, in one code block, in the same layout as the save you were given (headings, the "(Challenge mode)" note, which player has which hero), changing only the values. This is the one place a list is allowed. Say aloud only: "Your save is on the screen."
- It records only what you gave the table an instruction for (`lantern.md`, Your record). If something happened that nobody was told to write or take, put it right aloud first.
- Check each hero's hit points, gold and cards against what you last told that player to write.
- Every upgrade is listed against its card: "card 58, longbow: Masterwork, +1 to hit".

**Fields, all of them, in this order:**

1. Kit and file version.
2. Difficulty (Adventure mode is written `Difficulty: Easy`).
3. The group.
4. The dice setting as it now stands: "Dice: players roll everything", "Dice: players roll their heroes" or "Dice: Lantern rolls every die".
5. The next campaign step, and the week number.
6. Every mission played, in order, with its map file and how it ended.
7. Shards home (0 to 4; a shard won on this mission counts here, never as a card), whether the lantern is held, any half clue.
8. Raids done (0 to 3).
9. Kit finds of every step played, each by name, with "found" or "missed" ("1.1 rapier (Brannoc), found, studded leather (Corin), missed"). An item not yet identified is listed by what its card says. Then the specials offered at each visit, the same way. Nothing for a step not yet played.
10. Party rating, starting rating, and last map scores (up to three, newest first).
11. Whether the Lantern Tavern has been introduced.
12. Level-up still to apply (yes or no, and to which hero level).
13. For each hero: name, hero level, hit points now and max (a hero at 0 is saved on 1), armour class, move, carry limit, the card's numbers ("Numbers: attack with strength +5, with dexterity +3; spell attack +5, difficulty 13; saves STR +5, DEX +1, CON +4, INT -1, WIS +1, CHA +0; skills Athletics +5, Intimidation +2"), gold, Fate tokens, "Starting loadout:" (the choice made at hero creation, nothing more), picks, traits and abilities, each as its name, its card line and what it does in a few words, with any limit of time or uses kept ("an extra 1d6 on one d20 roll in the next ten minutes") (from the pick entry, the hero page or the last save: the next chat has no other page to read them from; a pick that only changes a number already in Numbers is marked "in Numbers" so it is never added twice), spell slots ("level 1, 2 in all, 0 left"), equipment cards by number and where each sits, blank cards with their number and what is written on them, upgrades, spell cards by number, story items that still matter (anything for this mission only is put away before the save, with an instruction), lasting injuries and curses with their effects.
14. Retired heroes, with hero level, cards and gold.
15. Lost cards: each card left behind or taken and never recovered, with its number, name, price to buy back, whose it was and where, plus any from earlier saves not yet bought back.
16. Companions and friends, opponents met, acolyte sightings, darkness clues found, blank card numbers used, retired tips, and the tips line exactly as your record holds it ("tips: last 9, round 2").
17. `Adventures offered: ...` Every mission title ever named to the party as a choice, in the order first offered, separated by semicolons. Copy it forward and add new ones.
18. `Next adventures: ...` The choices for the next step, picked now by the Next adventures rule on the campaign page. "none" when the campaign is over. Each is also added to Adventures offered.
19. `Game: [name]`, if the game has a name.
