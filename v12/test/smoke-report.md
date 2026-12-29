# v12 smoke report: links and flow (29 December 2026)

Tested: branch rewrite-full, folder v12. The branch moved while the test ran (dfc0d14 at the start, 9dca32f at the end: maps reworded, a new look-up table in `lantern.md`, a new folder `maps-route`). Part A was run on both and gave the same result. The Dragon's Tax Bill map and its rating page did not change during the run. Line numbers are for 9dca32f. Part A by script. Part B by two AI agents (a Lantern and a table of four players), text only, no paid calls.

## 1. Result

The links check passed for every page Lantern uses in play, with a few leftovers on author pages and one stale reference in `stage-setup.md`. The game ran from setup to the end of the first fight (the ambush at Pennick's farm) in 59 Lantern replies, with no failed fetch and no stuck point. The one serious fault: the fight was run with the wrong foe numbers for a new Normal campaign.

## 2. Part A: link failures

97 pages checked (81 at the start of the run). All backticked file names on game pages exist. All heading pointers resolve (190 at the end of the run). All 23 pages in the `stage-setup.md` table fetch with curl, non-empty and identical to the branch. All 14 maps have the four PART headings in order, every rating page they name exists, and all 18 map files named on the campaign page exist.

| File | Line | What is wrong |
|---|---|---|
| `author/map-guide.md` | 144, 148 | Names `dev/GUIDE.md`, which is not under v12 |
| `author/map-guide.md` | 56 | Leftover old section number: "(section 4g)" |
| `author/map-guide.md` | 257 | Leftover old section number: "(section 8c)" |
| `stage-setup.md` | 249 | Leftover old reference: "The tips in A21 keep reminding them" |
| `play-challenge.md`, `play-adventure.md` | 10, 12 | Pointer "`lantern.md`, What players can say": the heading is "What players can say at any time". It resolves as a shortened name, not an exact one. The same line is copied into both test bundles |
| `stage-heroes.md` | 41 | A stray second page header in the middle of section 3 ("Part of the Lantern Table rules. The rules says when to read this page"), left from a merge |
| `maps/siege-lantern-tavern.md` | 208, 373 | Names no rating page. The page says so itself ("no rating page yet"), so this is a known gap, not a broken link |

The new folder `maps-route` (14 files) is not named on any game page, so Lantern cannot reach it; that may be intended. No "DM file", "Online files", "Appendix A", "Appendix B" or /lantern-table/main/ address anywhere in the game files. `author/map-guide.md` line 152 uses square brackets for a pattern (`maps/[map]-rating-[level]-[heroes].md`) where the other pages use angle brackets.

## 3. Part B: problems

| Reply | What happened | File most likely at fault | Suggested fix |
|---|---|---|---|
| 31, 37, 42, 48, 55 | Wrong foe numbers. A new Normal campaign should be at rating 900: the 888 row (big thug 15 hit points, two thugs 7 each, 1d6+1). Lantern used big thug 17, thugs 8, 2d4 ("M4 big thug Lynx C2 17/17 ... M5 thug Lynx B2 8/8"), and 2d4 for the trap. That is the 1000 row, and also the Normal row of the map's old "Fight tables by difficulty" | The starting rating is only in `stage-ending.md` line 31, which is not fetched until the mission closes. A new game has no save, and `maps/dragons-tax-bill.md` line 355 says the difficulty tables are "not used when the save has a party rating", so Lantern fell back to them | State the starting rating where a new game will read it (`stage-setup.md` or `campaign-normal.md` and its two sisters, or `lantern.md`, Starting a fight), and say a new game uses it. Then remove the old difficulty tables from the maps or mark them never used |
| 15 | Lantern fetched `stage-setup-widgets.md` (24,627 characters) with no widget tool | `stage-setup.md` line 27 says fetch it only with a widget tool, but line 206 (the plain-text fallback) needs "the One person can set the table paragraph from that page" | Copy that one paragraph into `stage-setup.md` |
| 33 | The map's find "card 23, Flash powder" could not be handed over: Hilda had taken card 23 at hero creation and the kit has one copy. Lantern improvised a blank card ("Write 40, Flash powder"), and read "difficulty 12" aloud as card text | `maps/dragons-tax-bill.md` line 200 against the kit pool in `stage-heroes.md`; no rule in `kit-10.md` for a card that is already out | Add a rule for a printed card already in play (blank card, or a swap), or change the find |
| 59 | The fight ended with Hilda down and not yet stable. The rules only say stable heroes get up on 1. Lantern made up a step: "Pip, steady her with your healer's kit? Lantern, yes or no?" | `lantern.md` line 537, Going down | Say what happens to a hero still on death saves when the fight ends |
| 42, 55 | The big thug did plain row damage. `lantern.md` line 452 says "A big one ... does 1 more damage". It is unclear whether the map's "big thug" is a "big" foe; the rating row gives him the same damage as the others | `lantern.md` line 452 against the rating page wording | Say that the plus 1 is only for a foe the row marks big, or rename one of them |
| whole game | Kit finds: `lantern.md` line 361 says their spots were fixed "(`stage-base.md` says how)". A new game never fetches `stage-base.md`, and Lantern did not. No kit find came up in this short run, so it could not be seen whether any were picked | `lantern.md` line 361, `stage-setup.md` pages table | Move the placing rule to a page a new game holds, or tell a new game to fetch `stage-base.md` |
| 35, 36 | The ambush was given away before it happened: "Find ... monster tokens M3, M4, M5, M6 and M7" then "Keep M4, M5 and M6 to hand" | `lantern.md`, Laying an area: step 2 (name every token to fetch) against "never pre-place hidden ones" | Say that tokens for hidden foes are asked for only when they appear |
| 17 | Loadout question asked without the roll request. `stage-heroes.md` section 4 line 1 says the loadout reply ends with the request for the roll; step 0 says ask for it after the answer | `stage-heroes.md` | Make the two agree |
| 26 | Opening ran to about 11 sentences; the rule for a new game's first mission is 6 to 8 | Lantern, not a file | None needed |
| 12 | Three adventures offered "at random" with no dice rolled | `stage-setup.md`, question 5 | Minor. Say how to pick if it matters |
| 39 | Free Hunter's Mark used with nothing for the player to write | Minor | None needed |

Nothing else went wrong on the list of checks. Setup asked every question in order, one a reply. Hero creation completed for all four heroes. All 19 turn prompts had the hero's name and four lettered options. Tips ran 1 to 14 in order (skipping only ones that did not fit), then began again at 1. Every fight reply (37 to 58) ended with a STATE line that matched the story. Every round had a round call. Foe tokens were named with squares at the start. A DICE line followed every roll. No armour class or bonus was said aloud. Every players' message in play had "Lantern" in it, so the silent-reply rule was not tested.

## 4. Counts

- Lantern replies: 59 (setup 1 to 15, welcome 16, hero creation 17 to 25, opening and first area 26 to 33, journey 34 to 37, fight 37 to 59).
- Pages fetched: 14, all from the right address, none failed. `lantern.md`, `stage-setup.md`, `campaign.md`, `kit-10.md`, `play-challenge.md`, `campaign-normal.md`, `maps/dragons-tax-bill.md`, `maps/dragons-tax-bill-rating-1-4.md`, `stage-heroes.md`, four hero pages, `stage-setup-widgets.md`.
- Replies that only answered "Lantern, continue": 8 (17, 20, 22, 24, 26, 35, 36, 37). Three of them are the tile, find and place steps of laying the farm.
- The fight: 4 rounds, two heroes dropped to 0 hit points (Sereth, healed; Hilda, still down at the end), all three foes knocked out.

## 5. The three most important fixes

1. Put the starting party rating (900 on Normal) on a page a new game reads before its first fight, and retire the old difficulty tables in the maps. Until then every new game's first fights use the wrong row.
2. Move the "One person can set the table" paragraph into `stage-setup.md`, so a text-only game does not fetch the widgets page.
3. Fill the two rule gaps a table will hit early: a hero still down when a fight ends, and a map find whose printed card is already in a hero's hands.
