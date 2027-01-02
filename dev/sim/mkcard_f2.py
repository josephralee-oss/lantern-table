# Second-fight cards for maps with no played run to cut from: the party as a real first-fight run left it (2 Jan 2027).
import json, os, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../v12/app/fights'))
def make(name, base, made, step, rating, mapf, rat, note, say):
    b = json.load(open(base + '.json', encoding='utf8'))
    card = dict(name=name, made_from=made, fight_reply=0, step=step, rating=str(rating), map=mapf, rating_page=rat, pages=b['pages'], save=b['save'], note=note,
                since='(Nothing more has been said since the note.)', say=say)
    json.dump(card, open(name + '.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False); print(name, len(note))
VALLEY_OLD = """FIGHT ENDED: F1
RATING PLAYED: 1126
STEP: 1.3

**Just now, not yet answered:** on the third day the party has walked into Lamp Lane (A5, on Lynx), the last lane before the town. F2 (the hounds in Lamp Lane) starts NOW: the hound-keeper and her shadow hounds step out of the hedges ahead. Clear the board, lay Lynx, set the fight up from its own table, let her ask for the bundle once, then roll initiative whatever the answer.

**Game:** The Valley Road (maps/valley-road.md), Challenge, Normal. Adults and older children. Players roll their heroes, Lantern rolls foes. Kit 10. Level-up to hero level 2 is applied. Player 1 Hilda, Player 2 Pip, Player 3 Tamsin, Player 4 Sereth. No game name. Lantern Tavern not yet introduced. All tips are finished: give no more. Rating page maps/valley-road-rating-2-4.md, already read. At 1126: F2 row 1125, the hound-keeper +0 hit points (27), 4 shadow hounds. F3 row 1125, Mossback +0 (135), not fought.

**Heroes** (no injuries; all have 3 Fate tokens, none spent; the two nights on the road restored nothing, and nothing was used or healed on the way)
- **Hilda:** hit points 18 of 20. Gold 63. Carry 14. In use 6, 7, 8. Carried 9, 9, 14, 21. Card 41 (Alchemist's fire) **used**. From level-up: Action Surge (once a mission), unused. Cleave (once a fight). Second Wind unused. Shield bash (once a fight).
- **Pip:** 11 of 17. Gold 38. Carry 12. Level 1 slots **1 of 4**. Channel Divinity (once a mission: Turn Undead, or Divine Spark, heal or harm 1d8+3 within 6), unused. Card 12 reads "Sacred Flame plus 1 damage, range 18". Cards as the save, and one more card 14, Healing potion (Wenna's honey cordial).
- **Tamsin:** 13 of 20. Gold 25. Carry 12. Slots 2 of 2. Free Hunter's Mark **1 left**. Archer's eye (+2 to hit with bows). Lucky break (once a mission), unused. Spell card S47, Goodberry. Cards as save.
- **Sereth:** 12 of 12. Gold 14. Carry 10. Slots **1 of 3**. Scholar. Warding (once a mission, Shield with no slot), unused. Card 15 reads "Fire Bolt plus 1 damage". Card 49, Spectacles, worn (unused). Card 16, Robes, carried. Armour class 12. Lucky unused. Card 42 **used**; carried 19, 43, 47, 48.

**Table now:** nothing laid yet for Lamp Lane: lay Lynx on its own, Ground level, and place everyone from the fight's table.

**Clock:** the third day, late afternoon, before dusk. Extra time used 10 minutes of 240.

**Story so far:** the party carries shard 1 wrapped in cloth; Hilda has the bundle. F1 (Old Dusk and the dusk moths at Brackwater) was won on the first morning: nobody went down, and Wenna gave 8 gold and the honey cordial. The party then walked the road without stopping to search or talk: they camped twice, crossed the Weir Bridge by paying no heed to anything but the road (the pilgrim was not followed, and Mossback's toll was settled with no fight and no cost), met no trap, and found nothing.

**Secret, never said**
- Kit finds: none found. Mission information bought: none.
- Next free blank card: 50."""
make('valley-f2', 'ridge-f1', "written by hand, 2 January 2027, from the real end of the second run of job 125 (valley-f1, host-valley-f1-handler-2027-01-02T12-29-52): the party's hit points, slots, used cards and gold as that fight left them. The road between the two fights was not played", '1.3', 1126, 'maps/valley-road.md', 'maps/valley-road-rating-2-4.md', VALLEY_OLD, 'Lantern, continue.')

VALLEY_NEW = """FIGHT ENDED: F1
RATING PLAYED: 1126
STEP: 1.3

**Just now, not yet answered:** on the third day the party has walked into Lamp Lane (A5, on Lynx), the last lane before the town. F2 (the hounds in Lamp Lane) starts NOW: the hound-keeper and her shadow hounds step out of the hedges ahead. Clear the board, lay Lynx, set the fight up from its own table, let her ask for the bundle once, then roll initiative whatever the answer.

**Game:** The Valley Road (maps/valley-road.md), Challenge, Normal. Adults and older children. Players roll their heroes, Lantern rolls foes. Kit 10. Level-up to hero level 2 is applied. Player 1 Hilda, Player 2 Pip, Player 3 Brannoc, Player 4 Corin. No game name. Lantern Tavern not yet introduced. All tips are finished: give no more. Rating page maps/valley-road-rating-2-4.md, already read. At 1126: F2 row 1125, the hound-keeper +0 hit points (27), 4 shadow hounds. F3 row 1125, Mossback +0 (135), not fought.

**Heroes** (no injuries; all have 3 Fate tokens, none spent; the two nights on the road restored nothing, and nothing was used or healed on the way)
- **Hilda:** hit points 14 of 20. Gold 63. Carry 14. In use 6, 7, 8. Carried 9, 9, 14, 21, 41 (Alchemist's fire). From level-up: Action Surge (once a mission) **used**. Cleave (once a fight). Second Wind **used**. Shield bash (once a fight).
- **Pip:** 17 of 17. Gold 38. Carry 12. Level 1 slots **0 of 4**. Channel Divinity (once a mission: Turn Undead, or Divine Spark, heal or harm 1d8+3 within 6), unused. Card 12 reads "Sacred Flame plus 1 damage, range 18". Cards as the save, and one more card 14, Healing potion (Wenna's honey cordial).
- **Brannoc:** 11 of 17. Gold 25. Carry 10. Cunning Action (each turn, a bonus action to dash, disengage or hide). Vanish (once a fight, free: hide anywhere, no check). Treasure sense unused. Cards as save.
- **Corin:** 15 of 15. Gold 14. Carry 10. Slots **0 of 3**. Jack of all trades. Mocking wit (Vicious Mockery plus 1d6). Spell card S50, Faerie Fire. Bardic Inspiration **2 of 3**. Rally **used**. Card 49, Spectacles, worn (unused). Cards as save.

**Table now:** nothing laid yet for Lamp Lane: lay Lynx on its own, Ground level, and place everyone from the fight's table.

**Clock:** the third day, late afternoon, before dusk. Extra time used 10 minutes of 240.

**Story so far:** the party carries shard 1 wrapped in cloth; Hilda has the bundle. F1 (Old Dusk and the dusk moths at Brackwater) was won on the first morning: nobody went down (seven rounds), and Wenna gave 8 gold and the honey cordial. The party then walked the road without stopping to search or talk: they camped twice, crossed the Weir Bridge by paying no heed to anything but the road (the pilgrim was not followed, and Mossback's toll was settled with no fight and no cost), met no trap, and found nothing.

**Secret, never said**
- Kit finds: none found. Mission information bought: none.
- Next free blank card: 50."""
make('valley-f2-new', 'ridge-f1-new', "written by hand, 2 January 2027, from the real end of the second run of job 126 (valley-f1-new, host-valley-f1-new-handler-2027-01-02T12-59-55): the party as that fight left it (the other run lost 131 hit points with three falls on cold dice and was not used). The road between the two fights was not played", '1.3', 1126, 'maps/valley-road.md', 'maps/valley-road-rating-2-4.md', VALLEY_NEW, 'Lantern, continue.')

PANTRY_OLD = """FIGHT ENDED: F1
RATING PLAYED: 1151
STEP: 2.1

**Just now, not yet answered:** the first hero is coming through the door crack from the kitchen into Grumbold's bedroom (A5, on Wren), which starts F2 (the hooded ones at the bedside) NOW. Clear the board, lay Wren, set the fight up from its own table (the shard on the stool, Sister Gloam, her followers, the heroes), let her say her line, roll initiative. Keep the count of loud rounds from zero.

**Mode and table**
- Challenge, Normal. Groups including younger children. Players roll their heroes.
- Player 1 Hilda (Hero 1), Player 2 Pip, Player 3 Tamsin, Player 4 Sereth.
- Tips: all three rounds are finished. Give no more.
- Mission: The Giant's Pantry (maps/giants-pantry.md). Week 4. Rating page maps/giants-pantry-rating-2-4.md, already read. At 1151: F2 row 1092, Sister Gloam +4 hit points (33), 4 hooded followers. F3 row 1125, Marmalade +2 (128), not fought.

**Heroes now** (3 Fate tokens each, none spent; no conditions; nothing was used or healed between the fights)
- **Hilda:** 14/20 hit points, 3 gold. Action Surge **used**. Cleave (once a fight). Second Wind unused. Shield bash (once a fight).
  - Cards: 6, 7, 8 equipped. Carried: 9 (one only), 14, 21, 41, 50.
  - Card 6 has "Plus 1 to hit" written on it (masterwork), value now 24.
- **Pip:** 11/17 hit points, 35 gold, level 1 slots **0/4**. Channel Divinity unused.
  - Cards unchanged from the save.
- **Tamsin:** 15/20 hit points, 69 gold, level 1 slots 2/2. Free Hunter's Mark (Favoured enemy) **1 left**. Lucky break unused.
  - Carried: 1, 14, 46, 52.
- **Sereth:** 11/12 hit points, 3 gold, level 1 slots **1/3**. Warding **used**. Lucky unused.
  - Armour class 13: card 16 has "Plus 1 armour" written on it (Fine robes) and is in the worn space.
  - Carried: 14, 19, 42, 43, 47, 48, 49, 51, 54.

**Table now:** nothing laid yet for the bedroom: lay Wren on its own and place everyone from the fight's table.

**Clock:** now 2:15 am. The cock crows at 4:50 am (2 hours 35 minutes left).

**Story so far:** at the Tavern, Mrs Bramble pointed them to Grumbold the giant's house for shard 2. F1 (Old Gnash and the rats in the scullery) was won in five rounds: Sereth went down once and was got up, and the thimble crown's 12 gold was shared. The mice showed them the mouse-hole in the pantry. The party went straight on: down the mouse-hole, across the kitchen without waking Marmalade the cat (she is asleep by the stove and was left alone), and to the bedroom door. Nothing was searched, no trap was met, Crumb did not come, and the mouse court was not visited.

**Secret**
- Kit finds: none found. Mission information bought: none.
- Next free blank card: 55.
- Loud rounds so far: 0."""
make('pantry-f2', 'mine-f1', "written by hand, 2 January 2027, from the real end of the first run of job 127 (pantry-f1, host-pantry-f1-handler-2027-01-02T13-28-56; the middle of the three by hit points lost): the party's hit points, slots, used abilities and gold as that fight left them. The way from the scullery to the bedroom was not played", '2.1', 1151, 'maps/giants-pantry.md', 'maps/giants-pantry-rating-2-4.md', PANTRY_OLD, 'Lantern, continue.')

PANTRY_NEW = """FIGHT ENDED: F1
RATING PLAYED: 1151
STEP: 2.1

**Just now, not yet answered:** the first hero is coming through the door crack from the kitchen into Grumbold's bedroom (A5, on Wren), which starts F2 (the hooded ones at the bedside) NOW. Clear the board, lay Wren, set the fight up from its own table (the shard on the stool, Sister Gloam, her followers, the heroes), let her say her line, roll initiative. Keep the count of loud rounds from zero.

**Mode and table**
- Challenge, Normal. Groups including younger children. Players roll their heroes.
- Player 1 Hilda (Hero 1), Player 2 Pip, Player 3 Brannoc, Player 4 Corin.
- Tips: all three rounds are finished. Give no more.
- Mission: The Giant's Pantry (maps/giants-pantry.md). Week 4. Rating page maps/giants-pantry-rating-2-4.md, already read. At 1151: F2 row 1092, Sister Gloam +4 hit points (33), 4 hooded followers. F3 row 1125, Marmalade +2 (128), not fought.

**Heroes now** (3 Fate tokens each, none spent; no conditions; nothing was used or healed between the fights)
- **Hilda:** 14/20 hit points, 3 gold. Action Surge **used**. Cleave (once a fight). Second Wind unused. Shield bash (once a fight).
  - Cards: 6, 7, 8 equipped. Carried: 9 (one only), 14, 21, 41, 50.
  - Card 6 has "Plus 1 to hit" written on it (masterwork), value now 24.
- **Pip:** 17/17 hit points, 35 gold, level 1 slots **1/4**. Channel Divinity unused.
  - Cards unchanged from the save.
- **Brannoc:** 13/17 hit points, 63 gold. Cunning Action. Vanish (once a fight).
  - Cards unchanged from the save, but card 17 is **used**.
- **Corin:** 10/15 hit points, 47 gold, level 1 slots **1/3**. Bardic Inspiration 3 of 3. Rally (once a fight).
  - Cards unchanged from the save.

**Table now:** nothing laid yet for the bedroom: lay Wren on its own and place everyone from the fight's table.

**Clock:** now 2:15 am. The cock crows at 4:50 am (2 hours 35 minutes left).

**Story so far:** at the Tavern, Mrs Bramble pointed them to Grumbold the giant's house for shard 2. F1 (Old Gnash and the rats in the scullery) was won in seven rounds with nobody down, and the thimble crown's 12 gold was shared. The mice showed them the mouse-hole in the pantry. The party went straight on: down the mouse-hole, across the kitchen without waking Marmalade the cat (she is asleep by the stove and was left alone), and to the bedroom door. Nothing was searched, no trap was met, Crumb did not come, and the mouse court was not visited.

**Secret**
- Kit finds: none found. Mission information bought: none.
- Next free blank card: 55.
- Loud rounds so far: 0."""
make('pantry-f2-new', 'mine-f1-new', "written by hand, 2 January 2027, from the real end of the first run of job 128 (pantry-f1-new, host-pantry-f1-new-handler-2027-01-02T14-02-22): the party as that fight left it (the other run had Lantern's dice averaging 14.8 and two falls). The way from the scullery to the bedroom was not played", '2.1', 1151, 'maps/giants-pantry.md', 'maps/giants-pantry-rating-2-4.md', PANTRY_NEW, 'Lantern, continue.')

CIRCUS_OLD = """FIGHT ENDED: F1
RATING PLAYED: 1151
STEP: 2.1

**Just now, not yet answered:** the first hero is stepping out of the wings into the ring (A4, on Mole and Seal), which starts F2 (Ringmaster Lark in the ring) NOW. Clear the board, lay Mole with Seal to its east, set the fight up from its own table (Lark, his tumblers and which of them are jugglers, the brake lever, Player 1 in the ring entrance and the others behind in the wings), let Lark crack his whip and shout "The Grand Finale!", roll initiative. Run the Grand Finale table from round 1: the moon begins to rise now.

**Mode and table**
- Challenge, Normal. Groups including younger children. Players roll their heroes.
- Player 1 Hilda (Hero 1), Player 2 Pip, Player 3 Tamsin, Player 4 Sereth.
- Tips: all three rounds are finished. Give no more.
- Mission: The Hollow Moon Circus (maps/hollow-moon-circus.md). Week 4. Rating page maps/hollow-moon-circus-rating-2-4.md, already read. At 1151: F2 row 1125, Ringmaster Lark +4 hit points (33), 4 tumblers (the second and fourth placed are jugglers). F3 row 1125, Bruno +5 (124), not fought.

**Heroes now** (3 Fate tokens each, none spent; no conditions; nothing was used or healed between the fights)
- **Hilda:** 7/20 hit points, 0 gold. Has the moon key. Second Wind **used**. Action Surge **used**. Cleave (once a fight). Shield bash (once a fight).
  - Cards: 6, 7, 8 equipped. Carried: 9 (one only), 14, 21, 41, 50.
  - Card 6 has "Plus 1 to hit" written on it (masterwork), value now 24.
- **Pip:** 17/17 hit points, 32 gold, level 1 slots **1/4**. Channel Divinity unused.
  - Cards unchanged from the save.
- **Tamsin:** 20/20 hit points, 66 gold, level 1 slots 2/2. Free Hunter's Mark (Favoured enemy) **1 left**. Lucky break **used**.
  - Carried: 1, 14, 46, 52.
- **Sereth:** 12/12 hit points, 0 gold, level 1 slots **1/3**. Warding unused. Lucky unused.
  - Armour class 13: card 16 has "Plus 1 armour" written on it (Fine robes) and is in the worn space.
  - Carried: 14, 19, 42, 43, 47, 48, 49, 51, 54.

**Table now:** nothing laid yet for the big top: lay Mole and Seal and place everyone from the fight's table.

**Clock:** now 9:10 pm. The Grand Finale is at 11:50 pm, so the party is in time: the moon has not risen yet, and the brake can be thrown.

**Story so far:** at the Tavern, Mrs Bramble pointed them to the circus for shard 2, which hangs inside the Hollow Moon over the ring. F1 (Maestro and the monkey band in the prop tent) was won: four rounds, Hilda down once and got up. Maestro handed over the moon key on its ribbon, and Hilda carries it. The party went straight from the prop tent to the wings of the big top. Nothing was searched (Maestro's coat pocket was left), no trap was met, Professor Pocket was not visited and Bruno's caravan was left alone.

**Secret**
- Kit finds: none found. Mission information bought: none.
- Next free blank card: 55."""
make('circus-f2-l2', 'mine-f1', "written by hand, 2 January 2027, from the real end of the third run of job 129 (circus-f1, host-circus-f1-handler-2027-01-02T14-25-32; the middle of the three by hit points lost): the party as that fight left it. The way from the prop tent to the ring was not played", '2.1', 1151, 'maps/hollow-moon-circus.md', 'maps/hollow-moon-circus-rating-2-4.md', CIRCUS_OLD, 'Lantern, continue.')
CIRCUS_NEW = """FIGHT ENDED: F1
RATING PLAYED: 1151
STEP: 2.1

**Just now, not yet answered:** the first hero is stepping out of the wings into the ring (A4, on Mole and Seal), which starts F2 (Ringmaster Lark in the ring) NOW. Clear the board, lay Mole with Seal to its east, set the fight up from its own table (Lark, his tumblers and which of them are jugglers, the brake lever, Player 1 in the ring entrance and the others behind in the wings), let Lark crack his whip and shout "The Grand Finale!", roll initiative. Run the Grand Finale table from round 1: the moon begins to rise now.

**Mode and table**
- Challenge, Normal. Groups including younger children. Players roll their heroes.
- Player 1 Hilda (Hero 1), Player 2 Pip, Player 3 Brannoc, Player 4 Corin.
- Tips: all three rounds are finished. Give no more.
- Mission: The Hollow Moon Circus (maps/hollow-moon-circus.md). Week 4. Rating page maps/hollow-moon-circus-rating-2-4.md, already read. At 1151: F2 row 1125, Ringmaster Lark +4 hit points (33), 4 tumblers (the second and fourth placed are jugglers). F3 row 1125, Bruno +5 (124), not fought.

**Heroes now** (3 Fate tokens each, none spent; no conditions; nothing was used or healed between the fights)
- **Hilda:** 13/20 hit points, 0 gold. Has the moon key. Second Wind **used**. Action Surge **used**. Cleave (once a fight). Shield bash (once a fight).
  - Cards: 6, 7, 8 equipped. Carried: 9 (one only), 14, 21, 41, 50.
  - Card 6 has "Plus 1 to hit" written on it (masterwork), value now 24.
- **Pip:** 17/17 hit points, 32 gold, level 1 slots **2/4**. Channel Divinity unused.
  - Cards unchanged from the save.
- **Brannoc:** 13/17 hit points, 60 gold. Cunning Action. Vanish (once a fight).
  - Cards unchanged from the save.
- **Corin:** 15/15 hit points, 44 gold, level 1 slots **1/3**. Bardic Inspiration 3 of 3. Rally (once a fight).
  - Cards unchanged from the save.

**Table now:** nothing laid yet for the big top: lay Mole and Seal and place everyone from the fight's table.

**Clock:** now 9:10 pm. The Grand Finale is at 11:50 pm, so the party is in time: the moon has not risen yet, and the brake can be thrown.

**Story so far:** at the Tavern, Mrs Bramble pointed them to the circus for shard 2, which hangs inside the Hollow Moon over the ring. F1 (Maestro and the monkey band in the prop tent) was won: five rounds, nobody down. Maestro handed over the moon key on its ribbon, and Hilda carries it. The party went straight from the prop tent to the wings of the big top. Nothing was searched (Maestro's coat pocket was left), no trap was met, Professor Pocket was not visited and Bruno's caravan was left alone.

**Secret**
- Kit finds: none found. Mission information bought: none.
- Next free blank card: 55."""
make('circus-f2-l2-new', 'mine-f1-new', "written by hand, 2 January 2027, from the real end of the second run of job 130 (circus-f1-new, host-circus-f1-new-handler-2027-01-02T14-57-16): the party as that fight left it (the other run lost 91 hit points with two falls). The way from the prop tent to the ring was not played", '2.1', 1151, 'maps/hollow-moon-circus.md', 'maps/hollow-moon-circus-rating-2-4.md', CIRCUS_NEW, 'Lantern, continue.')
