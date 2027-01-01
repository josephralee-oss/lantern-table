# Moves engine: running findings (provisional)

Started 1 January 2027. Everything here is a first look. Known limits: whole missions come out harder than the three real hero level 1 missions (see `v12/PROGRESS.md`, 31 December 23:55); cover, terrain, height, hiding and the maps' new tables are not in; caltrops, smoke and antitoxin are not modelled; Fate tokens are left out; the Mill's own special rules (roughs rush in round 1, Crake under the hedge) are not in. Compare parties and moves with each other; do not read the absolute numbers.

## Run 1: the Dragon, all 15 parties (1 January, 00:50 to 01:40)

Files: `1jan/dragon-table-N3000.jsonl`, `1jan/dragon-best-K8-N100.jsonl`. Summary tool: `dev/sim/best_report.py`.

| | Table play | Best play |
|---|---|---|
| Falls a mission, by party | 1.71 to 2.77 | 0.89 to 1.50 |
| Missions lost | 9% to 21% | 0% to 2% |
| Receipt burnt (partial) | 0% to 2% | 0% to 1% |

### Engine faults and exploits found
- Flash powder as a fixed round 1 habit made table play worse (falls 1.98 to 2.29): removed as a habit; best play chooses it (used in about 1 mission in 4).
- None yet from best play. To check: Tamsin throws her flask of oil on 14% of the turns it is on offer, including in parties with nobody who deals fire, where it does nothing. Probably ties between equal options broken by list order (K=8 is small), but it needs looking at.

### Moves best play rarely or nearly always picks (share of the turns the move was on offer)
- Nearly always: Tamsin's longbow 87%.
- Often: Bardic Inspiration 61%, Brannoc's two blades 58%, Second Wind 58%, Hilda's hammer 54%, Hunter's Mark 49%, Pip's Healing Word 49%, Magic Missile 41%.
- Rarely: Bless 9%, Cure Wounds 7% (Healing Word is chosen seven times as often), flash powder 9%, Sleep 16%, alchemist's fire 12%.
- Pip's mace (40%) is chosen more than Sacred Flame (31%). Unexpected: look at why.
- Between fights: heal with spell slots until nobody is missing 5 or more 75%; keep a slot back 11%; no healing 11%; potions first never. This agrees with Joe's view of healing order.
- The receipt: taken in about 2 missions in 3; in the rest the fight was over before the end of round 4. Tamsin takes it most.

### Parties that stand out
- Best: Hilda, Pip, Tamsin, Corin and Hilda, Tamsin, Sereth, Corin (0.89 falls).
- Worst: the four parties without Hilda (1.24 to 1.50). Hilda is worth about 0.3 falls a mission.
- The gap between table play and best play is about one fall a mission and ten points of missions lost: that is the cost of the fixed habits, mainly the runner in the vault.

## Run 2: best play made stricter, the Dragon again (1 January, 02:05 to 03:35)

**Why run 1's move shares were not to be trusted.** With 8 look-aheads a move, the best of a dozen noisy averages is often a do-nothing move that got lucky: Tamsin "chose" to throw her oil flask on 15% of its turns, even in the party where nobody deals fire. Playing the top three 16 more times did not cure it. So best play now works differently: it keeps the table habit unless another move is better by more than 1.5 standard errors, measured dice stream by dice stream over 24 look-aheads (`SIG`, `REFINE` in `best.py`). Run 1's file is kept as `1jan/dragon-best-K8-N100-noisy.jsonl`.

File: `1jan/dragon-best-sig-K8-N100.jsonl` (15 parties, 100 missions each).

| | Table play | Best play (stricter) | Run 1 (noisy) |
|---|---|---|---|
| Falls a mission | 1.71 to 2.77 | 0.86 to 1.32 | 0.89 to 1.50 |
| Missions lost | 9% to 21% | 0% to 4% | 0% to 2% |

### Where best play departs from the habit (times a mission, for a party holding that hero)
| Hero | Does | Instead of the habit | A mission |
|---|---|---|---|
| Sereth | Magic Missile or Fire Bolt | Sleep | 0.47 |
| Tamsin | Ensnaring Strike with her shot | Hunter's Mark | 0.28 |
| Tamsin | shoots with no mark | Hunter's Mark | 0.17 |
| Pip | mace | Sacred Flame | 0.37 |
| Pip | mace or Sacred Flame | Bless in round 1 | 0.25 |
| Brannoc | stabs or throws | running for the receipt | 0.30 |
| Hilda | Dodge | hammer | 0.17 |
| Hilda | thrown handaxe | walking up with the hammer | 0.14 |
| Corin | rapier with Bardic Inspiration | Vicious Mockery | 0.27 |
| Corin | Dissonant Whispers | Vicious Mockery | 0.30 |
| Sereth | Magic Missile | Fire Bolt | 0.14 |

