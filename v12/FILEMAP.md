# File map: what Lantern can read today (level1, commit 515cbb2)

Sizes in characters. About 2.65 characters make one token on these files.

| File | Size | When it is loaded | Notes |
|---|---|---|---|
| `dm/lantern-table-dm.md` | 140,132 | Every reply (play part); setup part until play starts | Draft 1 of v12 already here: 140,132 against 199,300 on level1 |
| `rules/play-adventure.md` | 6,619 | Every reply, Adventure games | Cites old section numbers. Holds the tips list and what a player may choose |
| `rules/play-challenge.md` | 4,798 | Every reply, Challenge games | As above, plus all Fate token rules |
| `kits/kit-10.md` | 20,188 | Every reply (faces, deck, spell cards) | Face grids are only needed when laying areas; deck and spells on most turns |
| `campaign.md` | 38,948 | Setup, base visit, ending | Put away during play in the app. Holds story, kit finds, pool, scripts, handback |
| `campaign-easy.md` | 4,384 | Setup, base visit, ending | One of three, by difficulty |
| `campaign-normal.md` | 5,392 | Setup, base visit, ending | One of three, by difficulty |
| `campaign-hard.md` | 5,836 | Setup, base visit, ending | One of three, by difficulty |
| `rules/camp-act-1.md` | 2,812 | Base visit at steps 1.1 to 1.3 | Changes to the visit steps for a campfire |
| `rules/camp-act-3.md` | 1,976 | Base visit at steps 3.1 to 3.3 | Changes to the visit steps for a camp |
| `rules/hero-creation.md` | 14,921 | New game only, once | Steps and kit pools |
| `rules/hero-brannoc.md` | 2,272 | New game only, heroes in play |  |
| `rules/hero-corin.md` | 2,829 | New game only, heroes in play |  |
| `rules/hero-hilda.md` | 2,136 | New game only, heroes in play |  |
| `rules/hero-pip.md` | 2,105 | New game only, heroes in play |  |
| `rules/hero-sereth.md` | 2,104 | New game only, heroes in play |  |
| `rules/hero-tamsin.md` | 2,506 | New game only, heroes in play |  |
| `rules/level-up.md` | 16,158 | Only when a level-up is due |  |
| `rules/picks-brannoc.md` | 3,024 | With the level-up page, heroes in play |  |
| `rules/picks-corin.md` | 2,835 | With the level-up page, heroes in play |  |
| `rules/picks-hilda.md` | 3,091 | With the level-up page, heroes in play |  |
| `rules/picks-pip.md` | 2,831 | With the level-up page, heroes in play |  |
| `rules/picks-sereth.md` | 2,689 | With the level-up page, heroes in play |  |
| `rules/picks-tamsin.md` | 3,221 | With the level-up page, heroes in play |  |
| `map-guide.md` | 32,269 | Only when a mission has no map file; also the authoring guide | Mixes rules for Lantern with instructions for map authors |
| `rules/new-game.md` | 24,008 | Never (not in the DM file's fetch table) | Superseded by hero-creation.md and the hero pages. Dead for Lantern |
| `kit.md` | 31,350 | Never by Lantern | The players' printed kit, used as the test players' brief. Not a Lantern file |
| `rules/app.md` | 7,235 | Never by Lantern | The app's own screen words |

## Map files (18), total 528,252

Loaded when the mission is chosen. In the app, cut at play start to the sections needed in play. All 18 share one section order (Synopsis, Hook, Opponent, Opponent numbers, Combat difficulty, Fights, Party rating, Clock, Start, Areas, Links, Twist, Exits and rewards, Loot, Mission information, The longer nights, Kit check, App).

| Map | Size | Rating pages |
|---|---|---|
| `maps/brambleford-well.md` | 13,937 | 0 (0) |
| `maps/clockwork-informant.md` | 34,451 | 1 (11,639) |
| `maps/dragons-tax-bill.md` | 33,641 | 2 (19,007) |
| `maps/giants-pantry.md` | 44,017 | 6 (82,740) |
| `maps/goblin-market.md` | 28,770 | 2 (22,480) |
| `maps/library-lost-things.md` | 41,624 | 6 (138,324) |
| `maps/mole-kings-mine.md` | 34,631 | 5 (64,607) |
| `maps/pirates-of-the-duck-pond.md` | 28,652 | 2 (21,634) |
| `maps/runaway-wedding-cake.md` | 28,774 | 2 (21,196) |
| `maps/scarecrow-strike.md` | 11,180 | 0 (0) |
| `maps/siege-lantern-tavern.md` | 49,444 | 0 (0) |
| `maps/smugglers-key.md` | 11,344 | 0 (0) |
| `maps/talking-map-shop.md` | 31,068 | 3 (40,430) |
| `maps/the-ridge.md` | 32,792 | 2 (27,456) |
| `maps/thornwick-mill.md` | 30,959 | 2 (19,740) |
| `maps/valley-road.md` | 32,603 | 2 (27,817) |
| `maps/wake-at-crowfoot.md` | 29,195 | 2 (19,633) |
| `maps/wizards-lost-familiar.md` | 11,170 | 0 (0) |

## Rating pages (37), total 516,703

One per map, hero level and party size. Written by the simulator scripts in `dev/sim`. Lantern uses one page a mission and, per fight, the one row at or below the party rating. In the app only three rows a fight are kept.

## First findings

- Loaded on every reply in play: the play part of the DM file, one play page, the kit page, the cut map file and a few rating rows. These are where size matters.
- Four maps have no rating page: Brambleford Well, Scarecrow Strike, Smuggler's Key, Wizard's Lost Familiar. Joe has ruled them out of the pool.
- `rules/new-game.md` is dead for Lantern. `kit.md` and `rules/app.md` are not Lantern files.
- The kit page's headings still carry DM section numbers (6l, 8, 8a).
- The play pages, hero creation page and maps cite DM section numbers that no longer exist in v12.
- `map-guide.md` serves two readers: Lantern building a map mid-game, and a person authoring one.
