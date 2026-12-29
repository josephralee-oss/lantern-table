# Campaign table: Hard

Hard works like Normal, with these changes.

| Rule | Detail |
|---|---|
| A shard only comes home on a full win | A partial on a get mission means another get mission for the same shard; a loss means the same, with no gold |
| A failed mission | Always played again on a new map, never sent back a step |
| The lantern in 2.4b | Works the same way |
| Act 1, raids and the final act | As on Normal |

As on Normal, the base offers a choice at every step, shown in the Mission column.

| Rule | Detail |
|---|---|
| Steps 1.1 and 1.2 | Offer three unplayed openings that suit the group |
| Step 1.3 | The journey: the party chooses the short hard road or the long easy road |
| Step 2.1 | Goes straight to a get mission, because the Tavern already knows where shard 2 fell |
| A new lead (2.2, 2.5 and 2.7) | Offer two unplayed locate missions and a raid, and warn that raiding will damage their reputation |
| Raids | Three in the whole campaign. Once they are used, the third choice is another locate mission. The last chance to raid is at the campsite after 3.1 |
| A get step | Offer three unplayed get missions |
| A partial on a locate mission | Gives half the clue: a second partial or a win on another locate mission completes it. No raid is offered while the party holds half a clue |
| The final act | A loss costs half the party's gold and must be won on the retry, or the campaign is lost |

**Level played at** is the hero level during that mission. Hero levels follow the shards and are never removed, even if the lantern and shards are stolen (`campaign.md`, How the campaign runs).

| ID | Mission | Full win | Partial | Lose | Level played at | Notes |
|---|---|---|---|---|---|---|
| 1.1 | Opening mission: choose from 3 openings that suit the group | Full gold; go to 1.2 | Half gold; go to 1.2 | No gold; go to 1.2 | 1 | Goes straight into the mission. Ends with the heroes making camp by the road |
| 1.2 | Opening mission, where shard 1 is found: choose from 3 openings left that suit the group | Shard 1, full gold; go to 1.3 | Shard 1, half gold; go to 1.3 | Shard 1, no gold; go to 1.3 | 1 | Starts at the campfire. Shard 1 is always found (campaign page, The first shard), and the party carries it |
| 1.3 | The journey: choose the short hard road or the long easy road | Full gold; go to 2.1 | Half gold; go to 2.1 | No gold; go to 2.1 | 2 | Starts at the campfire. The party always arrives: a guide points the way to the Lantern Tavern (campaign page, Arriving at the Lantern Tavern, part 1). End of Act 1 |
| 2.1 | Get shard 2: choose from 3 get missions | Shard 2, full gold; go to 2.2 | No shard, half gold; go to 2.1 (new map) | No shard, no gold; go to 2.1 (new map) | 2 | Starts with Arriving at the Lantern Tavern, part 2. No locate mission: Mrs Bramble already knows where shard 2 fell |
| 2.2 | Locate shard 3: choose from 2 locate missions or a raid | Location, full gold; go to 2.3 | Half the clue, half gold; go to 2.2 (new map) | No gold; go to 2.2 (new map) | 3 |  |
| 2.3 | Get shard 3: choose from 3 get missions | Shard 3, full gold; go to 2.4 | No shard, half gold; go to 2.3 (new map) | No shard, no gold; go to 2.3 (new map) | 3 |  |
| 2.4 | Defend the Lantern Tavern | Full gold, and the leashed shard-hounds lead the party to shard 4; go to 2.6 | Tavern held, half gold; go to 2.5 | Lantern stolen with all shards, and half of each hero's gold taken; go to 2.4b | 4 | Never repeated |
| 2.4b | Get the lantern back: choose from 3 get missions | Lantern and all shards back, full gold; go to 2.5 | No lantern, half gold; go to 2.4b (new map) | No lantern, no gold; go to 2.4b (new map) | 4 | Only after losing 2.4 |
| 2.5 | Locate shard 4: choose from 2 locate missions or a raid | Location, full gold; go to 2.6 | Half the clue, half gold; go to 2.5 (new map) | No gold; go to 2.5 (new map) | 4 |  |
| 2.6 | Get shard 4: choose from 3 get missions | Shard 4, full gold; go to 2.7 | No shard, half gold; go to 2.6 (new map) | No shard, no gold; go to 2.6 (new map) | 4 | With shard 4 home, the heroes try to mend the lantern: see the Scene row |
| Scene | The lantern will not mend | - | - | - | - | Not a mission and no map: told at the Lantern Tavern on arrival for 2.7 (campaign page, The lantern will not mend). Takes no week |
| 2.7 | Locate the mender: choose from 2 locate missions or a raid | Location, full gold; go to 3.1 | Half the clue, half gold; go to 2.7 (new map) | No gold; go to 2.7 (new map) | 5 | A locate mission from the pool, with "who can mend the lantern" as the thing hunted. End of Act 2 |
| 3.1 | The journey, drawn by the lantern: choose the short hard road or the long easy road | Full gold and an item; go to 3.2 | Half gold; go to 3.2 | Lose half your gold; go to 3.1 again. A second loss is defeat | 5 | The mender repairs the lantern and sets a two-part quest. Warn that this is the last chance to raid and shop, with two missions left |
| 3.2 | The quest, part 1 | Full gold and an item; go to 3.3 | Half gold; go to 3.3 | Lose half your gold; go to 3.2 again. A second loss is defeat | 6 | Starts at the mender's camp, where a trader passes: the last chance to trade |
| 3.3 | The quest, part 2: relight the lantern | Victory, full gold | Victory, half gold | Lose half your gold; go to 3.3 again. A second loss is defeat | 6 | Starts at a camp on the quest road, with no trader. Ends in the final fight |
| R1 to R3 | Raid a village | Loot everything you can before time runs out; go back to the step you came from | No partial | No loss: reinforcements arrive and the heroes retreat with what they took | No change | Three in the whole campaign. A free-for-all against a timer of 8 rounds. Costs a week and lowers reputation |
