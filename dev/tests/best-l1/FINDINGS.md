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