### Reading it (provisional)
- **Sleep looks weak.** In about half the missions best play refuses the habit of casting Sleep on two or more foes and spends the slot on Magic Missile, or just uses Fire Bolt. Same direction as the older simulator found on 31 December (taking Sleep away saved hit points in 3 fights of 4). Check the engine's Sleep against the card before believing it.
- **Bless in round 1 is not worth Pip's turn** in these short fights (3 to 4 rounds): he does better attacking. Real tables cast it a lot.
- **Pip as a second front-liner.** His mace beats Sacred Flame often. Likely because he has armour class 17 and standing in the line takes attacks off weaker friends. Not a fault that I can see.
- **The vault's runner.** Brannoc often declines to run in round 1 and fights. The receipt is still almost never lost, because the fight is usually over before the end of round 4.
- **Corin** does better stabbing with an inspiration die or casting Dissonant Whispers than mocking.
- **Hilda** sometimes does better dodging or throwing than walking up: the habit of always closing is costly when she is hurt.

### Parties
- Best: Hilda, Tamsin, Sereth, Corin (0.86). Worst: Pip, Tamsin, Sereth, Brannoc (1.32) and Pip, Tamsin, Brannoc, Corin (1.31).
- The spread under best play is small: 0.86 to 1.32. Under table play it is 1.71 to 2.77. Most of the difference between parties in table play comes from the habits, not the heroes.

### Limits of this run
- 100 missions a party: a party's falls figure is good to about plus or minus 0.12, so most party differences here are within the noise. Only the no-Hilda group and the extremes stand out.
- Each pair of parties takes about 10 minutes, so a map is about 80 minutes.

## Run 3: the Mill on stricter best play (1 January, 04:15 to 05:20)

12 of the 15 parties, 100 missions each (K=8, SIG 1.5). The last three (Pip, Tamsin, Brannoc, Corin; Pip, Sereth, Brannoc, Corin; Tamsin, Sereth, Brannoc, Corin) were cut off by the 40 minute limit on a background job and are still to run. File: `1jan/mill-best-sig-K8-N100.jsonl`.

### Sleep corrected first
The engine took TWO turns off a foe that failed the first save, even when it passed the second. The card (kit-10.md S13, lantern.md) takes one: incapacitated through its next turn, then it saves again or sleeps. Fixed in `best.py` (`foe_turn2`). So Sleep was too STRONG in runs 1 and 2, and best play still passed it over. The Mill table-play file below predates the fix, so its figures flatter table play a little.

| Party | Table play: falls, lost | Best play: falls, lost |
|---|---|---|
| Hilda, Pip, Tamsin, Sereth | 1.09, 5% | 0.72, 1% |
| Hilda, Pip, Tamsin, Brannoc | 1.13, 4% | 0.76, 0% |
| Hilda, Pip, Tamsin, Corin | 1.04, 2% | 0.63, 0% |
| Hilda, Pip, Sereth, Brannoc | 1.05, 5% | 0.85, 1% |
| Hilda, Pip, Sereth, Corin | 1.03, 3% | 0.97, 0% |
| Hilda, Pip, Brannoc, Corin | 1.07, 2% | 0.75, 0% |
| Hilda, Tamsin, Sereth, Brannoc | 1.18, 7% | 0.68, 1% |
| Hilda, Tamsin, Sereth, Corin | 1.14, 5% | 0.81, 2% |
| Hilda, Tamsin, Brannoc, Corin | 1.06, 3% | 0.71, 0% |
| Hilda, Sereth, Brannoc, Corin | 1.22, 5% | 1.00, 1% |
| Pip, Tamsin, Sereth, Brannoc | 1.60, 12% | 1.11, 1% |
| Pip, Tamsin, Sereth, Corin | 1.95, 9% | 0.99, 0% |

### Reading it (provisional)
- **Same shape as the Dragon.** Best play 0.63 to 1.11 falls and 0% to 2% lost; table play 1.03 to 1.95 and 2% to 12%. The Mill is the easier map on both.
- **Sleep, with the card's rule: still passed over.** Chosen on 42% of the turns it was on offer; Magic Missile taken in its place 259 times in 700 Sereth missions (0.37 a mission). With one lost turn on a failed save and a second save to stay down, it is weak against three or four foes with 7 to 15 hit points. This now agrees with the older simulator, with the card checked.
- **The same departures repeat on a second map:** Pip's mace for Sacred Flame (0.19 a mission), Bless taken on only 25% of offers, Corin's Dissonant Whispers for Vicious Mockery (about 0.4), Hilda dodging (0.19) or throwing (0.09) rather than walking up, Tamsin's Ensnaring Strike for Hunter's Mark (0.27). Two maps agreeing makes these more likely real than noise.
- **Between fights:** the table habit kept in 82% of missions here (slots-first only 1%), unlike the Dragon (slots-first about 75%). The Mill hurts less, so there is less to heal.
- **One-use cards are barely used:** flash powder, oil and alchemist's fire 1% to 2% of offers; potions 3% to 12%.
- **Still out:** the Mill's own special rules, cover, height, hiding.

