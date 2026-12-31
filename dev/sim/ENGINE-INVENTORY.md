# The older engine (`mapsim.py`), piece by piece

Written 31 December 2026 for Joe. The moves engine (`best.py`) is a separate engine. Every piece below was a decision at the time; each needs a yes, a no or a changed form before the moves engine is used on chosen parties. "Have" means the moves engine already does it.

| No. | Piece (date) | In moves engine | Suggested |
|---|---|---|---|
| 1 | Real board: walls, blocking tokens, doors, tile joins, no diagonal through a join | Have | Keep |
| 2 | Difficult ground and climbing cost 2 | No | Add |
| 3 | Height: +2 to ranged from a raised square | No | Add |
| 4 | Cover from creatures and things in the line | No | Add (needed for hiding too) |
| 5 | Walls block sight; a hero who sees no foe walks into the room (30 Dec) | No | Add |
| 6 | Heroes pass through friends; foes pass through foes (28 and 29 Dec) | Have | Keep |
| 7 | A foe may stand over a fallen hero; hero gets up beside it | No | Add |
| 8 | One initiative roll for the leader, one for followers | Have | Keep |
| 9 | Alert: +2 initiative | Check | Add as a pick |
| 10 | Foes go for the nearest hero by squares to walk, ties rolled (30 Dec) | Have (dice) | Keep |
| 11 | Ranged foes step out of reach, then shoot | No | Add |
| 12 | Pack hunter foes: advantage with a friend beside the target | No | Add (later maps) |
| 13 | Foes that flee when badly hurt, by their Nature line | No | Add |
| 14 | Opportunity attacks | Have | Keep |
| 15 | Death saves and drops | Left out on purpose | Decide: a fall is counted, the hero stays down until healed |
| 16 | Easy mode: everyone up on 1, heroes act first | No | Ignore for now (Normal only) |
| 17 | Fight objectives and a runner (27 and 30 Dec) | No | Add: the Dragon's vault has one (the box) |
| 18 | Traps on the fight's own squares (30 Dec) | No | Add |
| 19 | Traps on the way in: half found, dexterity save, never drops a hero (24 Dec) | No | Add |
| 20 | Hazards: chance, save, damage, one hero or all | No | Add |
| 21 | Between fights: healer's kit under half, potions under half, Cure Wounds under a third (24 Dec) | Part | Add, then check thresholds against records |
| 22 | Goodberries to the lowest hero; Divine Spark if unused (24 Dec) | No | Hero level 2: add then |
| 23 | Tamsin rescues a downed friend (24 Dec; `rescue`, left off) | No | Decide by best play, not a habit |
| 24 | Prayer of mending, Prayer of Healing | No | Hero levels 3 and 4: later |
| 25 | Hilda steps into the front line between foes and friends | Table habit | Keep as a habit; best play may differ |
| 26 | `hold`: Hilda waits in round 1 and throws an axe (30 Dec, off) | No | A move best play can choose |
| 27 | Tamsin keeps shooting with a foe beside her, at disadvantage (24 Dec) | Check | A move best play can choose |
| 28 | Sereth steps away before casting, taking free swings (24 and 25 Dec) | Check | A move best play can choose |
| 29 | Heroes leave sleeping foes till last; leader first (26 Dec) | Table habit | Keep as a habit |
| 30 | Potions: at half, more than one a fight (`pothalf`, `potmany`, off) | Part | A move best play can choose |
| 31 | `save`: keep once-a-mission tools for the climax (26 Dec, off) | No | Best play does this by itself |
| 32 | Pip heals at 0 or under a third; timing variants (`hwlate`, `pipthird`) | Table habit | Best play chooses |
| 33 | Sleep as ruled: 4 squares round a corner, chosen creatures, save each turn | Have | Keep; check numbers |
| 34 | Burning Hands rarely cast on a cluster (`noburn`); not held unless picked (`burnpick`) | Flag | Keep as a pick |
| 35 | Warding from the sheet (30 Dec) | No | Hero level 2: add then |
| 36 | Cleave, Action Surge, Second breath, Shield wall, Steady aim, Pinning shot | No | Hero level 2: add then |
| 37 | Hunter's Mark lasts an hour, carries into the next fight (24 Dec) | Check | Add |
| 38 | Scrolls: once, no slot | No | Add with the one-use cards |
| 39 | The optional beast, asleep where the map says | No | Add as a fight-start setting |
| 40 | Heroes caught mid-search or mid-talk: scattered within 3 squares | No | Add as a fight-start setting |
| 41 | `noprestrike`: a strike before initiative | No | Add as a fight-start setting |
| 42 | Reference parties and agreed kit by hero level (`LV`, 17, 26, 27, 30 Dec) | Own sheets | Ignore: the moves engine uses real sheets and picks |
| 43 | Party rating, difficulty modes, step raise | No | Ignore: sizing only |
| 44 | Tactics tried and left off: `greedy`, `lock`, `notank`, `straight`, `spread`, `firstrunner` | No | Ignore unless best play shows one matters |
| 45 | Older rules kept for comparison: `autocrit`, `oldsleep`, `oldincap`, `sleeponce`, `sleeperslast`, `oldcarry`, `oldmove`, `oldorder`, `oldparty`, `oldpip`, `oldslots`, `oldtamsin`, `foeblock`, `incapsafe` | No | Ignore: superseded |