### Run 3 completed (1 January, 07:05 to 07:30): the last three parties
| Party | Table play: falls, lost | Best play: falls, lost |
|---|---|---|
| Pip, Tamsin, Brannoc, Corin | 1.59, 6% | 1.14, 0% |
| Pip, Sereth, Brannoc, Corin | 2.09, 9% | 1.15, 0% |
| Tamsin, Sereth, Brannoc, Corin | 1.93, 13% | 1.45, 3% |

All 15 parties are now in. Best play across the Mill: 0.63 to 1.45 falls, 0% to 3% lost. The party with neither Hilda nor Pip (Tamsin, Sereth, Brannoc, Corin) is the weakest on best play here (on the Dragon the weakest were two no-Hilda parties).

## Sleep counted (1 January, 09:10): Hilda, Pip, Tamsin, Sereth, table play, 2000 missions a map

| Per cast of Sleep | Dragon | Mill |
|---|---|---|
| Foes in the four squares | 2.25 | 2.31 |
| Fail the first save (lose their next turn) | 1.22 | 1.28 |
| Go on to fall asleep | 0.46 | 0.55 |

Clustering is not the limit: the engine picks the best four squares and catches two or three foes. The limit is the card: two saves (foes fail a save against 13 about 55% of the time), and damage ends it. A slot and an action buy about 1.2 lost foe turns and half a sleeper. Magic Missile for the same slot does about 10 sure damage, which drops a thug outright.

## Always-on picks, upgrades and loadouts on the Dragon (1 January, 09:57 to 10:10)

`best_flags.py`, table play, 400 missions for each of the ten parties a hero is in, with and without the one thing (same dice). File: `1jan/dragon-flags-table-N400.json`. A change smaller than about 0.05 falls is noise.

| Worth most (falls a mission) | Change |
|---|---|
| Tamsin, twin blades loadout instead of the bow | -0.45 |
| Tough on Corin | -0.35 |
| Tough on Brannoc | -0.31 |
| Tough on Hilda | -0.24 |
| Studded leather on Brannoc | -0.15 |
| Hilda's reinforced shield; Corin's studded leather; Tamsin's barbed arrows | -0.12 |
| Savage attacker on Hilda; Tough on Pip | -0.11 |
| Sereth's wand; Tough on Sereth | -0.10 |

| Worth nothing, or worse | Change |
|---|---|
| Mage Armor cast before the mission (Sereth) | +0.15 (it costs one of his two slots) |
| Brannoc's bow loadout | +0.08 |
| Hilda's axes loadout | +0.06 |
| Fleet-footed on Pip, Brannoc, Corin; Alert on Pip, Brannoc, Corin, Tamsin, Sereth; Pip's masterwork mace | 0.00 to -0.03 |

Reading it (provisional, table play only):
- **Tough is the strongest always-on pick at hero level 1** on the three heroes with 9 to 12 hit points: three more is a quarter to a third more. Candidate for "overpowered".
- **Alert and Fleet-footed do nothing measurable** here. Candidates for "underpowered", though the engine has no searching, chases or surprise, where they would matter.
- **Tamsin's blades at -0.45 is too big to believe yet.** Check the engine's blades loadout against her page before anyone acts on it.
- Mage Armor before the mission is a loss while Sereth has two slots.
- Once-a-fight and once-a-mission picks are not in this table: they need best play (slower), next.

### Bug check on Tamsin's twin blades (1 January, 10:10): no bug found
Engine against her page: shortsword +5 to hit, 1d6+3; the off-hand strike is her bonus action, 1d6 with no modifier, so it cannot be combined with Hunter's Mark. All as the page and SRD have it. The 0.45 fewer falls comes with only 1.8 fewer hit points lost (35.0 to 33.2): the party takes nearly the same damage, but a fourth body in the line (armour class 14, 12 hit points) shares it, so fewer heroes reach 0. A real effect of who stands where, not a damage fault. Joe, 1 January: no balance changes from these figures; likely short-lived past hero level 1.
