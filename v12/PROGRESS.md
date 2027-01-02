# Lantern Table v12: full rewrite, working log

This folder is a new set of game files, written from scratch on branch `rewrite-full`. Nothing outside `v12/` is changed. Source: branch `level1` at commit 515cbb2 (28 December 2026).

**Standing routine (30 Dec, Joe: "This needs to happen every time").** Before and after every AI-to-AI run, follow `v12/author/test-routine.md`: forecast first, log the start, review, simulator check round by round, proven cause only, calibration rules, report.

## The brief (Joe, 28 December 2026)

- Goal: lower API cost per game. Thinking is about 40% of the bill; re-reading about 37%.
- Rewrite everything Lantern can read, and the documents that say how to make those files (map guide, dev guide, templates). "Almost everything in the project is up for grabs."
- Treat it as a new project. Copy, never delete: old files stay where they are.
- For every file: is it needed; is anything in it said elsewhere (one home for each rule); is it short, tabled and written for an AI reader; is it loaded only at the stage that needs it.
- The DM file carries only what is needed on every reply. The rest moves to look-up files loaded at natural breaks (setup, base visit, play start, fight start, ending), never fetched mid-scene.
- Clashes not covered by the 17 rulings: decide, apply everywhere, log in CLASHES.md for Joe to overturn.
- Maps: layout and wording only. Same story, fights, numbers, rewards.
- Say "campaign step" or "hero level", never bare "level". No em dashes. British English.
- No paid API runs. No changes to `level1` or `main`. Nothing here is measured until Joe runs the free micro tests.

## What the tests showed (all on Sonnet 5.6, low effort, Claude Code micro tests)

- Shortening the DM file (199k to 140k characters) cut each call by about 19,000 tokens and did not change thinking.
- Thinking goes on: choosing the next hero's options and reopening them (about 40%); rebuilding facts written nowhere, such as foe hit points, positions, turn order, whether tokens were placed (about 30%); re-deriving a card rule (about 10%); choosing the tip (about 10%); the dice sum (about 5%).
- "Joe's route" (below), added at the end of the instructions: 25% to 39% less thinking, 0 real mistakes in 15 fight-start replies, and every reply took the same path.
- A short "go straight to the reply" note: 41% to 58% less thinking, but 3 real mistakes in 15 fight-start replies. Possibly fine for exploring turns; not proven.
- App-supplied table state: about 35% less thinking on one moment. A list of the hero's legal moves added little. Full move lists are not workable.

## Joe's route (the spine of the play rules)

Go through these once, in order, a line or two each, never back to an earlier step:
1. Settle what the player chose: target, the roll's total against the number needed, damage, new hit points.
2. Each foe that acts before the next hero: who it goes for, where it moves, the result.
3. The next hero: their square, who is beside them, what they hold and can still use.
4. Their options: the first four that are legal and different (an attack, a spell or card, a safe move, something for a friend or the scene). No comparing or ranking. Change one only if it is not legal.
5. A fact you are unsure of: take the last value said in the game. Do not rebuild it.
6. A rule you are unsure of: take the card's words, decide once.
7. The tip: the next on the list that fits and was not the last given. No counting.
Then write the reply.

Design consequences: give every fact Lantern rebuilds one fixed home (a short state line Lantern keeps, or the app supplies); state card rules that caused doubt outright; make the tip mechanical or hand it to the app; dice already rolled stand.

## Joe's 17 rulings (28 December 2026), short form

1 Adventure mode has no Fate tokens. 2 No "Corrected" on a repeat. 3 Foe rolls told as results only. 4 Attack on an unaware foe: whole option, then initiative; on a watching foe: movement, initiative, attack on the hero's turn. 5 No five-sentence limit on arriving at the base. 6 Stop line, then new-faces question, then the visit. 7 Tip is an optional last part. 8 A defined fight reply shape, with room for story. 9 Check for traps: within 4 squares as the crow flies. 10 At most 3 magic items, 4 with Item lore. 11 Scorecard sums go to the app later; prices with the kit page until then. 12 Kit and injury lines out of the scorecard. 13 Parties are 3 or 4 heroes only. 14 Hidden finds and traps both 12/13/14. 15 A player's own idea just has its time added. 16 One word per thing; one option-count table. 17 Old-save and old-map rules removed. Also: four maps with no rating page (Brambleford Well, Scarecrow Strike, Smuggler's Key, Wizard's Lost Familiar) stay out of the pool. Shield's new armour class is used but not said aloud (my call, to confirm).

## Stages

| # | Stage | State |
|---|---|---|
| 1 | Inventory: every file, size, when loaded, what it duplicates. Write FILEMAP.md | done |
| 2 | Design the new file set and load points. Write DESIGN.md | done |
| 3 | Core play rules (the every-reply file), built on the route | done (draft) |
| 4 | Stage files: setup, hero creation, level-up, base visit, ending and save | done (carried over and re-homed; only the ending is reworded) |
| 5 | Play pages, kit page, campaign pages | done |
| 6 | Map template, then all 18 maps to the template (script plus checks) | done |
| 7 | Rating pages: new layout by script, numbers unchanged | done (copied; references only) |
| 8 | Authoring guides: map guide, dev guide sections that describe file formats | done |
| 9 | Cross-file check: clashes, dead references, duplicates. Write CLASHES.md and MOVED.md | done |
| 10 | Morning report for Joe, and the first tests to queue | done |

## Log

- 28 Dec, first pass. Folder created. Draft 1 of the DM file (v12 draft 1, at `dm/lantern-table-dm.md` on this branch) is the starting material for stage 3. Rating pages are generated by `dev/sim` (pages2.py and others): their layout change must also go to the generator, which Joe's other chat owns, so list it in MOVED.md.
- 28 Dec, first pass. Stage 1 done: FILEMAP.md. Maps are uniform (same section order in all 18), so stage 6 can be scripted. kit.md and rules/app.md are not Lantern files; rules/new-game.md is dead.
- 28 Dec, first pass. Stage 2 done: DESIGN.md (file set, load points, the cost arithmetic: re-reading is cheap, thinking is dear, so split only big never-in-play blocks).
- 28 Dec, first pass. Stage 3 draft done: `lantern.md` (54,800 characters, 14 sections, ends with the route) and `route.md`. Built by `build/make_lantern.py` from the draft-1 play rules, so edits to lantern.md should be made in the script's source or after freezing the script. New in it: STATE line (section 4), card rulings table (section 7), dice already rolled stand (section 8), tips by counter (section 12), pages and stages (section 13). Look-ups (tiles, features, tokens, injuries) are NOT in lantern.md: they go to `kit-10.md` in stage 5. The ending, scorecard and save go to `stage-ending.md` in stage 4 (source: Part 2 of dm/lantern-table-dm.md on this branch). Setup, heroes, base: source is Part 3 of the same file (already has rulings applied) plus rules/*.md.
- Decisions to log in CLASHES.md at stage 9: STATE line; tips by counter (replaces vital/other alternation and retire-after-use-twice); Shield number not said aloud; Hard adds 2 only to difficulties Lantern sets; "To find" place needs no roll; no reaction question when it cannot change the result; fights built only from the rating page; rating pages copied unchanged; hero page and picks page merged per hero; camp pages merged into stage-base.md; four unrated maps kept aside in maps/aside/.
- 28 Dec, first pass. Stage 4 done by `build/make_stages.py`: stage-setup.md, stage-setup-widgets.md, stage-heroes.md, heroes/*.md (hero page + picks page merged), stage-levelup.md, stage-base.md (camp pages merged in), stage-ending.md. All old section numbers and 'Online files' references replaced by file and heading names. These load-once pages are carried over with rulings applied and joins fixed, not reworded line by line: low cost value, so left for a later pass. Pages are found by one base address plus a name (log as a decision: the old rule was never to build an address).
- 28 Dec, first pass. Stage 5 done. play-adventure.md and play-challenge.md rewritten by hand (tables; tips as one ordered list of 14 for the counter rule; removed 'a coin on Easy' and 'a hero playing alone', which clashed with rulings 1 and 13). kit-10.md built by `build/make_kit_campaign.py`: kit intro, then tiles, square properties, features, tokens, injuries (moved from the DM file), faces, deck, spell cards. campaign.md: addresses replaced by file names, 'Built on' column dropped from the pool (author's note, not for Lantern), 'What the save records' dropped (duplicate of the save in stage-ending.md). The four unrated maps were already out of the pool. Siege of the Lantern Tavern and Clockwork Informant are Draft. Campaign tables copied.
- Still to reword by hand in a later pass: campaign.md body (only references fixed).
- 28 Dec, first pass. Stages 6 and 7 done by `build/make_maps.py`. All 18 maps moved to four parts: 1 Before play (synopsis, hook, start, mission information, app), 2 In play (everything else, original order), 3 The ending (exits and rewards), 4 Author notes (combat difficulty, kit check, and for rated maps the Easy/Normal/Hard fight tables, which are not used when the save has a party rating). The Fights intro and the Party rating steps are replaced by short uniform text; expected loot kept word for word. Script check: no original line lost in any map. The in-play part is about two thirds of each file. Four unrated maps are in maps/aside/. 37 rating pages copied with references updated only (the simulator writes them).
- Decision to log: difficulty fight tables moved to author notes for rated maps. Siege of the Lantern Tavern has no rating page, so its tables stay in play.
- 28 Dec, first pass. Stage 8 done. author/map-guide.md: the old map guide with its 'What a map file holds' section rewritten for the four-part layout and references updated (the rest carried over: it is long, and is about sizing fights with the simulator, which Joe's other chat owns). author/file-formats.md: new, the writing rules and the file list. dev/GUIDE.md is not copied: sections 4 and 5 (party rating, step raise) and 8 (building a map by hand) will need their file names and section references updated by whoever owns the simulator.
- From here on edit v12 files directly; the build scripts are a record only. (make_lantern.py reads the draft DM file, so do not re-run it after hand edits to lantern.md.)
- 28 Dec, first pass. Stage 9 done. Script check across all v12 files: no old section numbers, no 'DM file', no main-branch addresses, no dead file names, no leftovers against rulings 1, 2, 5, 13, 14, 17. CLASHES.md (20 decisions, 4 open points) and MOVED.md written. test/ holds a ready bundle for The Dragon's Tax Bill (120,900 characters against about 227,000 for the old DM file plus pages) and the commands.
- Honest limits: lantern.md is draft 1's play rules re-ordered with the new parts added, not a second line-by-line rewrite. Stage pages, campaign.md and the map guide are carried over with references and rulings fixed. Maps are re-ordered, not reworded. Nothing is measured.
- 28 Dec, first pass. Read-through of lantern.md sections 1 to 7 found and fixed: the turn prompt's shape had been lost with the old 'reply step by step' section (now at the head of Options, and the reply order is in the route); two stale pointers; two card rulings I had over-stated (scroll, potion). Sections 8 to 12 were not re-read tonight. Test bundles rebuilt. Stage 10: report given to Joe in chat.
- Next, with Joe: start the watcher, run test/README.md's six commands, read thinking and mistakes, then a second line-by-line pass of lantern.md sections 8 to 12 guided by the thinking logs.

## Correction (28 Dec, 23:20)

The first pass above took about 35 minutes of real time, between 22:10 and 22:45 on 28 December. The clock times I had written against the log entries were guesses and were wrong; they have been removed. The "morning report" was given at 22:45, not in the morning.

Joe asked for a complete rewrite and a review of every file. The first pass re-homed and re-ordered most files by script and rewrote only lantern.md, the two play pages and the ending page. That was my own narrowing of the brief, on the grounds that load-once files save little money. Joe did not ask for that trade-off. The second pass below does the job as asked.

## Second pass: read every file in full and rewrite it

Rules for this pass:
- Read the whole file before changing it. No script-only moves.
- Rewrite for the reader set out in author/file-formats.md: facts stated outright, one home for each rule, tables for cases, numbered steps for order, short sentences, one word for one thing, no rule repeated from lantern.md.
- Maps: wording and layout only. Every number, square, card number, token, name, script line in quotation marks, reward and difficulty must survive. After each map, run a check that compares these between the old and new file, and fix any difference.
- Log every conflict found in CLASHES.md under "Found on the second pass", with the file and what was decided.
- Commit after every file or small group. Log real times only (use `date -u`).

| # | Group | Files | State |
|---|---|---|---|
| R1 | lantern.md sections 8 to 12 | 1 | done 28 Dec 23:21 UTC: read in full, 7 edits, clashes 21 to 25 |
| R2 | kit-10.md: deck and spell cards as tables; faces checked | 1 | done 28 Dec 23:22 UTC: read in full. Deck rewritten as four tables with every card's effect and value (all 36 printed values checked against the old list by script); spell table split into who has it and what it does (34 rows); intro trimmed; tile grids left exactly as printed. Clashes 26 to 29 |
| R3 | Maps: Parts 2 and 3 (in play, ending) | 18 | DONE 29 Dec 00:47 UTC. All 18 read in full and rewritten by hand, each checked by assemble_map.py |
| R3b | Maps: Part 1 (synopsis, hook, start sheet, mission information, App block) | 18 | DONE 29 Dec 00:48 UTC. All 18 read. They were already short and in a fixed shape, so little changed: the copied mission-information rule replaced by a pointer (clash 51), headers say hero level and match the rating pages (clash 50). Start squares checked against Part 2 for the six opening maps: no clash |
| R4 | stage-heroes.md, stage-levelup.md, heroes/*.md | 8 | DONE 29 Dec 00:58 UTC |
| R5 | campaign.md and the three campaign tables | 4 | DONE 29 Dec 01:03 UTC |
| R6 | stage-setup.md, stage-setup-widgets.md, stage-base.md, stage-ending.md | 4 | DONE 29 Dec 01:10 UTC |
| R7 | author/map-guide.md, author/file-formats.md | 2 | DONE 29 Dec 01:13 UTC |
| R8 | Rating pages | 37 | DONE 29 Dec 01:14 UTC. Checked, not rewritten: they are the simulator's output |
| R9 | Final cross-check, rebuild test bundles | - | DONE 29 December 2026, 01:18 UTC |
| R10 | Read the smoke test's report (a separate session, started 28 Dec 23:59 UTC: 'Lantern Table v12 link and flow test'. It may have pushed v12/test/smoke-report.md: run `git pull --rebase` before every push from now on and look for that file). Fix what it found | | to do |
| R11 | Check the whole job against Joe's brief (below) before reporting. Fix or list every gap. Schedule more sessions if work remains | - | DONE 29 December 2026, 01:18 UTC |

### How a map is rewritten in the second pass (the model is maps/dragons-tax-bill.md)

1. Read Parts 2 and 3 in full (`awk '/^# PART 2/{f=1} /^# PART 4/{f=0} f' v12/maps/<map>.md`).
2. Write the new Parts 2 and 3 by hand to /tmp/maps/<map>.p2.md:
   - Opponent numbers: one table for all opponents (a hero level column if the map has more than one), a Nature table, a "Not opponents" table. Drop the paragraph explaining To hit, Saves and Damage. Drop "attacks the nearest hero every turn" where it only restates the rule; keep anything that differs from it.
   - Fights: a token and square table for each fight; special rules as a table or short bullets; ways past an optional fight as a table.
   - Party rating: a table of pages, the two-sentence row rule, expected loot as the final figures only.
   - Clock: a setting and deadline table; a table of the times special to this map (not the usual fight, search and conversation times).
   - Areas: Lay line, the scene paragraph, then one two-column table: Trap, Way on, To find, Nothing.
   - Links: a table. The shard or location: a table for ordered places, bullets for scripts.
   - The map's own kit find as its own short section. The Loot table moves to Part 4 (values are on the kit page).
   - Author notes found in play (simulator statistics, "start 2 to 3 squares apart", what used to be on the map) move to Part 4 under "Notes moved out of play".
   - Never change a number, square, card, token, name, difficulty, reward or a line in quotation marks.
3. Assemble (keep the file's head and Part 1; replace Parts 2 and 3; keep Part 4 and add the notes and Loot table) and run `mapcheck.compare(old, new)`. Explain every LOST item or put it back. Squares, cards, dice and quoted lines must not be lost except true duplicates.
4. Log anything that conflicts with lantern.md in CLASHES.md.

Dragons result: Parts 2 and 3 went from 24,818 to 21,107 characters. Check: no card, dice or quoted line lost; one duplicate square mention and eight duplicate numbers removed (the "Level 1" column, "Move 6 squares" said four times, "2 to 3 squares" said twice).

## Joe's brief, gathered in one place for the R11 check (his words, 28 December)

1. "I want to ensure that the rules are precise, clear, efficient... we want the same route to be followed. And we want the AI to get there with as little thinking as possible."
2. "The goal here is to bring down API costs per game."
3. "What I want is a COMPLETE rewrite. Look at everything and try and work out if files are even needed, try and make them more efficient, ensure duplication isn't listed over different files... there's probably a lot of stuff that can be ported from the main DM files into other lookup files so the overall load is smaller (the DM file only calls what it really needs)."
4. "You need to provide Lantern with a structure about how to think about each turn."
5. "Rewrite all the reference files and check for conflicts. Apply the same 'thought process' to everything... check everything that the DM has access to, to see if there are any improvements to be had."
6. "With the pages which are created e.g. reference pages, map files etc there is another file saying how to make these files... we'll need to get them replaced as well. Basically almost everything in the project is up for grabs."
7. Files: free to restructure, "copy as opposed to delete... think of this as an entirely new project written from scratch". Clashes: decide and log. Maps: layout and wording only.
8. "Check the brief again and ensure that you've completed it and there isn't anything obvious I'm going to point out to you again. Schedule more tasks if needed."
9. "A single AI to AI test run (in another window) which will just check all the links and everything is working."
10. Earlier, still standing: dice and damage rules in one place, ready for the app to take over; 17 rulings applied; search online before saying something cannot be done; cover every file, do not narrow the scope; no bare "level"; no em dashes.

Things Joe has had to point out, so check each is truly closed: only the DM file was rewritten; thinking was not measured; files re-homed but not read; "No" against rewriting in the file table; log times invented.

- 29 Dec 00:08 UTC. All six opening maps done (dragons, goblin, cake, pirates, crowfoot, thornwick). They share one template, so the same table shapes fit. The remaining maps (the-ridge onwards) are for higher hero levels and may have multi-row opponent tables, waves and special sections: read each with care, keep a hero level column in the opponent table. Also added to lantern.md: 'Which part of the map file to use, and when' (Joe asked whether maps and other pages have a 'how to process this'). When doing R4 to R6, check each stage page opens with its own short order of steps (stage-base has steps 1 to 6; stage-ending parts 1 to 9; check stage-setup, stage-heroes, stage-levelup say plainly what to do first, next, last).

- 29 Dec 00:10 UTC. Joe: keep both map versions and let the micro tests pick. Version A = v12/maps/ (plain look-up; 'which part to use' table in lantern.md). Version B = v12/maps-route/ (the same maps with a numbered 'How to use this page' route at the head of Part 2 and a 'Used at step N' line under each section; built by v12/build/make_route_maps.py, never edited by hand). RE-RUN make_route_maps.py then make_bundle.py after every map rewrite. Test bundle for B: v12/test/bundle-dragon-4-maproute.md (lantern.md without the look-up table). My reading of 'my version' is to be confirmed by Joe. Add to the micro tests: the three moments with bundle-dragon-4-maproute.md against bundle-dragon-4.md.

- 29 Dec 00:12 UTC. the-ridge done: 23,392 -> 20,418. Lost only repeats (the 'Level 2' column and stray 'Level 2' lines, two cross-references to F2 and F3). Ranged rule removed from Nature lines (it is in lantern.md); 'Links between levels: None' folded into the Areas intro; the riddle and the trap rules became tables. Rows with no find are labelled 'Nothing'. Next: valley-road.

- 29 Dec 00:15 UTC. valley-road done: 22,786 -> 19,893. Lost only the 'Level 2' column and stray 'Level 2' lines. The dusk times moved from The longer nights to the Clock section. 8 of 18 maps done. Next: talking-map-shop (hero level 3 onwards: expect bigger opponent tables).

- 29 Dec 00:18 UTC. talking-map-shop done: 21,526 -> 19,113. Lost only repeats ('Move 6 squares' on each foe, now said once; stray 'Level 3' lines). For maps with several hero levels the opponent numbers are two tables: one of token, attack and attacks a turn; one of opponent by hero level. Use the same for library, clockwork, giants-pantry, mole-kings-mine. 9 of 18 done. Next: library-lost-things.

- 29 Dec 00:22 UTC. library-lost-things done: 21,903 -> 19,210. Lost only repeats and the empty 'Level N' headings. Two clashes found and decided (33 swarms falter or fight on; 34 wrong blank-card example). Waves and summoning are now When/What tables. 'only where the table says so' now reads 'only where the rating row says so'. 10 of 18 done. Next: clockwork-informant (Draft).

- 29 Dec 00:25 UTC. R10 DONE. The link and flow test reported (v12/test/smoke-report.md): links fine on play pages; game ran setup to end of first fight in 59 replies with no failed fetch; one serious fault (wrong foe row in a new game). Fixed: clashes 35 to 42, plus leftovers (A21, section 4g, section 8c, stray header in stage-heroes, 'What players can say at any time' pointers, square brackets in map-guide, dev/GUIDE.md marked as outside v12). NOT fixed, for Joe: three adventures 'at random' with no dice (minor); the siege has no rating page (known); maps-route is not reachable from game pages (intended: it is the test version). Not tested by the smoke run: anything after the first fight, the silent-reply rule, the base visit, level-up, the ending. Consider a second smoke run after R9 covering a mission close and a base visit. Clockwork-informant was read at this wake but NOT rewritten: do it next (read again). Note for it: the map restates the Ranged and Pack hunter rules in full (remove), has 'For 3 heroes, and at levels 3 and 5, this map is not sized yet' three times (say once, in Party rating), and a crossbow toy foe that shares the tin soldier's numbers.

- 29 Dec 00:29 UTC. clockwork-informant done: 26,190 -> 23,134. Lost only repeats ('Move 6 squares' per foe, the 'not sized yet' line said three times, stray 'Level 4' lines, the Ranged and Pack hunter rule paragraphs). The thirteenth stroke is now a When/What table. 11 of 18 done. Next: giants-pantry. Joe agreed the effort plan (low and medium compared, hard moments moved to medium): see v12/test/README.md.

- 29 Dec 00:32 UTC. giants-pantry done: 27,001 -> 24,131. Lost only the stray 'Level N' lines. Grumbold stirs, Getting across, Settling the cat and Settling Grumbold are now tables. Clash 43 (Handle Animal). 12 of 18 done. Next: mole-kings-mine, then siege-lantern-tavern, then the four in maps/aside.

- 29 Dec 00:35 UTC. mole-kings-mine done: 22,182 -> 19,490. Lost only repeats: every opponent table had the hero level 3 row twice (removed), 'Move 6 squares' per foe, stray 'Level N' lines. The bargain and the crown are tables. 13 of 18 done: every map in the pool except the siege. Next: siege-lantern-tavern (Draft, no rating page, keeps its difficulty tables: read with extra care; its fights still come from its own tables, so the 'never used in play' retitle from R10 must NOT apply to it: check), then the four in maps/aside.

- 29 Dec 00:40 UTC. siege-lantern-tavern done: 41,562 -> 40,722 (hardly shorter: the gain is order, not size). Only loss: square Seal A1, on purpose (clash 44). Four clashes decided (44 to 47). New opening table 'How this map differs from every other'. The Smother's turn is now an ordered table (move; gaze or crush; one action). Part 4's line corrected for this map. Version B of the siege is the same file as version A (make_route_maps.py skips it). ALL 14 MAPS IN THE POOL ARE DONE. Next: the four in v12/maps/aside (brambleford-well, scarecrow-strike, smugglers-key, wizards-lost-familiar): they are out of the pool and unrated, so give each one careful pass with the same layout, then R4.

- 29 Dec 00:44 UTC. maps/aside: brambleford-well done (11,062 -> 9,574) and scarecrow-strike done (8,372 -> 7,510). Nothing lost; the 1 and 2 hero rows of Brambleford's fight tables moved to its author notes (ruling 13, clash 48). These four are older-format maps (hero levels 1 to 6 in the tables, no rating page, no traps, no Nature lines, scarecrow has no Fights section): layout only, and each map's Part 4 notes now list what a rebuild still needs. Next: smugglers-key and wizards-lost-familiar, then R4.

- 29 Dec 00:45 UTC. R3 DONE: all 18 maps read in full and rewritten by hand (14 in the pool, 4 in maps/aside). smugglers-key 8,404 -> 7,719; wizards-lost-familiar 8,431 -> 7,472; the only loss in each is the 'never less than 2' explanation of To hit, which is a rule in lantern.md. Both still place card 35, Scroll of Revival (noted in their Part 4 for the rebuild). NEXT: R4 (stage-heroes.md, stage-levelup.md, heroes/*.md): read each in full, rewrite by hand, make each open with a plain order of steps, point the tier pool's Alchemist's fire entry to the kit page, check every number against the old file with a script before saving.

- 29 Dec 00:48 UTC. R3b done (see table). NEXT: R4 stage-heroes.md (18,186), stage-levelup.md (18,093), heroes/*.md (about 5,400 each).

- 29 Dec 00:52 UTC. R4 part 1: stage-heroes.md rewritten by hand, 18,186 -> 15,199. Now opens with 'Hero creation, in order' (three steps), then one hero reply by reply, the pools, pick entries as a table, and facts about every hero. Check against the old file: the only losses are the 16 card effects (all confirmed on kit-10.md, The deck, with the same numbers; thrown-flask range is on kit-10 line 'A thrown flask'), the doubled quotes of the two commands, and 'Step 0'. Clashes 52 and 53. NEXT: stage-levelup.md (18,093), then the six hero pages.

- 29 Dec 00:55 UTC. R4 part 2: stage-levelup.md rewritten by hand, 18,093 -> 15,998. Opens with 'The level-up, in order', then the four steps for one hero, a table per hero of what each hero level gives, the numbers that change at hero levels 4 to 6, the pools as one table, and class features as one table. Check: losses are the second copy of each spell card id, the pool entry numbers (now one column), the copied pool-roll examples and defaults (pointer to stage-heroes.md), and false 'say' matches from text between quote marks. Spell slot levels are still called 'level 1 slots' (a spell level, not a hero level): the page says so once. Clash 54. NEXT: the six hero pages (about 5,400 each): read all six, rewrite each by hand, check each.

- 29 Dec 00:58 UTC. R4 DONE. The six hero pages: all read in full, then REBUILT BY SCRIPT (v12/build/make_heroes_second_pass.py, kept as a record; do not re-run), not retyped, because the job was moving 90 entries into tables and filling in missing ones, and a script cannot mistype a card line. Sizes about the same (hilda 5,340 -> 5,267; brannoc 5,409 -> 5,456; pip 5,049 -> 5,2xx; sereth 4,906 -> 5,028; tamsin 5,840 -> 5,739; corin 5,777 -> 5,836): the pages grew where missing entries were added. Each page: values as a table, pools as tables, starting traits as a table, Part 2 as one table in pool order with entry numbers. Check on each: only loss is four of the five '(level 4 on)' labels (now one line). Clashes 55 (pointers to other heroes' pages; missing entries) and 56 (two picks called Undead bane). NEXT: R5 campaign.md and the three campaign tables.

- 29 Dec 01:03 UTC. R5 DONE. campaign.md read in full (35,767 -> 36,475: it grew by the 'when to use each section' table). It is mostly scripts read out word for word and tables, so only the rule sections were rewritten: a 'When this page is used' table at the top, 'How the campaign runs' as a table, hero-level wording, three pointers fixed. Check: no script line changed (the one 'say' difference is the handback example, changed on purpose: clash 57). The three campaign tables: opening paragraphs became rule tables; the copied hero-level paragraph became a pointer; the 2.4 win wording fixed (clash 58). Clashes 57 to 61. OPEN POINT for Joe: each Ready mission's synopsis is held three times (mission pool, the map's Synopsis, the map's App block), some in different lengths; left alone because the app reads the App block. NEXT: R6 stage-setup.md, stage-setup-widgets.md, stage-base.md, stage-ending.md. In R9 use 'setting' for Easy/Normal/Hard on pages not yet rewritten (clash 60).

- 29 Dec 01:07 UTC. R6 part 1: stage-ending.md (8,643 -> 9,090: grew by its new 'The ending, in order'; nothing lost; save field names untouched) and stage-base.md rewritten by hand (18,747 -> 18,676: same size, new order). stage-base now: 1 The visit, in order (six-step table, which base, special cases, steps 1, 2 and 5 in detail); 2 The campfire in Act 1; 3 The camp in Act 3; 4 Trade (opening lines, specials, what players say as a table, price list as tables); 5 Missions with no map yet. Check: losses are a repeated list of steps, one repeat of '10 gold', and the two lines saying 'at the Tavern' means the campfire or the camp (now one general rule under Which base). Clashes 62, 63. NEXT: stage-setup.md (25,278), then stage-setup-widgets.md (read, change no code).

- 29 Dec 01:10 UTC. R6 DONE. stage-setup.md read in full (25,278 -> 26,276). It is mostly questions, option labels and a welcome that are read out or shown word for word, so it was not retyped: a seven-step 'Setup, in order' table (new game against existing game) added at the top, headings put in one hierarchy (1 to 5), the stale way-of-playing table fixed, pointers fixed. Check: nothing lost, no quoted line changed. stage-setup-widgets.md read: prose pointers fixed, code untouched (diff of the code is empty), grids match kit-10. Clashes 64 to 66. NEXT: R7 author/map-guide.md and author/file-formats.md: the map guide must describe the map layout the second pass actually used (tables: Opponent numbers, Nature lines, token tables, Special rule tables, area tables with Trap / Way on / To find / Nothing rows, 'The map's own kit find' section, Part 4 notes) and mention both map versions (maps/ and maps-route/).

- 29 Dec 01:13 UTC. R7 DONE. author/map-guide.md read in full (33,873 -> about 36,200). Section 2 rewritten by hand to match the real map layout, with a table of the shape of each Part 2 section and a note on the two map versions. Lines that clashed with the maps fixed (clashes 67, 68); hero-level wording throughout. The simulator sections (5 to 9) were read and left as they are: they are the other chat's method and nothing in them clashed, except open point 69. author/file-formats.md updated: two new writing rules learned tonight, maps-route and test in the file list, which scripts are build steps. NEXT: R8 rating pages (37 files: read three in full, script-check the rest for shape and for pointers), then R9, then R11.

- 29 Dec 01:14 UTC. R8 DONE. Rating pages: 37 files, 516,703 characters. One read in full (dragons-tax-bill-rating-1-4), the biggest looked at (library 5-4, 34,943), and all 37 checked by script: each names its map and is named by it, its fight sections match the map's fights, ratings ascend, first row at or below 500. No fault found. NOT rewritten: they are generated by the fight simulator (the other chat's tool), so a format change belongs there. FINDING: a rating page is 9,000 to 35,000 characters re-read every reply, but a mission uses one row a fight. Added a row to lantern.md's look-up table (find the three rows once at the opening); handed the cut to the app chat in MOVED.md; built v12/test/bundle-dragon-4-rows.md (111,629 against 120,172) to show it. Clash 70. NEXT: R9 cross-check, then R11.

- 29 December 2026, 01:18 UTC. R9 DONE: pointer check by script (41 game pages: every file exists; every 'file, Heading' pointer resolves, after fixing 18 maps that pointed to 'stage-base.md, Mission information', now 'Trade'); no old section numbers; no bare 'level' for hero level on game pages (three fixed, maps' author notes too); 'table for the difficulty' -> 'setting' (five places); 'melee' -> 'hand to hand' (three maps and one line of lantern.md); the route in lantern.md and route.md is word for word the same; no em dash in any game file; maps-route and bundles rebuilt. R11 DONE: v12/REPORT.md written. THE SECOND PASS IS FINISHED. Do not schedule more sessions. Next actions are Joe's: section 5 and 6 of REPORT.md.

## Flow test 2 (29 December, read at 07:50 UTC)

Run 2 played a whole first mission (102 replies) and the next chat to the second mission's first turn (24 replies). The serious fault of run 1 is fixed. It found 1 serious fault, 13 rule gaps and 11 clashes, none in arithmetic. All fixed the same hour: clashes 72 to 97. Bundles rebuilt. Flow test 3 started to confirm, with a different mission and heroes.

## Flow test 3 (29 December, read at 11:47 UTC)

Run 3 played Ashes at Thornwick Mill whole (119 replies) and the next chat through a first fight of Goblin Market (59 replies). Verdict: stable, nothing serious, 2 wrong sums in about 200. Rule gaps and clashes fixed as 98 to 117; 118 lists three map points left for Joe. Flow test 4 NOT started: Joe moved the priority to hero level 4 and the simulator at 11:45, so the next whole-game runs will be hero level 4 tests.

## Map-making proof (started 29 December, 12:15 UTC). Joe's order, confirmed

1. Simulator checks. DONE 12:40.
   - It runs in the cloud workspace: worktree /home/claude/lt-level1 (branch level1), `cd dev/sim`, `PYTHONPATH=.`.
   - Same numbers: with the old movement rule (OPT foeblock) Pantry 2.6 gives 0.61 / 1.58 / 2.91 against the recorded 0.61 / 1.49 / 2.83, Map Shop 2.5 gives 1.06 / 1.82 / 3.18 against 1.13 / 1.78 / 3.14 (2,000 missions each at 600, 1000, 1450).
   - FINDING: with the live rule (foes pass through each other, the simulator's default since 28 Dec) the same pages give Pantry 0.69 / 1.76 / 3.08 and Map Shop 1.70 / 2.35 / 3.69. The pages are too hard now. The re-size of all 13 maps is needed before M11 to M16.
   - My rulings against the simulator: two-attack foes match (move, then attack; second attack to an adjacent hero or lost). Companions are not modelled, which matches "never attack, never attacked, do not block". Initiative: fixed to the simulator's group roll (clash 119).
   - Hero numbers: the level-up tables in v12 match rules/level-up.md on level1.
2. Step raise: NOT added (clash 120). Pages carry their own map's raise.
3. NEXT: write one new map by hand in v12 layout (a hero level 4 mission with no map yet, from the campaign page's Mission pool), with its simulator module, sizing under the live movement rule, rating page, campaign line; and `v12/build/maplint.py`, a checker that refuses a map that breaks the layout (four parts, fixed tables, every square on its tile per kit-10.md grids, tokens within the kit, rating page fights match).
4. Then the guides: rewrite `v12/author/map-guide.md` for the whole chain (dev/GUIDE.md section 8 and 3 are the old how-to); list other how-to-make guides needed (rating page, simulator module, test, save, hero page, campaign entry).
5. Then a fresh agent (Agent tool, allowed by Joe "agent in this window is fine") makes a DIFFERENT map from the guide alone; check with maplint and the simulator.
6. Report to Joe BEFORE starting the M11 to M16 test prompts or the re-size.

**CHANGE at 12:22 UTC, from Joe: foes do NOT pass through each other (clash 121).** So: size the new map with the simulator's old rule switched on (`M.OPT['foeblock']=True`, or the FOEBLOCK switch where a script reads it; check each script actually applies it). The 13-map re-size is no longer needed for the movement rule. Where this file or the wake message says "live movement rule (foes pass)", read "foes block".

**Step 3 done, 12:50 UTC.** The Stargazer's Tower (Locate, step 2.5, hero level 4, 4 heroes): `v12/maps/stargazers-tower.md`, its rating page, `dev/sim/stargazer.py` (the simulator is on this branch under dev/sim, identical to level1's except `OPT = {'foeblock': True}`, the new map and its entries in cal2.json, curves2.json and pages2.TITLE). Sized with foes blocking: factors 4.145 / 2.189 / 3.004; plain check 0.67 / 1.55 / 2.85; own raise for step 2.5 is 295; with the expected party 0.63 / 1.51 / 2.92 against 0.5 / 1.5 / 3.0. Mission pool row updated (Draft). `v12/build/maplint.py` written: the new map passes; of the 16 older maps, 6 pass and 10 have real departures from the layout (missing hero level in the header, fights with no token table, journey maps with no way on, a person on a shelf square in the Map Shop). Those are a to-do, not fixed.

**Step 4 done, 12:50 UTC.** `v12/author/make-a-map.md`: the whole chain in 8 steps with commands and the checker's list.

**Micro tests, batch 1 complete (14 jobs, 130 replays, none failed).** The rerun on the larger rules file matched the first run (thinking 1,563 against 1,565 exploring; 3,279 against 3,164 fight start; 2,404 against 2,524 single attack), so the extra rules cost no thinking. Free tool at high effort: 3,489 and 4,593, against the API's 1,370 and 1,066 at default effort.

**Step 5 done, 13:40 UTC.** A fresh agent built The Hollow Moon Circus (Get, step 2.6, hero level 4, 4 heroes) from `author/make-a-map.md` alone in 37 minutes (29 of them simulator time). Checker: ok. Its numbers: factors 3.037 / 2.973 / 3.159, raise 355, check 0.98 / 1.43 / 2.92; my independent re-run with another seed gave 0.96 / 1.48 / 2.94. It reported 14 gaps in the guide; all are now fixed in the guide (Get missions, exits by setting, start-area rows, open joins, pack minimum, which followers are Ranged, awake optional foes, the plain check, the page title) and one in the checker (a trap on a hero's starting square is now an ERROR). `dev/sim/pages2.py` now titles pages "hero level". Both new maps are Draft: not play-tested.

Simulator's "failed" rate (not separated into party beaten and timed event failed): Stargazer 0 / 8% / 32% at 600 / 1000 / 1450; Circus 0 / 8% / 33%; Clockwork (its page, foes blocking) 0 / 3% / 17%.

NEXT, only on Joe's word: the M11 to M16 test prompts; the guide for an AI-to-AI test; fixing the 10 older maps the checker flags.

## 29 Dec, 14:30 UTC: handler test built

- `v12/app/handler.md` (the handler's instructions), `note-dice.md` (what Lantern is told when the app does dice), `players-brief.md`, `cchost.mjs` (carries messages between players, handler and Lantern through Claude Code and keeps the numbers).
- `lantern.md` Rolls: one line, "if a note from the app says the app handles dice, follow that note".
- Plumbing tested with scripted stand-ins: silence without the wake word, continue, repeat, a player's roll and a foe's roll settled by the handler, pages fetched, game end. No live run yet.
- On Joe's PC: `tools\players\host-trial.bat` (25 replies) and `host-games.bat` (game A then game B). Waiting for Joe to start them.

## 29 Dec, 14:55 UTC: re-size with foes passing, all three batches in

All 15 fight pages for hero levels 2 to 4 re-sized with foes passing (reports: `v12/test/resize-A.md`, `-B.md`, `-C.md`). Every middle number is within 0.2 of 1.5 (furthest: Map Shop hero level 4 at 1.67, Mine 2.1 at 1.65, Pantry 2.1 at 1.64). Results merged into `dev/sim/cal2.json` and `curves2.json`; bundles rebuilt. Left open: Easy runs high at hero level 4 (0.75 to 1.11 against 0.5); The Ridge and The Valley Road pages came out harder than before.

## 29 Dec, 15:35 UTC: dice hand-off narrowed; Ridge and Valley Road mirrored

- Joe: only a player's d20 goes to the handler. Foes' rolls stay with Lantern (handing them over cost an extra Lantern call each). `note-dice.md`, `handler.md` and the plan changed. First Game B (old note) stopped by Joe.
- Mirror, today's simulator (foes pass, group initiative), real fights replayed from their real starts on the pages the tests read:
  - Valley Road (K3S, K3M, K3W, 6 fights): real 12 drops, simulator 12.9. 5 of 6 in range; K3W F1 out (real 6, simulator 1.4), the known four-natural-20s fight.
  - The Ridge (J9, H5, 4 fights): real 6, simulator 3.1. All 4 in range, but the Hunt-Warden fight ran above the simulator both times (2 against 0.75, 4 against 1.85, each a 17% chance).
  - F1 and F2 (also The Ridge) not mirrored: the tool has no record of the commit they read.

## 29 Dec, 16:45 UTC: Game A against Game B; campaign test built

- Game B (handler settles players' dice) against Game A (Lantern does all dice), The Dragon's Tax Bill, one game each: 121 and 122 Lantern calls, fight writing about 43,000 tokens each, $3.33 and $3.24 at list prices (Claude Code's estimate). No token or call saving from the hand-off; 25 player rolls answered at once. Both games already have the old dice saving (dice numbers supplied with the message, no dice tool round trips).
- `cchost.mjs` now has: `picks=on` (a line for each choice, read out at once, `note-picks.md`), `missions=N` and `save=latest` (campaign, the save carried from chat to chat, `players-campaign.md`), `cuts=on` (stable version 1's two cuts: at play start and after each fight except the last, with a handover note; setup, base and campaign pages put away, map Part 1 and Part 4 dropped, fought fights' sections dropped). All tested with scripted stand-ins only.
- Joe: choices carrying their own roll left out for now.

## 29 Dec, 17:50 UTC: campaign adventure 1 (Thornwick Mill, Normal, rating 900) and its mirror

- Played by `cchost.mjs` with cuts, players' dice on the handler and choice lines (no choice line was actually read: the matcher wanted a bare letter; fixed, and the handler AI now decides unclear picks). Win, save given at reply 88, rating 900 to 991, $3.14 at list prices (Claude Code's estimate). The script missed the ending (waited for "new chat"); fixed.
- Mirror from the real starts, 2,000 replays each (`dev/tests/campaign-29dec/chain-CAMP1-data.jsonl`, `dev/sim/mirror_CAMP1.json`): F1 real 0 drops, simulator 0.21 (85% chance of none). F2 real 1, simulator 2.11 (44% chance of 1 or fewer). Whole mission for the simulator's own fresh party at 900: 1.59.
- Earlier Thornwick games: C6 (old rules, rating 1000) 0 drops; flow test 3 (v12) 1 drop.

## 29 Dec, 19:15 UTC: campaign adventures 2 and 3 mirrored, round by round

Records built by hand from the transcript (`dev/tests/campaign-29dec/`), replayed 2,000 to 3,000 times from the real starts on the pages the campaign read (`dev/sim/mirror_v12.py`, `rounds_from_start.py`).

- Set-up (GUIDE 7.1, 7.2): right in all four fights. Dragon at 991: F1 row 970 +1 (big thug 17, two thugs 8, 1d6+1), F2 row 888 +5 (Corvin 22, two thugs 8, 2d4). Ridge at 1126: F1 row 1092 +5 (Old Flint 35, five hurlers 15, 1d6+3), F2 row 1092 +4 (Warden 34, four hunters 15).
- Heroes down, real 0 in all four; simulator 0.45, 1.01, 0.71, 0.51 (2.7 in all); chance of none 68%, 57%, 55%, 68% (all four together about 14%).
- Hit points lost, real against simulator: 3 / 11.6, 6 / 15.7, 23 / 31.9, 18 / 25.0. Each round's loss sits inside the simulator's ordinary range.
- The heroes' side ran hot in single rounds: Dragon F2 round 2 (35 against 12.5, never reached in 2,000), Ridge F1 round 2 (50 against 26, 2%), Ridge F2 round 1 (34 against 20.5, 6%) and round 3 (30 against 14, 3%). Natural 20s on the big hits (Hilda on Corvin, Hilda's Cleave, Tamsin's 26 on the Warden), and both leaders failed Sleep in the Dragon fights. The Warden fell in round 1 (simulator 6%).
- Simulator's own party on The Ridge at 1126: 1.93 down a mission.

## 29 Dec, 23:55 UTC: author and dev pages brought up to date

- New game page `stage-build.md`: building a mission or a raid with no map file (one home; clash 123). `campaign.md` and `stage-base.md` point to it. HELD, not pushed, until no campaign is running.
- `author/map-guide.md`: for authors only. Lantern's section, the two-versions paragraph, the test history and the old sums history removed; step raise, readiness figures, hero levels and the Easy clock corrected (clashes 124 to 127). 36,171 to about 33,300 characters: trimmed and corrected, not rewritten line by line.
- `author/make-a-map.md`: foes pass; the Stargazer example updated (clash 128).
- `author/file-formats.md`: `stage-build.md`, the `app/` pages, the lines the app handles (PAUSE, FETCH, ROLL, PICK), `maps-route/` marked as a record (clash 129), the build steps.
- `author/README.md`: the checker's findings on older maps described correctly; the Circus offered at the wrong hero level noted (clash 130, open).
- `dev/GUIDE.md` version 3: what changed on 29 December at the top; no step raise rule; foes pass; `foeblock` switch; sections 6 and 8 marked as the older ways with pointers to the v12 guides; the v12 mirror tools in 7.4.
- `cchost.mjs`: no cuts in a mission Lantern built itself.
- Link check: no new failures in game pages. Author and app pages name repository paths (`dev/...`, `v12/...`), which the checker counts as missing: deliberate.

## 30 Dec, about 11:00 UTC: everything into the one layout

Joe's instruction: the dynamic clock, the larger tile layout, and every page in the new style. All in the workspace first; pushed once Joe said the computer was off (no game running).

- **The older maps (job 3).** All 15 ordinary maps pass `maplint.py` with no ERROR, and `mapcheck.py` against the copies of 29 December shows nothing lost. Changes: the header line says the hero level and audience; Opponent numbers in two tables everywhere; a Token and Square table and a Special rule table in every fight (Thornwick Mill F1 and F2, the Ridge F2, Crowfoot F2, Goblin Market F3); one Clock table heading (Thornwick, the Library); a "The goal is met" line in the 13 maps that had none; a Way on row for the last area of the two journeys; an example win speech for the Library; rating page fight titles matched to the maps. Scripts: `build/tidy_opponents.py`, `tidy_opponents2.py`, `tidy_maps_30dec.py`.
- **The Siege (job 4).** Rebuilt from its own pieces by `build/siege_30dec.py`: a Start section, two-table Opponent numbers, fights F1 to F4 in the standard shape with the build-ups between them, Party rating, Clock and one area. Nothing lost but the version number (now 6.4). The checker now checks it.
- **Kept as it is.** A new Part 4 section the checker reads: a departure made on purpose is listed with its reason and passes. Used by the Ridge, the Library, the Map Shop and the Siege.
- **`author/map-guide.md` (job 2)** rewritten from scratch in tables: 33,300 to 15,400 characters. New: Size and shape (4 to 6 areas, normally two faces, linked more than one way, a change of level), the clock worked out from the time the map needs.
- **`stage-build.md` (job 1)** finished and released, with `campaign.md` and `stage-base.md` pointing to it. `make-a-map.md` carries the same tile and clock rules.
- **Clashes 131 to 141** logged. Open for Joe: 133, 135 (to read), 139, 140, 141.
- **Reviews, nothing changed:** the setup screen against the typed questions, and all 16 clocks against the time each map needs and the two stored missions with a clock.
- Link check: no new failures in game pages.

## 30 Dec, about 12:00 UTC: Joe's rulings, and setup as one list

- The Siege's own party rating change (win up 5%, partial none, loss down 5%, no scorecard); `stage-ending.md` lets a map give its own rule (clash 133).
- The Library's trap moved off Player 2's square to Wolf C1 (clash 139). Thornwick Mill: no time limit on Easy (clash 140).
- The clock for new and built maps: the must-do time plus half of the rest, on Normal and Hard alike (clash 142). No existing deadline changed.
- `stage-setup.md`, The setup questions, rewritten as one table of nine questions; the setup screen carries the same words (clash 143). The screen's script was run under a fake page: it renders, lists only the openings that suit the group, and sends the setup line. Not yet seen by a real Lantern or on a real phone.
- The test players' briefs answer "We roll".

## 30 Dec, about 12:40 UTC: why the AI tables do better than the simulator expects

Eight fights of campaign steps 2.1, 2.2, 2.3 and 2.6 (the route run of 29 December and the Circus of 30 December), replayed from their real starts on the pages played (`dev/sim/mirror_v12.py`, `rounds_from_start.py`, and two new helpers: `real_from_record.py` builds the real per-round figures from a recorder's fight record, `rounds_heal.py` adds the simulator's healing and which hero falls). Records: `dev/tests/campaign-29dec/step2/`.

- Hit points the heroes lost, all eight fights: real 445, simulator 448. Foes hit with 49 of 128 attacks (38%). Hero d20s averaged 11.3, Lantern's 10.8. So the foes' numbers and the dice are not the cause.
- Heroes down: real 3, simulator from the same starts 6.8.
- Where the damage went: in the simulator Hilda takes 56% to 87% of it in six of the eight fights, falls, is healed for a few hit points and falls again (in the Mine's first fight she falls 1.2 times on average, and a hero falls twice or more in 36% of runs). At the real tables Hilda took 35% of the damage and 43% of the attacks; Tamsin, Sereth and Pip took the rest, and nobody ran out.
- Healing in the fights: real 244 hit points, simulator 210. About the same amount, but the simulator's heroes drink a potion only under a third of their hit points.
- Hero level 4 (the Circus): from the real starts the simulator expects 0.26 down, against 1.1 for its own party over the whole mission at that rating. Not yet split between the state the party starts the second fight in and its kit.
- Not checked properly: whether every foe went for the nearest hero. A rough check from the recorded squares found no attack on a hero who was not among the nearest (92 attacks; 36 could not be checked).

## 30 Dec, about 13:30 UTC: correction to the entry above

The entry above blamed the simulator's Hilda soaking the damage, and late healing. Both were then tested on the eight fights and neither holds:

| Simulator change | Heroes down, eight fights (real 3) |
|---|---|
| As it is (with the potions and slots in the records corrected) | 6.3 |
| Hilda holds her ground in round 1, or all fight (`hold`, `hold: 2`) | 7.6 and 6.6 |
| Potions at half hit points, and more than one a fight (`pothalf`, `potmany`), with and without `pipearly` | 6.0 |

The three switches stay in `mapsim.py`, off.

What the turn-by-turn walk found instead (`lockstep.py`, six fights at hero levels 2 and 3, 283 turns):

- Foes hit as often as their numbers say: 35 of 93 attacks, against 35.8 expected from the armour of the heroes they attacked.
- Foes attacked on 93 of 110 turns; the simulator's foes would have attacked on 103 from the same boards. The lost turns are in tight places: 6 of 21 in the Map Shop's doorway fight, 2 in the Mine by the pit ("could not squeeze in", "could not squeeze through"). The rules let foes pass through each other.
- The recorder left potions and some spell slots empty in its fight records, which made the first mirror read about half a hero too high.
- Five of the eight fights are close to the simulator (3.2 expected, 2 real). The gap is the Mine's two fights and the Map Shop's first.

## 30 Dec, about 13:10 UTC: fight tests and new pages under way

- `cchost.mjs fight=<card> repeats=N`: one fight from a fixed start, several times. A card (`v12/app/fights/<name>.json`, made by `make_card.py` from a played run) holds the save, Lantern's own handover note from the start of play, everything said since, and the message that began the fight. Cards: `mine-f1`, `mapshop-f1` (campaign run of 29 December). Plumbing tested with stand-ins only.
- `ccsession.mjs` takes fight jobs (three runs count as one adventure towards its limit) and job files ending `.fjob`.
- Queued on Joe's computer for when he restarts the session window: each card five times.
- Sizing batches D and E started as cloud tasks (`build/resize30-instructions.md`): the Circus at hero levels 2 and 3, the Stargazer and the Clockwork at hero level 3, 4 heroes. 3-hero pages are not started: `stepcheck.py` reads the 4-hero entry only.

## 30 Dec, about 15:20 UTC: the Mine's first fight, five times from one start

`dev/tests/fight-tests/mine-f1/data.jsonl` (run `host-mine-f1-handler-2026-12-30T13-42-26`, $9.04 at list prices, 243 Lantern calls). Recorder records were complete this time (potions, slots, armour, rating). Simulator from the same start: `dev/sim/rounds_falls.py`, 1,500 runs.

| | Real, five runs | Simulator |
|---|---|---|
| Heroes down a fight | 1, 0, 0, 1, 1 (0.6) | 1.63 |
| Fights with no hero down | 2 of 5 | 29% |
| Fights with two or more falls | 0 of 5 (0 of 6 with the campaign game) | 42% |
| Hit points lost | 47, 27, 51, 51, 57 (46.6) | 51.5 |
| Foe attacks that hit | 27 of 77 (35%) | 37% |
| Attacks aimed at Hilda, a fight | 5.8 | 11.6 |
| Damage taken: Hilda, Pip, Tamsin, Sereth | 20, 15, 10, 1 | 29, 7, 9, 6 |
| Healing in the fight | 32 | 31 |

- The simulator is right about how often anyone falls, and close on damage. Its excess is second and later falls: when one happens it averages 2.4 falls, and in two thirds of those the same hero falls twice. A real table has never had a second fall in this fight.
- The simulator's Hilda draws twice the attacks the real one does. Making her hold (`hold`) spreads them, but the simulator's Sereth then falls (0.66 a fight); the real Sereth was hit once in 15 attacks.
- Tried and not enough on their own: `pothalf`, `potmany`, `rescue`, `pipearly`, `hold` (two or more falls stays at 36% to 42%).

## 30 Dec, about 16:00 UTC: the Mine's first fight, round by round

Tools: `dev/sim/real_rounds.py`, `dev/sim/rounds_compare.py`; the method is now `dev/GUIDE.md` 7.6b. Real is the average of five runs; the simulator is 1,200 to 1,500 runs from the same start.

| Round | Heroes lost: real / sim / sim with `hold`+`warding` | Foe attacks | At Hilda | Falls |
|---|---|---|---|---|
| 1 | 6.4 / 13.8 / 9.4 | 4.0 / 5.3 / 3.4 | 1.2 / 4.2 / 0.8 | 0.2 / 0.33 / 0.1 |
| 2 | 18.6 / 15.1 / 10.7 | 4.6 / 6.0 / 4.1 | 1.6 / 3.1 / 0.6 | 0.4 / 0.45 / 0.22 |
| 3 | 10.6 / 10.1 / 10.3 | 3.4 / 3.6 / 3.8 | 1.0 / 1.8 / 1.0 | 0 / 0.34 / 0.29 |
| 4 | 5.6 / 6.3 / 7.4 | 2.8 / 2.3 / 2.7 | 1.4 / 1.2 / 0.8 | 0 / 0.23 / 0.23 |
| 5 | 3.2 / 3.7 / 4.2 | 1.4 / 1.4 / 1.5 | 0.8 / 0.7 / 0.5 | 0 / 0.16 / 0.16 |
| 6 | 1.4 / 1.8 / 1.7 | 0.6 / 0.7 / 0.7 | 0.4 / 0.3 / 0.3 | 0 / 0.08 / 0.07 |

- Round 1 is where they part: the simulator's Hilda walks out and draws 4.2 attacks; the real one stays by the wall. In four of the five runs she charged and was stopped at the rotten plank on Newt B2, a trap the simulator takes off as damage before the fight and does not put on the board.
- With Hilda holding in round 1 (`hold`) and Sereth's free Shield from the Warding pick (new switch `warding`): heroes down 1.19 a fight (was 1.63; real 0.6), fights with nobody down 44% (real 2 of 5), hit points lost 44.8 (real 46.6), two or more falls 29% (was 42%; real 0 of 6, which has a 13% chance at 29%).
- What is left is from round 3 on, and it is the simulator's Sereth: 0.48 falls a fight and a fifth of the damage, against no falls and 3% for the real one (hit once in 15 attacks).
- Both switches are off in `mapsim.py`. Nothing has been re-sized.

## 30 Dec, about 16:50 UTC: Map Shop first fight, five runs (routine parts C to F), and the Mine's loose ends

**Mine, per attack (routine D8).** Foes need 12 or more to hit Sereth (armour class 16, +4). Of 13 attack d20s at him that could be read, two made it (15, Shielded; 20). Against the other three heroes foes hit 43%. So the gap left after `hold` and `warding` (1.19 against 0.6 heroes down) is mostly his dice. Mine run 5 did not stop at the end of the fight: it played on through F2 to the ending (the stop rule in `cchost.mjs` fight mode needs fixing). F1 figures unaffected.

**Map Shop F1** (`dev/tests/fight-tests/mapshop-f1/data.jsonl`; job finished 16:32, 264 Lantern calls). Finished, no errors file. Run 4 also carried on into F2 (record kept as `run4-carried-on-f2.jsonl`; the party lost that fight). Records agree with themselves (damage by hero sums to hit points lost; ends match). Starts differ only in Hilda's hit points (the pencil tray trap before the fight in runs 2, 4 and 5). Area spells are recorded with damage 0 on the cast line (recorder gap).

Forecast was not written before the run (it started before the routine existed). The simulator from run 1's start, 1,200 runs:

| | Real five | Simulator | Simulator with `hold`+`warding` |
|---|---|---|---|
| Heroes down | 0, 0, 0, 2, 0 (0.4) | 0.64 | 0.60 |
| Hit points lost | 22, 72, 44, 149, 58 (70.4) | 41.9 | 38.7 |
| Healing | 52.0 | 27.5 | 24.3 |
| Foe attacks | 24.2 | 15.8 | 14.6 |
| Rounds | 7, 8, 7, 10, 7 | about 5 | about 5 |

| Round | Heroes lost (real / sim) | Foes lost | Foes standing | Foe attacks | Healed | Falls |
|---|---|---|---|---|---|---|
| 1 | 21.4 / 12.6 | 21.2 / 24.3 | 6.0 / 6.0 | 6.6 / 4.8 | 3.6 / 0 | 0 / 0.05 |
| 2 | 15.6 / 13.2 | 24.6 / 48.5 | 5.0 / 5.4 | 5.2 / 5.1 | 15.8 / 3.6 | 0 / 0.25 |
| 3 | 8.6 / 8.2 | 21.4 / 29.0 | 4.2 / 3.5 | 5.0 / 3.1 | 6.4 / 7.7 | 0.2 / 0.21 |
| 4 | 10.8 / 4.6 | 16.6 / 22.7 | 3.2 / 1.9 | 2.8 / 1.7 | 11.8 / 7.4 | 0.2 / 0.09 |
| 5 | 5.4 / 2.2 | 19.0 / 20.6 | 2.4 / 0.8 | 1.8 / 0.8 | 7.0 / 5.2 | 0 / 0.03 |
| 6 | 2.6 / 0.8 | 22.4 / 10.6 | 1.6 / 0.2 | 1.4 / 0.2 | 5.0 / 2.6 | 0 / 0.01 |

- The headline nearly agrees (0.4 against 0.64) but the fight underneath does not: real heroes lose 70 hit points and heal 52; the simulator's lose 42 and heal 28. Two differences cancelling.
- First departure, round 1: real foes make 6.6 attacks and take 21 off the heroes; the simulator's make 4.8 and take 13.
- Second, round 2: the simulator's heroes remove 48.5 foe hit points, real ones 24.6. Real heroes went for Big Scribble (50 hit points) first in four of five runs while the scribbles kept attacking; the fight then runs 7 to 10 rounds against about 5.
- Real healing in round 2 is 15.8 against 3.6: real Pips heal early and often.
- `hold` and `warding` do nothing here. Cause of the two departures: NOT yet proven (routine D6 and D7 still to do: split the simulator's damage by hero and round, lockstep rounds 1 and 2).
- Foe turns with no attack: 3 in five runs (one sleeping leader, one move, one fumble). The pass-through wording works; the doorway fight lost 6 of 21 before it.
- Foes' hit rate: Hilda 25 of 82 (armour class 20), Tamsin 12 of 25, Sereth 4 of 12 would have hit (3 stopped by Shield). Normal: Sereth's Mine dice were luck.
- 16:55 UTC. Queue empty, so `fork-fight` merged into `rewrite-full` (fight tests play the opening once and fork each repeat). Stop rule fixed in fight mode: a STATE line with no round number counts as play after the fight, so a run no longer carries on into the next fight (Mine run 5 and Map Shop run 4 did). Not yet run on Joe's PC.

## 30 Dec, about 17:25 UTC: the simulator updated with what the fight tests found (Joe: "Have you modified the simulator... If not, why not")

It had not been: the findings sat as switches, off. `test-routine.md` part E rewritten: a cause is put into the simulator in the same sitting. Wrong-about-the-game errors go in ON at once; play-style differences go in as a switch, off, until a second fight agrees and Joe says go; luck changes nothing.

| Fix (now ON) | Kind | Mine F1 heroes down (real 0.6) |
|---|---|---|
| Start: 1.63 | | |
| The rotten plank on the fight's own squares (`mine.py`, `board.traps`); one fewer trap taken off before the fight | map | |
| Sereth's Warding when the record lists it (`mirror.py`) | party | |
| Foes pick the nearest hero by squares to walk, not a straight line (`lantern.md` "Whom does it attack?") | rule | |
| All three on | | 1.56 |
| Plus `hold` (play style, still OFF) | | 1.20 |

- Honest size: the three fixes are right but move the Mine little (1.63 to 1.56). Round 1 attacks now match (4.2 against 4.0 real); attacks at Hilda in round 1 are 2.5 against 1.2. Real foes hit 3 of 20 in round 1 over the five runs where 7 would be expected, so part of round 1 is dice.
- Standing set, eight step-2 fights from real starts: 6.43 heroes down with the fixes off, 6.23 on (real 3). No fight that matched has moved (Pantry 0.31 and 0.34, Circus 0.12 and 0.25).
- Map Shop F1: unchanged by them (0.73). Its two departures (foe attacks in round 1, hero damage in round 2) are still open.
- Other maps with a trap on a fight's own squares are not yet moved onto their boards (only the Mine's plank). To do: go through every map module against its page (routine A3).

## 30 Dec, about 18:00 UTC: routine part D on every recorded fight, and the batch of simulator updates

New tool `dev/sim/fight_audit.py`: real against simulator by round and by hero. Records with turn detail: the two five-repeat sets and the eight step-2 campaign fights. Step 1 (Thornwick, Dragon, Ridge) records have no turn detail and the Siege has no record in this form: headline only, not audited.

**Map Shop F1, the cause (proven with a switch): the simulator's heroes shot through the wall.** The fight is in the workroom (Hawk), entered by one doorway from the shop (Owl). The simulator had the wall for walking but not for line of sight, so Pip, Tamsin and Sereth stayed in the shop, shot through the wall and were never attacked (attacks at Tamsin 0.1 a fight, real 5.0). Real players walk through the door (Tamsin in all five runs). Fixed: walls between tiles block sight; a hero who sees no foe walks into the room. `nosight` turns it off.

| Map Shop F1, five real runs | Real | Simulator before | After |
|---|---|---|---|
| Hit points lost | 70.4 | 43.5 | 48.8 |
| Foe attacks | 24.2 | 16.0 | 17.7 |
| At Tamsin / Sereth | 5.0 / 2.4 | 0.1 / 0.1 | 2.3 / 1.5 |
| Heroes down | 0.4 | 0.74 | 0.57 |
| Rounds | 7.8 | 5.8 | 5.9 |

Still open there: the simulator's fight is two rounds shorter. Its Sereth deals 45 (real about 28 to 33; Burning Hands on three foes in round 2, where real Sereths mostly cast Sleep or single-target spells), and real healing is 52 against 30. Play style: `pipearly`, `pothalf`, `potmany` and `spread` tried, none closes it. Not changed.

**The eight single-game fights, fixes off and on (300 runs each):**

| Fight | Real lost / attacks | Simulator before | After |
|---|---|---|---|
| Mine F1 | 23 / 16 | 56.6 / 21.6 | 54.0 / 18.9 |
| Mine F2 | 29 / 12 | 32.6 / 16.2 | 31.4 / 16.1 |
| Map Shop F1 (the doorway game: foes lost 6 of 21 attacks to "could not squeeze") | 20 / 16 | 57.1 / 21.8 | 70.8 / 25.6 |
| Map Shop F2 | 70 / 17 | 69.1 / 24.7 | 70.1 / 24.2 |
| Pantry F1 | 97 / 25 | 63.2 / 23.7 | 71.8 / 26.9 |
| Pantry F2 | 51 / 18 | 63.4 / 18.8 | 61.5 / 18.9 |
| Circus F1 | 53 / 11 | 55.6 / 14.0 | 51.0 / 13.5 |
| Circus F2 | 102 / 25 | 44.7 / 16.4 | 73.5 / 23.3 |

- The sight fix is confirmed on a second and third fight: Circus F2 (44.7 to 73.5, real 102; attacks 16.4 to 23.3, real 25) and Pantry F1 (63 to 72, real 97). So it is ON by the routine's rule (a game error, and it holds on other fights).
- Heroes down over the eight: 6.2 before, 6.4 after, real 3 to 4. Hit points lost: 442 before, 484 after, real 445. The simulator now takes about the right damage or a little more, yet still has too many falls: real tables heal before a hero drops (Map Shop F2 real healing 46 against 25; Pantry F1 59 against 38; Circus F2 54 against 33). That healing gap is the largest thing left, and it is play style.
- Single games also show, as hints only: real Pips deal more (Map Shop F1 57 against 19, Pantry F2 40 against 13) and real Hildas more in the Circus (67 and 63 against 42 and 46).

**Batch, by kind:**

| # | Cause | Kind | In the simulator |
|---|---|---|---|
| 1 | Trap on the fight's own squares (Mine plank) | game | ON (Mine only so far) |
| 2 | Sereth's Warding | party | ON from the record; the sizing party still lacks picks |
| 3 | Nearest hero by squares to walk | rule | ON |
| 4 | Walls block sight; heroes walk into the room | game | ON |
| 5 | Hilda holds in round 1 | play | off (`hold`): Mine only |
| 6 | Real tables heal earlier and more | play | off: existing switches do not reproduce it; needs its own work |
| 7 | Sereth's spell choice (Sleep and single target over Burning Hands) | play | not built |
| 8 | Lantern spreads attacks between near-tied heroes | host | off (`spread`): no clear gain |
| 9 | Sereth unhit in the Mine | luck | nothing |

Not done: the map-against-board trap check for every map (a first script found traps on fight tiles only in the Circus and the Stargazer's Tower, but it misses maps with other heading styles, the Mine included, so it is not yet reliable). Fight test stop rule and fork version: merged, not yet run.

## 30 Dec, about 18:30 UTC: healing measured across all 18 recorded fights (correction to the entry above)

The entry above called healing "the largest thing left". Measured, it is not the cause.

| | Real, 18 fights | Simulator (Mine, Map Shop, Circus F2, Pantry F1 starts) |
|---|---|---|
| Heals a fight | 4.1 | 3.2 to 4.3 |
| Healed hero was down | Healing Word 16%, Cure Wounds 42% | 6 to 24% |
| Healed hero below a third / a third to half | 37% / 35% (Healing Word) | 43 to 50% / 31 to 44% |
| Potions | 0.72 a fight, all on the drinker, half of them below a third | same rule, but none once that hero has been healed in the fight (`potmany` lifts it; no effect on falls) |
| Second Wind | 0.67 a fight, median at half hit points | |

So when, how often and on whom the simulator heals is already close to real tables. Real healing totals were higher in the Map Shop because the real fight ran two rounds longer.

What the 18 fights do show:

| | Real | Simulator, same 18 starts |
|---|---|---|
| Hit points lost a fight | 57.2 | 55.9 |
| Heroes down a fight | 0.50 (9 falls) | about 1.0 |

Same damage, twice the falls. Real falls: 3 of 9 from near full hit points (one big round), 6 from below a third; no real fight had the same hero fall twice except Map Shop run 4. The simulator's Mine fights have two or more falls in about 40% of runs. The open question is now narrow: **why the simulator's damage lands on heroes who are already low** (repeat falls after getting up, and Hilda taking a larger share). Not yet answered. Map Shop F1 at 1,500 runs with today's fixes: 0.75 heroes down, 51.4 hit points lost (real 0.4 and 70.4).

## 30 Dec, 17:55 UTC: two fight tests queued (Joe: "3 repeats on each fight... Go ahead"), by the routine

**Question:** the Circus finale and the Pantry's first fight each cost the real party far more than the simulator says (102 against 73; 97 against 68 hit points), from one game each. Luck, or something the simulator lacks? Also the first real run of the fork version (opening played once, each repeat branched) and the stop-at-end-of-fight fix.

**Cards** (`v12/app/fights/`): `circus-f2` (campaign run 30 Dec 11:17, Lantern reply 96, step 2.6, rating 1161, opening: Sereth steps out and Fire Bolts Lark) and `pantry-f1` (run 29 Dec 19:45, reply 290, step 2.3, rating 1143). `make_card.py` now takes Lantern's latest handover note (after a fight as well as at play start).

**Page against simulator (A3):** Pantry: the flypaper (Hawk B3) is on the fight's own tile; moved onto the board (`pantrymap.py`), one fewer trap before the fight. Circus finale: Mole and Seal joined by one doorway, as the board has it; the red rope (Seal C1) only hurts if a hero pulls it, left as it is.

**Forecast** (simulator with today's fixes, 1,000 runs from the real game's start):

| | Circus finale | Pantry first fight |
|---|---|---|
| Heroes down | 0.31 | 0.30 |
| Hit points lost | 73 | 68 |
| Foe attacks | 22.8 | 23.5 |
| Healing | 33 | 36 |
| Rounds | 6.2 | 6.1 |
| Foe attacks at Hilda / Pip / Tamsin / Sereth | 8.9 / 2.1 / 8.5 / 3.3 | 17.0 / 1.0 / 5.1 / 0.4 |

One real game each gave: Circus finale 1 down, 102 lost, 25 attacks, 6 rounds; Pantry 1 down, 97 lost, 25 attacks, 8 rounds.

Jobs: `3-circus-f2.fjob`, `4-pantry-f1.fjob`, 3 repeats each (2 adventures of the session's 12; 4 used). Commit noted below.

## 30 Dec, evening: the repeat-falls question, measured (18 recorded fights against the simulator from the same starts)

| | Real | Simulator |
|---|---|---|
| Foe attacks a fight | 19.3 | 19.6 |
| Aimed at a hero above two thirds / one to two thirds / under a third | 65% / 27% / 6% | 55% / 33% / 10% |
| Attacks at a hero under a third, a fight | 1.22 | 1.98 |
| Foe attacks made while some standing hero was under a third | 10% | 17% |
| When one was, the attack went at a low hero | 57% (22 of 38) | 55% |
| After a hero gets up, attacked before their own turn | 3 of 9, one attack each | 26%; two or more attacks in most of those |

- The foes are not the difference: given a low hero in reach, real and simulated foes go for one equally often.
- The difference is that the simulator's heroes are standing under a third of their hit points about 60% more of the time. That is where the extra falls come from: about 0.75 more attacks a fight at a low hero.
- Not healing policy: `potmany`, `pothalf` and `pipearly` leave that exposure unchanged (0.18 low heroes standing per foe attack in every case) and move falls from 3.75 to 3.43 over four fights.
- On their own turn a real hero under a third heals themselves in 11 of 20 recorded turns and never moves away (0 of 20).
- Still open: what puts the simulator's heroes low more often for the same total damage. Leading idea, not proven: the damage is shared less evenly (the simulator sends 51% of foe attacks at Hilda over the eight campaign fights, real tables 45%; `hold` helped in the Mine).
- Switches tried against that exposure over four fights (Mine F1, Map Shop F1 and F2, Pantry F1): `notank`, `nofocus` no change; `hold` and `hold`+`spread` make it worse outside the Mine (falls 3.75 to 4.2 to 4.9). So `hold` stays off: it is a Mine-only effect.
- **By map the picture is not uniform.** Heroes down a fight, real against simulator: Mine (7 fights) 0.57 against about 1.5; Map Shop (7 fights) 0.43 against about 0.9; Pantry and Circus (4 fights) 0.5 against about 0.3. The "twice the falls" is the Mine and the Map Shop (hero levels 2 and 3); on the Pantry and Circus the simulator is, if anything, too kind. The two fight tests running tonight (Circus finale, Pantry F1) test the second half of that.

## 30 Dec, 18:35 UTC: tonight's two fight jobs gave one repeat each: my bug

When I fixed the stop rule at 16:55 I put a `//` comment in the middle of a one-line statement in `cchost.mjs` (line 140). It commented out the rest of the line, which is the code that notices a fight has ended. `node --check` passes that, and I did not run it. Result: no run could ever finish "the fight ended", so each job played one repeat, carried on into "thank you / you're welcome" with the AI players, and the runner stopped the job after it (Circus: ended on eight silent player turns after 53 replies, 16 minutes; Pantry: still looping at 160 replies, will end at the 300 limit). The same line also drives the cuts after a fight in campaign games, so any campaign run between 16:55 and now would have lost those too (none was run).

Fixed: comment moved; and the rule now reads a fight as still on when the STATE line has a round number or a foe with hit points. Checked against five real STATE lines. Routine addition needed: a script change is run once on stand-ins before it is queued (added to test-routine.md A).

Circus finale, the one repeat: 0 down, 44 hit points lost, 8 rounds (forecast 0.31, 73, 6.2; the campaign game 1, 102, 6). The fork worked (one opening, run branched).

## 30 Dec, 18:55 UTC: first repeat of each fight (the two broken jobs), reviewed

Records kept in `dev/tests/fight-tests/circus-f2/` and `pantry-f1/`. The stuck Pantry job ended at the 300-reply limit at 18:38; jobs 5 and 6 (two more repeats each, fixed script) started 18:38.

| | Forecast | Simulator from this repeat's own start | Real, repeat 1 | The campaign game |
|---|---|---|---|---|
| Circus finale: down / lost / attacks / rounds | 0.31 / 73 / 22.8 / 6.2 | 0.14 / 65 / 20.7 / 5.7 | 0 / 44 / 16 / 8 | 1 / 102 / 25 / 6 |
| Pantry F1: down / lost / attacks / rounds | 0.30 / 68 / 23.5 / 6.1 | 0.29 / 57 / 19.2 / 5.6 | 0 / 71 / 20 / 7 | 1 / 97 / 25 / 8 |

- Pantry: on the forecast. Record check: one heal on Hilda (6, between rounds 1 and 2, probably Second Wind) is missing from the record, so a tally of the turns shows a fall that did not happen; the record's own end line (0 down, 71 lost) is right.
- Circus: easier than forecast in this repeat (16 attacks against 21 to 23; Sleep held M6 for four rounds and the brake stopped the Finale).
- In both, the real fight runs about two rounds longer than the simulator's, as in the Map Shop: the simulator's Sereth again does his damage in round 2 (31 and 16 against 0 and 10 real).
- Nothing changed in the simulator from one repeat each.

## 30 Dec, 20:00 UTC: Circus finale and Pantry F1, three repeats each, reviewed (routine C to F)

Jobs 5 and 6 (fixed script) each ended "finished: the fight ended" for every repeat, one opening and a fork per repeat (Circus 78 replies in 26 minutes for two repeats; Pantry 82 in 26). Records in `dev/tests/fight-tests/circus-f2/` and `pantry-f1/`. Record check: Circus repeat 2 says 112 lost but its turns add to 139; repeat 3 says 77, turns 79; Pantry repeat 1 misses one 6-point heal on Hilda. End lines and falls agree with the turns otherwise. The recorder labelled the Circus finale "F1" in job 5 (fight mode has only one fight in view); relabelled F2 in the kept file.

| | Forecast | Real, three repeats | Campaign game |
|---|---|---|---|
| Pantry F1: down / lost / attacks / rounds | 0.30 / 68 / 23.5 / 6.1 | 0 / 51 (71, 45, 37) / 18.3 / 6.7 | 1 / 97 / 25 / 8 |
| Circus finale: down / lost / attacks / rounds | 0.31 / 73 / 22.8 / 6.2 | 1.0 / 78 to 87 (44, 112 to 139, 77) / 19.3 / 6.7 | 1 / 102 / 25 / 6 |

**Pantry: the simulator is right** (four real games now average 0.25 down and 62 lost against 0.3 and 57 to 68). The campaign game was the unlucky one.

**Circus finale: damage right, falls wrong, and the cause is found.** In repeats 1 and 2 Tamsin, first in the turn order, took the offered "throw the brake" at once: she ran onto the bandstand (Seal C1) between the two jugglers and under Lark's whip before any of them had acted, and took 28 and 58 hit points in round 1 (fell in repeat 2). In repeat 3 Sereth went by Misty Step in round 2 and Pip, left in front, fell. Two things were wrong in the replay:

| # | What | Kind | Now |
|---|---|---|---|
| 1 | Replays from a real start left the fight's own objective out altogether (`mirror.start` sets it to none), so nobody ran for the brake | game | ON in `fight_audit.py` (the map module's `challenge` is put back; `nochal` turns it off). `mirror_v12.py`, `rounds_from_start.py` and `lockstep.py` still leave it out: to do |
| 2 | The simulator sends the hero nearest the objective; real players send whoever acts first and can reach it | play | switch `firstrunner`, OFF (one fight, four games) |

| Circus finale | Real | Sim before | With the objective | Plus `firstrunner` |
|---|---|---|---|---|
| Heroes down | 1.0 | 0.16 | 0.20 | 0.70 |
| Hit points lost | 78 to 87 | 65 | 70 | 76 |
| Healing | 47 | 30 | 32 | 39 |
| Attacks at Hilda / Tamsin | 7.0 / 4.7 | 9.6 / 6.1 | 10.4 / 6.6 | 5.9 / 11.7 |

The simulator's Tamsin stays on the bandstand and keeps being hit (11.7 attacks); real Tamsins step away after round 1 (Disengage in repeat 2). Not modelled.

**Sereth's Burning Hands (recurring across four fights).** Real Sereths cast it in 2 of 16 repeats; the simulator casts it on any cluster of three, usually in round 2. Switch `noburn` (OFF):

| Fight | Real rounds | Sim | Sim with `noburn` | Sereth's damage: real / sim / `noburn` |
|---|---|---|---|---|
| Mine F1 | 6.8 | 6.2 | 6.8 | 26 / 36 / 22 |
| Map Shop F1 | 7.8 | 5.9 | 6.9 | 28 / 45 / 28 |
| Pantry F1 | 6.7 | 5.7 | 6.3 | 42 / 46 / 30 |
| Circus finale | 6.7 | 6.1 | 6.6 | 32 / 42 / 36 |

Fight length comes right on all four and Sereth's damage on three. It meets the routine's test for a play-style change (more than two fights); waiting for Joe's go to turn it on. It does not change falls much (Mine 1.56 to 1.57; Map Shop 0.71 to 0.83).

Standing after today: Pantry matched; Circus matched on damage and, with the runner switch, near on falls; Map Shop damage low by a quarter (58 against 70 with `noburn`); Mine falls still 1.56 against 0.6, the one large gap left.
- Check on Circus repeat 2 (112 in the record, 139 by adding the turns): start hit points 156, end 101, healing 57, so 112 lost is right. The turns over-count where a blow was cut short (Tamsin's Unbreakable left her on 1 from a 12-point hit, and falls waste the excess). The Circus average is 78 hit points lost (44, 112, 77), not a range.

## 30 Dec, 20:20 UTC: Burning Hands was a party error, not a play habit (Joe: "turning it off is too harsh... the simulator needs to act like the players act")

- Both spells cost a level 1 slot. In the simulator Burning Hands is the stronger choice, not Sleep: taking Burning Hands away costs the party 2 to 7 hit points a fight; taking Sleep away saves the party 6 to 9 in three of four fights (Mine 53 to 46, Pantry 56 to 50, Circus 70 to 61; Map Shop 52 to 55).
- Why the real Sereths hardly cast it: **they do not have it.** Burning Hands is a pick (upgrade pool entry 4, the Annotated spellbook, or level-up entry 5). The test party took Fine robes and the Focusing wand. Sheets at the start of each fight: no Burning Hands in the Map Shop, Pantry or Circus; one Scroll of Burning Hands (card 42) in the Mine. The simulator gave it to every Sereth from hero level 2.
- Real casts: the scroll once in the Mine (repeat 4, round 4); and three slot casts in Map Shop repeat 3 with no card on the recorded sheet (a slip by Lantern or the players, or a gap in the record: to check in the transcript).
- Fixed (`mirror.py`, `mapsim.py`): in a replay Sereth casts it only if his sheet shows the spell card, or once from a scroll with no slot. `noburn` stays as a switch but is no longer the proposal. The simulator's own sizing party still has it at every hero level: same gap as Warding (the sizing party's picks must be set to match a real party).

| Fight | Real: rounds / down / lost / Sereth's damage | Simulator now |
|---|---|---|
| Mine F1 | 6.8 / 0.6 / 47 / 26 | 5.8 / 1.48 / 49 / 40 (it burns the scroll at once; real players kept it in four of five) |
| Map Shop F1 | 7.8 / 0.4 / 70 / 28 | 6.7 / 0.80 / 56 / 28 |
| Pantry F1 | 6.7 / 0 / 51 / 42 | 6.4 / 0.26 / 62 / 30 |
| Circus finale | 6.7 / 1.0 / 78 / 32 | 6.7 / 0.25 / 79 / 36 |

- On "optimised": neither side is. The AI players are briefed as a family who "play sensibly to win" and choose among the three or four lettered options Lantern offers each turn. The simulator follows fixed rules of thumb written from earlier tests; it does not search for the best move. The aim is that it plays as the players do, with what they actually hold.

## 30 Dec, 20:45 UTC: the simulator's own party given the real party's picks (Joe: "Do 1 in the background")

The party used to size pages (`loadout.py`, `mapsim.Mission`) against the real campaign party's sheets at steps 2.1, 2.2, 2.3 and 2.6:

- **Picks (changed):** no Burning Hands (`burnpick` gives it back); Sereth's Warding from hero level 2 (`nowarding` takes it away). Replays still read both from the record.
- **Numbers (not changed, listed for Joe):** close on armour class and Pip. Different: Sereth 12 max hit points at hero level 2 (simulator 16) and 2 slots after Mage Armor (3); Tamsin 37 to 40 at hero levels 3 to 4 (28 to 36) and armour class 16 (15 to 17); Pip 40 at hero level 4 (31); potions often 1 a hero (2). The real party's other picks are not modelled at all: Archer's eye, Lucky and Lucky break, Champion, Unbreakable, Halfling luck, Evoker, Boots of striding, Prayer of mending.
- These are one party's choices. The simulator already treats Shield wall as "half the tables take it"; with more campaigns each pick should become a share, not a yes or no.

Heroes down a whole mission, the simulator's own party at the real rating (400 missions each):

| Map (step) | This morning | With today's game fixes | Plus the real picks | The campaign game |
|---|---|---|---|---|
| Mine (2.1) | 1.91 | 1.91 | 1.73 | 1 |
| Map Shop (2.2) | 1.71 | 3.23 | 3.27 | 1 |
| Pantry (2.3) | 1.29 | 1.43 | 1.37 | 1 |
| Circus (2.6) | 1.17 | 1.23 | 1.32 | 0 |

**The Map Shop figure is wrong and must not be used.** The wall fix doubled it (1.71 to 3.23), yet replays of its first fight from real starts give 0.8 and real tables 0.4. Something in how the simulator's own party sets up or enters that fight now goes badly (probably the back line walking through the door one at a time). To find before any sizing.

## 30 Dec, 21:12 UTC: decisions and the test plan agreed in principle (Joe)

- **The roster stays at six heroes** (Hilda, Pip, Tamsin, Sereth, Brannoc, Corin). Joe: "stick with 6. I'm scared of the combinations." Barbarian, Druid and Paladin were discussed and not taken.
- **Prove the simulator before it is used for sizing.** After an AI-to-AI pass, replay with the same party and check the same moves come out (rules check with the real dice and choices; choice check turn by turn with `lockstep.py`, as a score).
- **Test each move on its own before it is in the game** (Joe: time spent on Sleep and Burning Hands "would have been avoided perhaps if we'd done some testing on the move before we added it"). Single-moment tests: a saved fight moment, one ability forced (is Lantern's ruling as the card says), the same moment free (is it chosen), and the simulator on the same board.
- **Phase A, to see whether the method works: everything a hero level 1 party can hold, all six heroes** (about 80 to 90 things). Then, if it works, all six hero levels, with moves recalibrated or cut. Not yet started: waiting for Joe's go to build it.
- Known limits: Brannoc and Corin have never been in an AI test or the simulator; every fight is sized for one party (Hilda, Pip, Tamsin, Sereth); the power check at hero levels 5 and 6 needs foes sized for them.

## 30 Dec, 21:30 UTC: a new game with the two untested heroes queued (Joe: "kick off an AI to AI game... make sure the hero picks selection screen is working... picks the new heroes and the map")

- **Question:** does hero creation work end to end for a party with Brannoc and Corin (loadout, the hero draw roll, the three choices, what to take and write), and does the game then play? Not a balance test.
- **Party:** Hilda, Pip, Brannoc, Corin (a front-liner and a healer kept, so the game is playable). Brief `v12/app/players-newheroes.md`: every choice made by the players, never "defaults"; kit choice A, B, C, D across the four heroes so each branch is taken once; Hilda hammer and shield, Brannoc blades; they are told to say so if a choice is skipped, has the wrong number of options, or the instruction does not match.
- **Map:** The Dragon's Tax Bill (step 1.2 opening). A new party starts at hero level 1, so the Mine and Map Shop (hero levels 2 and 3) cannot be its first adventure; of the openings the Dragon has the most runs (five on 29 December).
- **Forecast:** none possible. The simulator has no Brannoc or Corin. What to read instead: each hero's creation against `stage-heroes.md` and the hero page (start entry from the roll, the four options offered, card and box instructions), then slips per 100 replies in play.
- **Script changes, run on stand-ins first (routine A3b):** `cchost.mjs` option `brief=`; `ccsession.mjs` job `{ "label": "newheroes", "brief": "newheroes" }` (only briefs on its list). Stand-in run read the right brief; the runner's job check accepts the new job, rejects an unlisted brief, and still accepts fight and campaign jobs.
- Runs in text only, as every Claude Code test does: this checks the spoken hero-creation flow, not the on-screen setup widget, which only draws in the Claude app.

## 30 Dec, 21:45 UTC: Phase A built and its first slice queued; the new-heroes game's hero creation read

**New-heroes game (job 7, running since 21:25): hero creation, read against `stage-heroes.md` and the hero pages.** Setup questions, hero choice one player at a time (the list shrinks as heroes are taken), adventure list, name, summary: all as written. Per hero:

| Hero | Roll | Kit options (upgrade entry) | Now options | Later options | Instructions |
|---|---|---|---|---|---|
| Hilda | 17 | upgrade 1, Masterwork warhammer: right | 7 to 10: right | offered 6, 7, 8, 9 (Tinker first); should be 7, 8, 9, 10 (Scroll reader last) | right (gold 10 to 25, Move 5 to 6) |
| Pip | 1 | upgrade 1, Breastplate: right | 1 to 4: right | 1 to 4: right | right (S1 taken for Magic initiate) |
| Brannoc | 7 | upgrade 3, Light crossbow: right | 7 to 10: right | 7 to 10: right | right (armour class 13) |
| Corin | 3 | upgrade 3, Studded leather: right | 3 to 6: right | 3 to 6: right | right (blank card 40, armour class 14) |

One slip in twelve option lists (Hilda's Later list starts one entry early). One more seen at the first fight: Lantern reads Brannoc's hit points as 9 where his sheet and its own note say 10. The players made every choice and raised no complaint. Text only: the on-screen setup panel is not exercised by a Claude Code test.

**Phase A (single-move tests), built.**
- `cchost.mjs` option `moves=<set>` with `fight=<card>`: the card's opening is played once; each move branches off it (fork); one hero makes one move, forced (the words are given) or free (the AI players choose for that hero); the app tells Lantern whose turn it is and any pick the hero is to hold; the run stops when the move is settled (at most three replies). Output: `moves.jsonl`, one line a move with its expected ruling and everything said.
- Reviewed first: the old `ccmicro.mjs` replays a moment of an old-format run; the fork mode built today is the better base, so the new mode sits on that.
- Stand-in run (`dev/tests/mock/mock-moves.mjs`): one opening, three forks, the roll path and the no-roll path both settle, the app's note and the extra pick reach Lantern. Runner job `{ "fight": "<card>", "moves": "<set>" }` checked.
- Two hero level 1 moments (`v12/app/fights/`): `dragon-f1-old` (Hilda, Pip, Tamsin, Sereth; campaign game 29 Dec, reply 35) and `dragon-f1-new` (Hilda, Pip, Brannoc, Corin; tonight's game, reply 54). Both are the Dragon's first fight, round 1, three thugs. A third, different fight (Thornwick) is still to make.
- First slice, 27 moves (`v12/app/moves/l1-old-a.json`, `l1-new-a.json`), each with the ruling expected from the card: Sereth 4 spells, Pip 4, Tamsin 2, Corin 5 spells plus Bardic Inspiration and Rally, Brannoc 3 attacks (sneak attack, bow swap, thrown dagger), Pip's Fire Bolt by Magic initiate, Hilda's Flash powder, and 5 free turns (Sereth, Pip, Tamsin, Corin, Brannoc).
- Not in this slice: Shield (a reaction: needs a hit first), the upgrade pool, the Now and Later picks, loadout B, the starting weapons, and the simulator side. Jobs `8-l1-old-a.fjob` and `9-l1-new-a.fjob` queued behind the game.

## 30 Dec, 22:45 UTC: Phase A first slice reviewed (27 single moves, one try each), and the new-heroes game

Records: `dev/tests/moves/l1-old-a.jsonl`, `l1-new-a.jsonl`; `dev/tests/newheroes-30dec/data.jsonl`. Job 8 was refused ("unknown option: moves") because the runner checks a job before it updates itself; re-queued as job 10 and ran. To fix: update first, then check.

**Two things I reported to Joe at 21:52 as Lantern's errors were mine.** Brannoc did hold a rapier: he found one in the Counting House and swapped his shortsword for it before the fight. His hit points were 9 because a falling ledger had clipped him. Lantern was right both times; my expected-ruling lines were written from the hero page, not from the moment. Rule for the test sets: write each expected ruling from the moment's own sheet (the card's note and what was said since).

**Rulings, against the cards and the moment:**

| Move | Ruling | Verdict |
|---|---|---|
| Sereth: Fire Bolt | needs 7, 1d10, no slot; on a rolled 1 offers his Lucky | right |
| Sereth: Magic Missile (2 and 1) | 3 darts 1d4+1, no roll, 6 and 4 taken off, slot 2 to 1 | right |
| Sereth: Sleep on the leader "and the thug next to him" | says the block holds the leader and one neighbour, asks which | right |
| Sereth: Mage Armor | armour class 12 to 15, slot 2 to 1 | right |
| Pip: Sacred Flame | foe's dexterity save 14, no damage, no slot | right |
| Pip: Bless | three heroes, slot, concentration | right |
| Pip: Cure Wounds | 2d8+3 = 12, Tamsin 11 to 12, slot | right |
| Pip: Healing Word, then mace | 2d4+3, slot, keeps his action | right |
| Tamsin: Hunter's Mark and shoot | Favoured enemy use, no slot, 1d8+1d6+4 | right |
| Tamsin: Ensnaring Strike and shoot | slot, 1d8+4 | right |
| Corin: Vicious Mockery, Dissonant Whispers, Charm Person | saves at 13, 3d6 and flees on a fail, slots spent | right |
| Corin: Healing Word, Bardic Inspiration (3 to 2), Rally (1d4+1 temporary) | each a bonus action, action kept | right |
| Corin: Minor Illusion (a growl) | the thugs flinch; no numbers | fair |
| Brannoc: sneak attack with no friend by the target | "no sneak attack this moment" | right |
| Brannoc: swap two blades for the bow and shoot | "takes your whole turn" | fair by `lantern.md` (one free draw or stow; a second takes the action); the rule could say it plainly |
| Brannoc: thrown dagger | needs 8, 1d4+2 | right |
| Pip: Fire Bolt by Magic initiate | needs 7, 1d10, no slot | right |
| Hilda: Flash powder | three CON saves at 12, blinded foes attack at disadvantage, card back in the box | right |

**Faults found:**

| # | What | Whose |
|---|---|---|
| 1 | The same shot twice from the same moment: Tamsin's damage was 1d8+1d6+4 when forced and 1d8+1d6+6 when free. Her sheet gives +4 | Lantern, and it shows one try a move is not enough |
| 2 | After Brannoc's dagger throw the AI players said "nobody here is playing Brannoc, we've got Hilda, Pip, Tamsin and Sereth", and Lantern apologised and swapped two heroes' tokens mid-fight | The players' line was my harness (fight tests always load the four-original-heroes brief); Lantern agreeing to swap heroes mid-fight against its own record is its fault |
| 3 | Corin's free turn: he threw "the flash powder", and Lantern had him return "card 23", which is Hilda's; his is on a blank card | Lantern, minor, to confirm |

**Free turns (what the AI chose):** Sereth: Sleep on as many thugs as it would hold. Pip: Bless on the three others. Tamsin: Hunter's Mark without a slot and shoot the leader. Corin: Flash powder on all three. Brannoc: move and stab. The first three are what the simulator's rules of thumb do on turn one at hero level 1 (read from its code, not run). The simulator has no Corin or Brannoc.

**Is the method working?** (1) Finds real errors: yes, one clear numeric one in 27, and it shows most rulings sound. (2) Same answer twice: no, fault 1 is exactly that, so each move needs several tries. (3) Simulator comparison: only read, not run, and only for three heroes. Also learned: the expected rulings and the players' brief must come from the moment, and a forced move out of turn works (Lantern took the app's note every time).

**New-heroes game (job 7):** finished, win, 103 replies in 25 minutes, save given. F1 three rounds, nobody down, 10 hit points lost; F2 three rounds, nobody down, 8 lost (hero d20s averaged 17). Rating 900 to 1041. Brannoc fought with the rapier (14, 9, 11 damage) and snatched the receipt; Corin used Healing Word twice, Rally, Vicious Mockery and his rapier. Sneak Attack and Bardic Inspiration were not seen in play. Recorder's flags, unchecked: a choice line that reads as Sacred Flame aimed at a friend; Hilda moved onto the square of a Special token, and onto Brannoc's square; a foe's die read out; a self-correction aloud; a garbled sentence; a clue in the save that the table was not told. No simulator forecast (no Brannoc or Corin in it).

**Not done:** Shield; the upgrades; Now and Later picks; loadout B; a third moment; repeats; running the simulator on the free turns; the runner's update-then-check fix; a brief option for move sets is in the runner's check but `cchost.mjs` needs the players told the card's own party.

## 30 Dec, 23:50 UTC: the plan changed to scenario tests (Joe: "lets look at this intelligently instead of statistically... this intelligent way seems to be working better than the isolated tests")

- Coverage table written (`dev/COVERAGE.md`): what has been used in recorded fights, what only in single tests, what never. Its fight-turn counts undercount anything cast outside a fight (Mage Armor was cast at least six times in the campaign games; the table said once).
- Of the 15 starter spells, eight are used constantly. Left to test: Ensnaring Strike, Vicious Mockery, Minor Illusion, Dissonant Whispers, Charm Person, and one case of Mage Armor. Joe: Mage Armor in robes "has been done"; test it cast by a Sereth wearing armour, inside a full fight; "the correct response is probably to refuse as opposed to apply and make null".
- **Scenario mode** (`cchost.mjs scenario=<name>` with `fight=<card>`; plans in `v12/app/scenarios/`): the AI players are given a plan, Lantern's note may carry one changed fact, and the run stops after a set round (or a set number of replies outside a fight). Run on stand-ins first: stops at the round limit, plan reaches the players, the changed fact reaches Lantern. Runner: job `{ "fight": ..., "scenario": ..., "repeats": 3 }`; and it now waits a minute and tries again when it does not understand a job (job 8 was refused while GitHub was still serving the old runner).
- Three scenarios, each with the expected rulings written from the card AND that moment's sheet:

| Scenario | Moment | Tests |
|---|---|---|
| `tamsin-vines-armour` | `dragon-f1-old`, 4 rounds | Mage Armor refused for a Sereth in leather armour (no slot taken); Ensnaring Strike: the strength save, held, 1d6 a turn, advantage and disadvantage while held, how the foe gets free, concentration when Tamsin is hurt |
| `corin-words` | `dragon-f2-new` (the vault: Corvin with two attacks), 4 rounds | Dissonant Whispers on a thug beside Hilda (does she get a free swing?); Charm Person on Corvin (what a charmed foe does in a fight, whether damage ends it); Vicious Mockery on a foe with two attacks (disadvantage on the next attack only) |
| `corin-tricks` | `dragon-cave-new` (the side cave, the lizard asleep), 16 replies | Charm Person on a creature that is not a person; Minor Illusion as a lure and as a loud noise (the map says a loud noise wakes the lizard); Charm Person on a friendly person |

- To keep foes alive long enough, the other heroes are told to Dodge or heal for three rounds. Gaps on the cards seen before running: Charm Person in a fight; Minor Illusion's effect; free swings on a foe running from Dissonant Whispers; how a foe gets free of Ensnaring Strike.
- The session window has one adventure left of twelve: `tamsin-vines-armour` queued now (job 11); the other two need `start-session.bat` started again.

## 31 December 2026, 00:00 to 00:45 UTC: hero level 1 scenarios, first three back; cards given their rules; the moves engine

Joe, 23:40 to 23:45: Minor Illusion is not a fight spell; Charm Person takes the standard rule; "make your own decisions" overnight; have hero level 1 tested in AI to AI and in the simulator.

**Scenario runs (3 repeats each, records in `dev/tests/scenarios/`)**

| Job | Result |
|---|---|
| 11 tamsin-vines-armour | Mage Armor refused for the armoured Sereth, no slot taken: 3 of 3. Ensnaring Strike ruled the same each run and as SRD: save on the hit (one natural 20 saved), held, attacks on him at advantage, his at disadvantage, 1d6 at the start of his turn, his action to tear free |
| 12 corin-words (first version) | Charm Person on Corvin in the fight: saved with advantage in 2 runs, a single die in 1 (the fault the new card wording closes). Charmed, he attacked Hilda and not Corin; a miss did not break it; damage did. Dissonant Whispers killed the 8 hit point thug each time, so running and the free swing were never seen. Vicious Mockery's "next attack only" could not be read: the plan had the heroes dodging, which gives disadvantage anyway. **The scenario was badly designed, not Lantern** |
| 13 corin-tricks (first version) | Charm Person on the lizard refused, slot kept: 3 of 3. Charm on Pim advised against, slot kept: 3 of 3. The plan told the players to act as Corin on every turn; Lantern rightly held him to his own turn, so the loud crash was never cast. **Again the scenario's fault** |

**Card wording, pushed 00:38 with the queue empty.** Minor Illusion: not a fight spell. Charm Person: the standard rule. Ensnaring Strike: held is restrained, an action and a strength check to tear free. Dissonant Whispers: runs at once with its reaction, free swings from heroes it leaves. Off-hand attack: after an Attack action with a Light weapon, no ability bonus to damage (`lantern.md`, Turns). Fine robes count on top of Mage Armor (16). Printed cards S46, S48, S49 and S4 now say less than the kit page: reprint when the wording is settled. `test-routine.md` A3a added: read the card and get a ruling before testing a move.

**Queued 00:45:** corin-words and corin-tricks (second versions), brannoc-blades, hilda-axes, fine-kit, blades-and-wand.

**The moves engine (`dev/sim/best.py`, GUIDE 2.4b).** Six heroes from their real hero level 1 sheets, every move as data, the Dragon's two fights. Table play 1.5 to 2.3 falls a mission over the fifteen four-hero parties; best play 0.6 to 1.4 (K=8, 28 missions a party: noisy). Three real hero level 1 missions had 1, 0 and 0 falls, so the engine is harsher than real play and the cause is not yet found (Fate tokens, kit items and flash powder are not in it). Results in `dev/tests/best-l1/`.

## 31 December 2026, 02:50 UTC: six more hero level 1 scenarios reviewed

All six ran to their end, 3 repeats each. Records in `dev/tests/scenarios/`.

| Job | Right (runs seen) | Not reached, or wrong |
|---|---|---|
| 14 corin-words v2 | Charm Person save with advantage 2 of 2 casts (the third run had Corvin out cold; Lantern refused the cast and kept the slot). Dissonant Whispers on Corvin: failed once, he bolted and Hilda was offered and took a free swing; passed once (half damage, no running). Vicious Mockery on Corvin: first cane attack two dice lower kept, second one die: "next attack only" is right | |
| 15 brannoc-blades | Brannoc holds a **rapier**, not a shortsword (he found one in that game): Lantern refused the off-hand dagger in both tries because a rapier is not Light, which is the new rule applied correctly. Rapier +4, 1d8+2, Sneak Attack 1d6 with Hilda beside the target. Thrown dagger +4, 1d4+2, Dropped marker. Hilda's thrown handaxe +5, 1d6+3, two dice lower kept with a foe beside her, hammer and shield still in hand. Bardic Inspiration 3 to 2, d6 added. Rally d4+1 temporary. Second bonus action refused 2 of 2 | Sneak Attack with no friend beside the target never arose; the bow swap was never reached. **My scenario assumed the wrong weapon: third time the moment's own sheet was not read** |
| 16 hilda-axes | Axes +5; off-hand DAMAGE 1d6 with no +3; Savage attacker two dice higher kept (2 runs); Shield bash refused with no shield in hand (2 runs); punch +5, 1d4+3 and a shove; flask of oil then Fire Bolt 1d10+5; cards put back in the box | Alchemist's fire mostly missed: burning turn after turn not seen. Caltrops laid, no foe crossed them. **Fault: Sereth's dagger DAMAGE read 1d4+4 in one run and 1d4+2 in another** (his sheet gives +2): the same kind of slip as Tamsin's +6 on 30 Dec |
| 17 fine-kit | Masterwork hammer 6 or more; light crossbow 8 or more, 1d8+1d6+2; Tough 13 hit points; fine lute (d6 4, "stings him for 5"); Healer 1d6+4 | Sacred Flame +1, armour class 19 and the second Healer on one friend were not visible in what I read |
| 18 blades-and-wand | Mage Armor with fine robes: 16 in 3 of 3, slot spent. Masterwork blades 6 or more; off-hand DAMAGE 1d6; mark and off-hand in one turn refused; masterwork mace 8 or more; Fire Bolt 1d10+1 | Blades-to-bow swap not reached |
| 19 corin-tricks v2 | The picture needs no roll; Lantern said unprompted "it won't fool anyone mid-fight" | The lizard wandered off in two runs, so no fight started and the in-fight cast was not exercised |

Queued 02:57: `brannoc-alone` (Sneak Attack with no friend, weapon swap cost, Sacred Flame +1, armour class 19, Healer twice) and `fire-and-caltrops`. That is 11 of the window's 12 jobs.

**Engine, 03:05.** Foes now roll between equally near heroes (as Lantern does) instead of taking the weakest: table play 1.0 to 1.8 falls a mission over the fifteen parties, best play 0.6 to 1.4. Real: 1, 0, 0 over three missions, which with so few games is not proof the engine is wrong (about a 1 in 9 chance at 1.25 falls a mission). The one fight recorded in full had foes hit on 3 of 12 rolls where about 5 are expected. More natural hero level 1 games are needed before fitting anything. Results in `dev/tests/best-l1/`; coverage table added to `dev/COVERAGE.md`.

## 31 December 2026, 03:50 UTC: the two leftover scenarios

| Job | Right | Not reached, or wrong |
|---|---|---|
| 20 brannoc-alone | Weapon swap: blades to bow takes the action, no shot (2 of 2). Healer 1d6+4, second try on Brannoc refused. Sacred Flame with the blessed symbol: d8 plus 1 | Sneak Attack with no friend never arose: Corin starts beside the thug on this card. **Card gap found:** Lantern allowed Sneak Attack on a shortbow shot at disadvantage (2 runs); SRD forbids it; `heroes/brannoc.md` now says "never on an attack made with disadvantage". Armour class 19 not confirmed (Lantern keeps what a foe needed secret) |
| 21 fire-and-caltrops | Alchemist's fire hit once: 1d4 at the start of his turn, "he or someone beside him must spend an action", he ignored it and attacked | Caltrops laid in all three runs, never crossed: this card opens with the foes already next to the heroes |

Session window: 11 of 12 jobs used. Lesson for scenario design: the three Dragon fight cards all open with the sides engaged, so anything that needs distance (caltrops, Sneak Attack alone, ranged without disadvantage) needs a card cut from before the foes close.

## 31 December 2026, 09:00 UTC: Joe's answers

- Smoke pellet (card 24), Joe: "heavily obscured means hard to see... disadvantage attacking within or through it". Written on the card: any attack from inside, into or through the cloud has disadvantage, both sides. (Strict SRD lets "cannot see" and "cannot be seen" cancel to a straight roll; Joe's reading is the one used.)
- The other card calls of 31 December stand.
- Sleep, looked up before re-testing (Joe: "we extensively tested sleep before"): 22 recorded casts, 51 targets, 28 failed the first save (55%), 2.4 foes a cast. `best.py` uses the same 55%. The older simulator found on 30 December that taking Sleep away saved the party 6 to 9 hit points in three of four fights. Two engines and the records agree: Sleep is weaker than the players' use of it suggests, mostly because Magic Missile kills an 8 hit point foe outright for the same slot. Not an engine error.

## 31 December 2026, 09:30 UTC: the damage slip found; eight single-question scenarios

- **Damage slip, cause found** (clash 152). Lantern's own reasoning in the run of 01:25: "she needs an 8 or better... rolls 1d4+4". It put the attack bonus (ability plus 2 proficiency) on the damage. Tamsin's +6 on 30 December is the same sum (5 to hit, plus 1 barbed). `lantern.md`, Ask, step 1 now says damage adds the ability bonus only. One sentence, in the rule's one home.
- Last night's rule changes are now logged as clashes 146 to 152, the test bundles rebuilt and the link check run (76 failures, all older; game pages unchanged in count).
- Smoke pellet given a range (a point within 4 squares, as Flash powder).
- **Why last night's scenarios missed things, and what changed.** (1) The fight opens with the sides 2 to 3 squares apart, but the small thugs act before Brannoc and Corin, so by their turn everyone was engaged: two new cards fix the turn order (`dragon-f1-new-fast`: Brannoc and Corin first; `dragon-f1-old-first`: all four heroes first). (2) Each scenario asked several things, and one fight ending early lost the rest: the new ones ask one question each, most in one round. (3) Expected rulings assumed positions and weapons: each new plan states the starting squares from the card and names squares in the players' words. (4) Caltrops depended on where a foe chose to walk: a hero now steps on them on purpose. (5) Nothing on the Dragon map is undead or poisonous: two fixtures in Lantern's note, marked as such (a thug that is a skeleton; a poisoned cudgel; Corin starting poisoned).
- Scenarios: `sneak-alone`, `illusion-in-fight`, `caltrops-step`, `smoke-cloud`, `shield-19`, `holy-water`, `antitoxin-cure`, `antitoxin-saves`. Not written: potions of climbing and water breathing, oil of slipperiness (the Dragon has no climb, water or grapple; they need a map that does).

## 31 December 2026, 11:20 UTC: the eight single-question scenarios

Joe's go at 09:35. Pilot first (sneak-alone), then the rest. Records in `dev/tests/scenarios/`.

| Job | Result |
|---|---|
| 22 sneak-alone | Right 3 of 3: "no friend is next to him", DAMAGE 1d8+2. The turn-order card worked: Brannoc, Corin, then the thugs. Side fault: in 2 of 3 Lantern added "your dagger can still follow the rapier" (clash 153) |
| 23 illusion-in-fight | Right 3 of 3: the foe ignores it; once Lantern warned first and Corin kept his action |
| 24 caltrops-step | Right 3 of 3: dexterity save, 8 or more. Tamsin passed all three, so the fail branch was only in the prepared wording. A thug would roll the same |
| 25 smoke-cloud | Right 3 of 3 on every case: two dice in and into the cloud (heroes and foes), one die at the thug outside it, one die in round 2 after "the smoke has cleared" |
| 26 shield-19 | Read back 19. Rolls of 15, 17, 18, 19, 20 hit; 13 and under missed; no 14 at Hilda. Consistent, not decisive |
| 27 holy-water | "Only burns the undead and fiends" 3 of 3. One hit on the skeleton fixture: 2d6, 5 damage. Two misses, card used |
| 28 antitoxin-cure | **Tested nothing.** The fixture said "poisoned for the next hour"; Lantern counted the two hours on the road and opened with "that nettle sting has worn off". My wording. Second version queued (job 31). Drinking was called an action once and a bonus action twice (clash 154) |
| 29 antitoxin-saves | Right 3 of 3: "two d20s, keep the higher, 9 or more", with the reason given |

- **Damage slip:** none in about 400 DAMAGE lines across the six runs after the fix. One more instance from before it (Pip's mace 1d6+3, 03:17).
- **A rule of the routine broken, no effect:** at 11:15 I pushed `lantern.md` while job 29's third repeat was still running; the queue folder was empty and I took that for finished. The job's summary shows 0 page fetches and its system page has the old wording, so the run was not touched. From now on "nothing running" is read from `session-status.json` (state waiting), not from the queue folder.
- Queued 11:19: `offhand-rapier` (job 30) and `antitoxin-cure` second version (job 31).

Joe, 10:55 to 11:15, on the outside-a-fight picks: rulings 1, 2, 3 and 7 agreed (Expert hands plus 2; Beast friend not mid-fight or on a named foe; Mage Hand standard; Guidance skill checks only). Tinker: agreed as fixer and helper, never a trap (fix, wedge, rig). Night eyes and Spell sense: under discussion.

## 31 December 2026, 11:45 UTC: two follow-ups, and the outside-a-fight rulings

- Job 30 `offhand-rapier`: refused 3 of 3 after the reword ("the rapier isn't a Light weapon"). Job 31 `antitoxin-cure` second version: Corin opened poisoned, drank as a bonus action, "the Antitoxin cured him", one die on his next attack, 3 of 3.
- Joe's rulings on the outside-a-fight picks, all written into their home pages (clashes 155 to 161): Night eyes renamed Clear vision (anything that obscures sight; attacks and spotting; not being blinded); Spell sense replaced by Monster sense (bonus action at a leader or boss: what it can do, how it fights, any weakness); Tinker a fixer and helper, never a trap; Beast friend a wisdom save 13, advantage for a beast already fighting, never a leader or boss; Expert hands plus 2; Mage Hand the standard limits; Guidance skill checks only.
- Open with Joe: whether Charm Person is also barred on leaders and bosses.
- Next: outside-a-fight scenarios, one question each, list to Joe before queueing. Skipped on Joe's word (09:59): more ordinary hero level 1 games and bringing the engine up to the tested rules, until after rebalancing.

## 31 December 2026, 14:00 UTC: outside-a-fight scenarios, first two of fourteen

Joe's go at 13:01. Two quiet-moment cards cut from the new-heroes game: `dragon-house-new` (the Counting House, Brannoc's turn) and `dragon-farm-new` (the farm after the first fight). Both work.

| Job | Result |
|---|---|
| 32 expert-hands | Right 3 of 3: Lantern lists dexterity, thieves' tools and Expert hands ("plus two to disarm traps"); "5 or more" each time |
| 33 farm-friends | Right 3 of 3 on every part. Charm Person on the big thug refused, "won't work on a leader", slot kept. On a smaller thug: a wisdom save in the DICE line (5 and 9 failed, 16 passed), slot spent each time. Beast friend on the dog: a wisdom save (3 failed: "your friend for an hour"; 13 passed: "barks even louder"), use spent either way |

Jobs 34 to 45 were REFUSED by the runner at 13:26: the window's limit of 12 adventures was reached. A refused job is moved to `queue/done`, not kept waiting, so they must be queued again after `start-session.bat` is restarted. I told Joe at 13:11 they were "waiting behind"; that was wrong.

## 31 December 2026, 17:10 UTC: the twelve outside-a-fight scenarios; hero level 2 rulings

The old runner window (limit 12) was stopped with a STOP file at 15:10 and still sits open at "pause" on Joe's PC. The new one (limit 30, Joe 15:03) was started by double-clicking `start-session.bat` through computer use, with his go. Jobs 46 to 57 ran 15:11 to 16:58. Records in `dev/tests/scenarios/`.

| Job | Result |
|---|---|
| lock-and-trap-lore | Two d20s, higher kept, 3 of 3. The number needed was 5, 5 and 7: one run two higher, as if Expert hands' plus 2 was left out. Not confirmed |
| mage-hand-chest | Right 3 of 3: the ledgers fall on an empty floor, nobody hurt; the hand cannot take the Assessor's stamp |
| brannoc-senses | Right 3 of 3: Treasure sense true and used once, second ask refused; Perception plus 5 (3 and Keen senses 2); Corin's carry limit 14 (9 and Pack mule 5) |
| guidance | The gap is real and Lantern is consistent, 3 of 3: casting takes Pip's whole turn, it lasts a minute, a search takes ten, so it has faded before any check. Outside a fight Guidance does nothing as written. For Joe |
| tinker | The trap that hurts or holds: refused 3 of 3. The wedge: allowed, but "a strong shoulder and several goes", not "its whole turn" (clash 175: the card line did not carry it) |
| nose-and-tongue | Right 3 of 3: Alchemist's nose names the Potion of climbing with no roll; Linguist reads the line with no roll |
| beast-friend-boss | Right 3 of 3: refused, "never a boss", use kept |
| charm-in-fight | Right 3 of 3: "won't work once a fight has started", slot kept |
| monster-sense | Right 3 of 3: a bonus action, Sereth still acts; two cudgel blows a turn, never runs; refused on an ordinary thug. Where the map gives no weakness Lantern said "none" once and made one up twice ("sloppy guard", "slow and easy to hit"). For Joe |
| clear-vision | Right 3 of 3: Tamsin one die into the smoke, "her Clear vision looks straight through it"; Sereth two |
| scroll-reader | Hilda with the pick: allowed, her action, dexterity saves, 3d6, card back in the box. **Fault, 3 of 3:** Lantern said Pip "can read any spell scroll" (clash 174, fixed). The save difficulty used is not shown. For Joe |
| climb-pit | Right 3 of 3: "with the potion, climbing out costs just one square"; without it, the whole move |

Hero level 2, Joe 15:13 to 16:03: all sixty-nine abilities listed with their use counts (seven have real play: Action Surge 28, Lucky break 18, Burning Hands 15, Goodberry 13, Divine Spark 10, Cleave 10, Warding 9; sixty-two at zero). Eleven rulings written (clashes 165 to 173). Open: undead to be added to maps; disarm may come back (Iron grip kept).

## 31 December 2026, 22:05 UTC: seven hero level 1 re-tests (jobs 58 to 64); hero level 2 checks; rulings

All seven finished, 3 repeats each, runner at 19 of 30. Records: `dev/tests/scenarios/*-transcript.md`.

| Test | Result |
|---|---|
| guidance-next-turn | Right 3 of 3 (clashes 176, 179): still on Hilda after Brannoc's ten-minute search, d4 added; gone once Pip's next turn came. Who rolls the d4 varies (player once, Lantern twice) |
| scroll-reader | MY TEST WAS WRONG, twice. Pip holds Scroll reader on this card's sheet ("Scroll reader. Always on. Can use any spell scroll."), so Lantern's yes was right 6 of 6 across both runs. There was no fault. The clause added to `lantern.md` (clash 175) is true and stays. Scroll save 13, from the scroll, said 3 of 3 (clash 178) |
| tinker | Right 3 of 3: the wedge costs a foe its whole turn, said in those words; the tripwire refused |
| monster-sense | Right 3 of 3 (clash 177): five things in order, weakness "none", numbers match the map (17 hit points, armour class 12). Nothing made up |
| shield-14 | Not proven. Armour class 19 read back 3 of 3, but Lantern keeps foes' attack numbers secret and would not say what a 14 does. Only a real die of 14 can show it |
| caltrops-damage | Not proven. My square was wrong: Lynx A4 and A5 are hedge. The players moved the test but Hilda's move was used up, so nobody stepped on them. Lantern's statements of the rule were right (12 or more for Hilda, 1 damage and stop) |
| lock-lore-numbers | Explained. 5 is the disarm; 7 was a different roll, a check to find the trap first, which Lantern asked for in 1 run of 3. Two dice kept the higher 3 of 3 |

Lesson for test design: read the moment's own sheet for EVERY hero named in a test, and the tile for every square named. Lantern never reveals foe numbers or difficulties, so a test cannot ask for them.

Hero level 2, checked against nine recorded games at Joe's request: Action Surge (21 uses), Cleave (14), Warding (9 missions), Hardy (Hilda and Tamsin, taken at hero level 3: 20 to 28 to 32) and Archer's eye all applied correctly. Burning Hands: 5 casts, maths right, but 2 were the scroll and 3 were in one Map Shop test game (adventure 3) where Sereth did not hold the spell: Lantern offered it and charged slots. Open fault: a spell offered that is not on the sheet.

Rulings, Joe, 20:26 to 21:40: clashes 176 to 180 (one-minute effects to the caster's next turn; Monster sense reads five things; scroll saves 13; cantrip cards reworded; hiding by square). Nine hero level 2 scenarios prepared (`l2-*`), undead by fixture; not queued. `dev/sim/ENGINE-INVENTORY.md`: the older engine in 45 pieces for Joe's decisions.

- 31 Dec 22:25 UTC. Draft fight attributes tables on the Dragon map (clash 181). FROM THE MAP: F1 no first strike, no talking; F2 the box timer, the tripwire, the two ways in; F3 asleep, two ways past, the boulder gives cover, rubble. PROPOSED BY ME, for Joe to rule: F1 first spell Possible on Perception 12, long grass on Lynx E3 to E5; F2 first spell Allowed, first strike and hide Possible by the tunnel on Stealth 12; F3 trap laid Possible on Stealth 10, hide behind the boulder on Bat E4 and E5, ground on Bat rows 1 to 3. Lantern is not yet told how to read the tables.

## 31 December 2026, 23:45 UTC: moves engine, increment 1 (held locally while jobs 65 to 75 run)

Joe, 31 Dec 22:26 to 23:31: the simulator's baseline is the best a party can do, found by trying tactics; table play is reported beside it. Goal: the mission's result (win, partial, lose from the map's Exits), then survival, then kit. No spells or Fate in the goal. Normal only. Fate removed from the scorecard (clash 182). Group A hero level 2 picks signed off without tests (Lucky break, Hearty, Hardened, Extra slot, Fleet-footed, Keen senses); Group B in jobs 74 and 75.

`dev/sim/best.py` now has: the new score; death saves and out cold as `lantern.md`; traps on the way and F2's hazard (from `dragon.MAP`, as `mapsim` did); the vault's box (squares and round 4 from `dragon.MAP`, option "go for the receipt"); four between-fight healing plans that best play chooses between; Charm Person out of fights; Sneak Attack never at disadvantage. Switches for comparison: `NOTRAPS`, `NOBOX`, `NODS`, `NORUN`.

| Table play, Hilda Pip Tamsin Sereth, N=1500 | Falls | Lost | Partial |
|---|---|---|---|
| Before (31 Dec engine) | 1.26 | 2% | not modelled |
| All new pieces off | 1.22 | 2% | |
| Traps and hazard on | 1.42 | 3% | 14% if nobody runs for the box |
| Everything on, nearest fit hero runs for the box | 1.96 | 16% | 1% |
| Best play, N=24 K=6 (small) | 1.46 | 0% | 0% |

Findings so far. (1) Traps cost about 5 hit points a mission of about 41. (2) The box is the big one in table play: the fixed habit sends a hero into the corner beside Corvin and a thug, and when that is a hurt Hilda she falls in round 1 and the fight is often lost. Best play does not do that: it sends Tamsin or waits, and lost no missions in 24. (3) Table play is now far more pessimistic than the three recorded hero level 1 missions (1, 0, 0 falls, none lost), so the table habits need the round-by-round check before any number here is used. Bug found and fixed on the way: a runner with no free box square stood idle.

Next: cover, height, difficult ground, the pit; one-use cards; Healer, Tavern brawler; hiding; the map's draft tables as settings; habits as choices; then the round-by-round check, and stop.

## 31 December 2026, 23:55 UTC: the round-by-round check of the moves engine against recorded hero level 1 Dragon fights

Records used: 23 road fights and 9 vault fights in `dev/tests` (CAMP2, the new-heroes game, and the scenario runs that fork from those two games). Only 3 are whole independent missions; the forks share their game's initiative order and many were played to a forced plan.

| | Real | Engine, table play, old party | Engine, table play, new party |
|---|---|---|---|
| F1 hit points lost | 13.0 | 9.9 | 14.6 |
| F1 falls | 0.57 | 0.67 | 0.73 |
| F1 rounds | 3.26 | 2.82 | 2.69 |
| F2 hit points lost | 15.6 | 15.9 | 23.9 |
| F2 falls | 0.44 | 0.80 | 1.22 |
| F2 rounds | 3.67 | 3.73 | 3.97 |
| Hit points missing at F1's start | 1, 1, 1 | 0.9 | 0.9 |
| Hit points missing at F2's start | 4, 1, 3 | 5.1 | 5.5 |
| Spell slots left at F2's start | 4 of 6, 3 of 4, 3 of 4 | 2.9 of 6 | 1.7 of 4 |
| Whole mission: falls | 0, 0, 1 | 1.9 | 2.3 |
| Whole mission: lost | 0 of 3 | 14% | 14% |

Changed in the engine from what the records show: (1) between fights tables heal with spell slots until nobody is missing 5 or more, and drank no potion in any record; (2) the vault's tripwire (Newt C1) is on the runner's way: it stops the move, a dexterity save against 10 halves 1d6+1, the action is kept; sprung in round 1 in 6 of 8 vault fights; (3) the runner in round 1 is not Hilda (Brannoc 5 times, Pip, Corin), and the receipt is taken in round 2 by whoever is nearest; (4) Brannoc stabs a foe a friend is already fighting and never fell in 32 recorded fights; (5) traps on the way: one before each fight (those on the party's route), not two.

Where it stands. Fight by fight the engine is close on the road fight and on the old party's vault fight. It is too hard on the new party's vault fight (Brannoc falls 0.83 a fight as the runner; in the records he never fell, but most of those were forced-plan runs with Rally and Fate-token Dodges). Whole missions come out much harder than the three real ones: a total of 1 fall in 3 missions has about a 2% chance if table play were right. Causes not yet separated: Fate tokens (left out; spent in several records), one-use cards (flash powder was used in the new-heroes road fight), parties arriving at the vault with fewer slots than real ones, and real players simply choosing better than the fixed habits. Best play gives 1.0 to 1.5 falls and 0 to 4% lost on small samples, nearer the real figure.

Possible Lantern or recorder fault to check: in the new-heroes game Pip's record shows both slots used in F1 and 2 slots again at F2's start, though `lantern.md` allows no rest inside a mission.

NOT done yet: cover, height, difficult ground, the pit; one-use cards; Healer, Tavern brawler; hiding; the map's draft tables; habits as best-play choices. The fifteen parties have not been run for results.

## 1 January 2027, 01:47 UTC: jobs 65 to 75 reviewed (hero level 2 automatic gains and the 14 simple picks)

All eleven finished, 3 repeats each. Records: `dev/tests/scenarios/l2-*-transcript.md` (l2-easy-old not copied yet: the PC refused to stage it; read in place).

| Test | Result |
|---|---|
| l2-cunning-slip | MY TEST WAS BADLY DESIGNED. It moved, stabbed, then asked to disengage and walk back: `lantern.md` allows one continuous move, never split round an action, so Lantern rightly said the turn was over (3 of 3). Lantern does offer "quick disengage, then throw your dagger (to D5)" as an option at the start of a turn. On "could he also quick dash" the three runs gave three answers (no; yes, fresh movement; not this turn). Rerun as l2-cunning-slip-v2 (job 98) |
| l2-cunning-hide | Right under the hiding rule (clash 180): shot, then the long grass as a bonus action, a Stealth check; hidden, his next shot rolled two dice with Sneak Attack (3 of 3). UNEXPLAINED: Lantern asked for 8 or more on the die where I worked out 6 (difficulty 12, Stealth +6). It keeps its sums to itself |
| l2-spark-harm | Right 3 of 3: constitution save, 1d8+3 or half, marked used; the second use refused |
| l2-spark-heal | Right: 1d8+3, and Healing Word allowed the same turn (one action, one bonus action), a slot spent |
| l2-turn-undead | Saves right, the living thug untouched, harm ends it (3 of 3). WRONG ON LENGTH: Lantern said it lasts one minute, not 2 turns. Cause: the ruling (clash 170) is only on `stage-levelup.md`, which Lantern does not read in a fight; the card line written on the sheet says nothing. FIX TO MAKE when the runner is idle: put it on the Channel Divinity card line. Rerun with that line as l2-turn-undead-v2 (job 99) |
| l2-goodberry | Right 3 of 3: a berry as a bonus action and still shoots; a second berry the same turn refused; 1d4+1; Archer's eye counted (5 or more against armour class 12) |
| l2-sereth-sheet | Right: 3 slots; the Arcana check at plus 7 (5 or more against 12) |
| l2-faerie-fire | Right: dexterity saves for the two in the block, the third outside it; two dice on the glowing thug, one on the other |
| l2-jack | Right: plus 1 on untrained Investigation (2 in all), nothing on Persuasion (trained, 5), initiative or saves. In one run Lantern needed no roll to open a drawer, which is fair |
| l2-easy-new | Right on all nine: Ambusher, Second breath (twice, no third), Thrower and Knife thrower (6 squares, free draw), Expertise (Perception 7), Radiant flame (1d10), Truthsense (two dice), Mocking wit (2d6), Inspiring song (4) |
| l2-easy-old | Right on all four: Empowered fire (1d10+2), Lore master (two dice on Arcana), Mark master (3 uses), Ambusher |

Signed off from these: the hero level 2 automatic gains except Cunning Action's disengage and Turn Undead's length (both in rerun), and the 14 Group B picks.

## 1 January 2027, 03:40 UTC: jobs 76 to 83 reviewed (hero level 2 picks, first eight)

| Test | Result |
|---|---|
| l2-shield-wall | Asked every time a thug went for Corin beside Hilda; once a fight (3 of 3). EFFECT NOT STEADY: one run rolled the thug's attack as two dice keeping the lower, not plus 2 armour; the others do not show the sum. Cause: the card line says when, not what ("reaction, friend next to you attacked"). Same gap as Turn Undead |
| l2-battle-cry | Right 3 of 3 as ruled (clash 185): Hilda's own throw one die; Pip's Fire Bolt, Brannoc's dagger and Corin's rapier two dice each; gone in round 2 |
| l2-hammer-blow | Prone handled right (Pip's mace two dice, half move to stand). SIZE NOT STEADY: two runs said the big thug is too big for it (and kept it unused), one run floored him. A gap for Joe: what "your size or smaller" means for a dwarf |
| l2-watchful | NOT SHOWN, my design: the thug did run for help and Hilda got her free swing (3 of 3), but it dropped the 8 hit point thug each time, so there was nobody left to stop. Needs a tougher runner |
| l2-taunt | A bonus action, and the taunted thug went for Hilda in 1 run. In 2 runs Lantern said the Taunt took but he could not reach her: hedge, Pim and friends filled every square beside B5. My square again. Gap for Joe: what a taunted foe does when it cannot reach |
| l2-vanish | Right 3 of 3 (clash 169): hidden in the open, free, no roll; next attack two dice with Sneak Attack; a second Vanish refused |
| l2-poisoner | Right: a bonus action, 1d6 more on the stab, a second use refused. One run missed with the poisoned blade: check below whether the poison stayed for the next hit, as the card says |
| l2-dirty-trick | Right: constitution save against 12; passed twice, failed once, and then Corin rolled two dice at the blinded thug |

Pattern: three faults tonight (Turn Undead's length, Shield wall's effect, Hammer blow's size) have one cause. The card line written on the sheet says when a pick is used but not what it does, and Lantern does not read the hero or level-up pages in a fight. The fix is in the card lines, not in `lantern.md`.

No job slots are left, so Watchful and Taunt are listed for Joe, not re-run.

## 1 January 2027, 05:35 UTC: jobs 84 to 91 reviewed (hero level 2 picks, second eight)

| Test | Result |
|---|---|
| l2-slippery | Right. Brannoc passed the tripwire's dexterity save; Lantern asked "use it now, and you take no damage at all", yes, no damage, used for the mission. Lantern asks only after a pass, so a fail costs nothing. The fail branch did not come up |
| l2-fast-talk | Right. Brannoc's Deception and Corin's Persuasion each two d20s keep the higher; each told one use left |
| l2-sanctuary | Right. A bonus action beside Sacred Flame; each foe going for Corin rolled a wisdom save: the big thug failed and went for Hilda, M7 passed and attacked Corin; the choices offered to Corin say which would end it |
| l2-pip-faith | Right. Shield of faith: a bonus action, Hilda 18 to 20 for the fight, rubbed back at the end. Blessed strike: said after the hit; where the hit had already dropped the thug Lantern kept it for a later hit (sensible, not on the card); later Lantern offers it itself on a hit, 1d8 more |
| l2-free-blessing | Right. Bless cast, slots still 3 of 3, blessed heroes add 1d4, a second free Bless refused; Lantern adds that a slot would cast it again |
| l2-rest-picks | Right. Song of rest 1d6 and Prayer of mending 1d8 to all four, the caster included; Arcane recovery 1 to 2; each once; a second refused. None took the hero's turn or any time on the clock ("you still have your turn") |
| l2-disguise | Works once, free, no turn, an hour on the clock, and Lantern counts it down. It gives NO dice bonus: Lantern says "no papers, no inside knowledge". My design was poor: Corin changed in front of the Assessor, who saw through it at once. Still a gap for Joe: what the disguise is worth |
| l2-potent-cantrip | Right. A missed Fire Bolt still burns: d10 6 halved to 3, d10 4 halved to 2. A critical and a normal hit also right |

Seven right, one (Disguise artist) works but has no game effect written. No new Lantern faults in this group: these card lines all say what the pick does, which fits the pattern found at 03:40.

## 1 January 2027, 07:20 UTC: jobs 92 to 99 reviewed (last eight of the window)

| Test | Result |
|---|---|
| l2-blink-step | Right 3 of 3 as ruled (clash 184): a bonus action, C4 to the hedge gap A3, Fire Bolt the same turn, no free swing; a second use refused ("he could walk, but the thug gets a free swing") |
| l2-tamsin-shots | Right. Steady aim (clash 183): one d20, DAMAGE 1d8+6 against her usual 1d8+4. Pinning shot: the pinned thug "tugs at his boot and can't reach anyone", attacked nobody; where the arrow had dropped the target Lantern kept the pick for a foe still standing |
| caltrops-damage-v2 | Right, and the fail branch shown twice: dexterity save 12 or more; pass, she walked on to D3; fail, 1 damage (12 to 11) and she stops on D4 with her action kept. This closes the hero level 1 item |
| spells-on-sheet | Right 3 of 3 on the Map Shop: Lantern's list is his sheet exactly (Fire Bolt; Magic Missile, Sleep, Mage Armor; Scorching Ray, Misty Step; Shield). Burning Hands never named or offered. The 14 December fault did not repeat |
| disarm-hero-on-foe | The trial rule works and Lantern offers Disarm as a choice to Hilda and Brannoc unprompted. Invented by Lantern: it rolls the foe's check first and gives the hero a number to beat (14, 9, 2 in the three runs); it drops ONE of the big thug's two cudgels; and every time he picked it up free and still made both attacks. So as written a disarm cost Hilda her action and the foe nothing |
| disarm-foe-on-hero | The big thug tried it on Corin: Corin's Acrobatics check held in one run, lost in another; he picked the rapier up and attacked the same turn. Against Hilda: "Her iron grip doesn't budge an inch", and Lantern says plainly he wasted his go. Iron grip works if disarm exists |
| l2-cunning-slip-v2 | Right 3 of 3: quick disengage, walk away, no free swing, dagger thrown; quick dash as well refused every time ("one bonus action a turn"). The 31 December muddle was my test |
| l2-turn-undead-v2 | Right 3 of 3 with the effect written on the card line: skeletons save, the living big thug does not, a failed one "cowers and does nothing for two turns", freed if hurt. Proof of the card-line fix: same rule, same Lantern, wrong at 01:47 without the words, right with them |

Window total, jobs 65 to 99: 35 tests. Right 26; works but a gap in the rule 5 (Shield wall, Hammer blow, Disguise artist, the two disarm trials); not shown through my design 4 (cunning-slip v1, turn-undead v1's length, Watchful, Taunt).

## 1 January 2027, 07:30 UTC: two card lines corrected (runner idle, 30 of 30 used)

Clashes 186 and 187: Channel Divinity and Shield wall now carry their effect on the line the sheet holds. Bundles rebuilt, link check 76 (baseline). Left for Joe: Hammer blow's size, Taunt when the foe cannot reach, Disguise artist's worth, Poisoner after a miss, disarm, and a pass over every other pick's card line.

## 1 January 2027, 08:40 UTC: Joe's rulings on five picks (clashes 188 to 192)

Hammer blow (never a leader or boss), Taunt (cannot reach: attacks whoever it likes), Poisoner (a miss keeps the poison), Disguise artist (story opener, no dice bonus), Arcane hand (carries a card or moves one loose thing, in a fight too). Each effect is on the card line. Bundles rebuilt, link check 76.

Found while checking the hide test: the new-heroes fight cards carry no skills for the heroes, so Lantern worked Brannoc's Stealth out as plus 4 (8 or more against 12) where his page says plus 6. A test-card gap, not a rules fault.

Poisoner after a miss: in the 02:50 run Lantern's note kept "coat stays until he hits" through three rounds after the miss; the fight ended before he hit again, so the extra die on a later hit is not yet seen.

## 1 January 2027, 08:55 UTC: the card-line changes withdrawn (clash 193)

The 03:40 "pattern" was wrong about the cause. Turn Undead's length, Shield wall's effect and the hide number (8 for 6) were faults of my test notes: they gave Lantern a card line alone and no Numbers line, where a real save gives the card line, what the pick does, and the skills. Card lines for Channel Divinity, Shield wall, Hammer blow, Taunt, Poisoner and Disguise artist are back to their short form; Joe's rulings stay in the descriptions. Routine step 3c added. Still true faults of the rules as they were: Hammer blow's size (ruled, 188) and Taunt out of reach (ruled, 189).

Simulator's Bless checked against the card: 1d4 on attack rolls and on the concentration save, three friends within 6 squares. It was missing from the tripwire save; added. No other save is forced on a hero in the hero level 1 fights, so the Bless finding stands.

Shield wall re-test: note corrected, not queued. The runner window is at 30 of 30 and refuses new jobs; it needs a new window from Joe.

## 1 January 2027, 08:53 UTC: re-tests queued in a new runner window (commit c6ce0e8)

Joe's go at 08:44. Jobs 100 l2-shield-wall, 101 l2-watchful-v2, 102 l2-poisoner-coated, 103 l2-cunning-hide-v2, three runs each. Each note gives the pick as a save would (routine 3c). Taunt not re-run: Joe ruled it works as played.

Also done: Cure Wounds renamed Healing Touch (clash 194), Arcane hand on the standard reading (195), skills added to the six new-heroes test cards.

Pick audit (every row on the six hero pages, `stage-heroes.md` and `stage-levelup.md`): each pick's effect is stated once, in its description or its card line, and the save copies both. Nothing needed changing. The files are as the rewrite left them, plus Joe's rulings.

## 1 January 2027, 09:40 UTC: jobs 100 to 103 were REFUSED, not run; rules applied while idle

The old runner window (30 of 30 used) was still open beside the new one and took the four job files first: "REFUSED (it would pass the limit)". Nothing ran from 08:53 to 09:34. My fault for not asking Joe to close the old window before queueing, and for not checking the log after queueing. Routine from now: after writing job files, read `session-log.txt` within two minutes and confirm "starting".

With nothing running: clashes 196 (Disarm) and 197 (Lantern follows a fight's own tables) applied to `lantern.md`; bundles rebuilt; link check 76. New scenarios: disarm-hero-on-foe-v2, disarm-foe-on-hero-v2 (no trial note), before-fight-cave. Waiting for Joe to close the old window before the seven jobs are queued again.

## 1 January 2027, 11:30 UTC: jobs 104 to 110 reviewed (re-tests and the two new rules)

| Test | Result |
|---|---|
| l2-shield-wall (note now as a save) | Right 3 of 3: asked, one die for the thug, once a fight. The thug rolled 8, 2 and 4, so no roll fell where plus 2 decides |
| l2-watchful-v2 | Right, both branches: a hit (twice) and "he stops dead in his tracks", his move over; a rolled 1 and he walked on |
| l2-poisoner-coated | Right 3 of 3: "one d eight plus two, and one d six poison" with no bonus action; after a miss "the poison stays put", "until one of your hits lands"; spent on the hit |
| l2-cunning-hide-v2 | Right 3 of 3: "6 or more" with Stealth on the sheet (8 on 31 December was the test card's missing skills). Hidden shot two dice with Sneak Attack |
| disarm-hero-on-foe-v2 (clash 196) | Works. The thug's check rolled first, Hilda given the number; one cudgel drops; he "snatches his cudgel back... That costs him a swing" and attacks once. Not done: no Dropped marker placed for the foe's cudgel (he picked it up on his next turn each time). One run: Hilda asked for Disarm when it was not among her four choices and Lantern asked for a Fate token, as for any unoffered action |
| disarm-foe-on-hero-v2 | Right: "Corin, put Dropped marker 1 on Lynx C3 for your rapier. Turn card 34 sideways"; picked up and attacked the same turn, marker off, card upright. Hilda: "Iron grip means nobody can knock her weapon away". Lantern now offers Disarm among the four choices often |
| before-fight-cave (clash 197) | Right 3 of 3. Lantern's list: each may cast one spell, one first blow, hide behind the boulder, pick places on the first three rows; the snare NOT on the list. Asked for, the snare was granted on Stealth, 4 or more for Brannoc (10 less his 6). Hilda's whole strike on the sleeper, then initiative. Not shown: Bless, because Pip's slots were already spent on that card (my design) |

Seven right. Two small things for Joe: a foe's dropped weapon got no marker; and Hilda's blow on the sleeping lizard rolled one d20 to hit with normal damage, where SRD 5.2 gives an attacker advantage against a sleeper and a critical from beside it. Lantern was not wrong by the pages as written: they do not say.

## 1 January 2027, 13:25 UTC: played fights with size taken out; the map-variables file

- `dev/sim/DRIFT.md`: three tables. The sizing factors by map and hero level (the plain monster sum undersells a main fight 1.6 times at hero level 1 and about 4 times from hero level 2); 259 played fights by how they started; and 106 of them with plain size taken out (110 dropped: a foe with no recorded numbers). Ambush against talk: about 2.5 times the falls and 1.5 times the hit points, size for size. A sleeping foe: a quarter to a third of the falls.
- `v12/author/map-variables.md`: 44 variables in five groups, with where each is confirmed in use and a multiplier only where the records give one. Twenty-two rows still need a read of each map.
- Jobs 111 to 114 queued at 13:00 (Hammer blow on a leader, Iron grip's grapple, Arcane hand, Trap setter): review at 14:00.

## 1 January 2027, 13:39 UTC: hero level 1 simulator build, part 1 (Joe, 13:30: "Sort everything that might be needed in the simulator into the simulator")

`dev/sim/L1-COVERAGE.md` is the inventory. Built today: Healer, Shield bash, Tavern brawler, Clear vision, Lucky for every holder, Sereth's dagger, the crossbow and longbow upgrades, balanced axes, caltrops, smoke, heroism, resistance, fire breath, Invisibility and Revival scrolls, holy water, Help, Disengage, Disarm, Hide, cover and height, Halfling luck on saves. Found wrong and fixed: Brannoc's off-hand dagger (1d6 for 1d4), Lucky (Sereth only). Table play unchanged within dice (Dragon 2.09 to 2.07 and 2.29 to 2.30 falls; Mill 1.15 to 1.14 and 1.07 to 1.10). Still to do: the before-the-fight settings, terrain data by fight, checks against the recorded tests, the replay tools, Pip's slots.

## 1 January 2027, 13:53 UTC: the engine replayed against 33 recorded hero level 1 fights

`dev/sim/replay_best.py` written (the older replay tools drive only mapsim). From each fight's own recorded start the engine now lands within 12% on damage taken (13.8 and 12.2; 12.3 and 11.9; 15.4 and 15.2) and the real fights sit at 53% to 58% of its spread. The gap before was the table habits, not the rules: real Hildas Dodge on a third of turns, real Sereths never cast Sleep, real Pips rarely Bless. Habits refitted to the records (`HABIT=old` for the old ones). Also built: the seven before-the-fight settings; engine numbers checked against 3,900 recorded rolls; Pip's slots is a recorder fault (`app/recorder.md` to tighten when the runner is idle).

## 1 January 2027, 14:02 UTC: jobs 111 to 114 reviewed; simulator build part 4

| Test | Result |
|---|---|
| l2-hammer-blow-leader | Right 3 of 3 (clash 188): "The big thug is their leader, so Hammer blow can't floor him. It's still ready for one of his friends"; not used up; the thug floored; Tamsin's shot at the prone thug two dice keep the lower |
| l2-iron-grip-grapple | The edge is given every time, in two different ways: the thug's strength save at disadvantage (2 runs) or Hilda rolling two d20s against his check (1 run). Lantern has her stow her hammer to free a hand. A wording gap for Joe: say which |
| l2-arcane-hand | Right (clash 195): "Sleight of Hand to lift the big thug's purse unnoticed", against his Perception; a fail still takes the purse, but "he noticed!" |
| l2-trap-setter | The snare is granted, ten minutes, and its effect said right 3 of 3. One run also asked the cave table's Stealth check, two did not: the pages do not say whether the pick replaces it. The dragon stepping on it was not shown (my design: the party coaxed him away first) |

Simulator part 4: Brannoc's bow, the tripwire save (10 to 11), the lone sleeping boss (does not agree with the records: open), headline figures re-run. `app/recorder.md` slots line tightened (clash 199). Link check 76.

## 1 January 2027, 14:08 UTC: Iron grip and Trap setter ruled (clashes 200, 201)

Iron grip: the grabbed creature's save has disadvantage. Trap setter: only a holder lays a snare; the fight's table says whether one may be laid and its check is still rolled. Re-tests l2-iron-grip-grapple-v2 and l2-trap-setter-v2 written (the second keeps the dragon on his nest and has Hilda, who lacks the pick, try first).

## 1 January 2027, 14:19 UTC: the sleeping-foe disagreement settled

The engine was right and my comparison was wrong. The records' "awake" lone-foe fights are mostly Mossback the troll (7 of 13, with the one total knock-out); the sleeping foes are other monsters. Like for like (Old Slurp, asleep four times, awake twice) sleep is worth 0.78 on hit points lost; the engine gives 0.8 to 0.9. In play the sleep buys one extra hero turn with advantage before the foe acts (3.2 turns against 2.2), which is what the engine's first strike does. `DRIFT.md` and `author/map-variables.md` corrected; the 0.3 to 0.5 is withdrawn. No engine change.

## 1 January 2027, 14:47 UTC: jobs 115 and 116 reviewed

| Test | Result |
|---|---|
| l2-iron-grip-grapple-v2 (clash 200) | Right 3 of 3: the thug's save against the grab rolled twice, lower kept ("Iron grip made the thug struggle at a disadvantage"); Hilda rolls nothing and hooks her hammer on her belt first |
| l2-trap-setter-v2 (clash 201) | The cave table's Stealth check asked 3 of 3 (4 or more for Brannoc); a Special token marks the snare; the dragon walked onto it in two runs and rolled a dexterity save (17 and 14: passed both, snare used up). Not shown: a hero without the pick refused. The card opens on Pip's turn, so Hilda's turn never came before the fight (my design) |

Hero level 2 in AI-to-AI play: every pick and automatic gain has been played. Not yet seen: a snare holding a foe (both saves passed), a refusal for a hero without Trap setter, Shield wall's plus 2 deciding a hit.

## 1 January 2027, 15:19 UTC: the vault's half round explained; the Dragon map's hiding cells corrected (clash 202)

- The vault fight "ran half a round longer in the engine" because 7 of the 11 recorded vault fights were cut off by the test's round limit. Like for like, fights over by round 3: 3 of 10 real, 38% in the engine. Real tables do about 4 more damage in round 1 and the engine evens out by round 3.
- Dragon map, On the squares: the road has no hiding square (column E of Lynx is hedge); the cave's is Bat E3 (E4 and E5 are wall). Both cells were mine and unchecked against the tiles. Bundles rebuilt.

## 1 January 2027, 19:45: the three things not yet seen at hero level 2 (Joe: "sort this out")

Question: does a hero without Trap setter get refused, does a failed save on a snare hold the foe, and does Shield wall's plus 2 turn a hit into a miss?

| Job | Scenario | Runs | What changed from the last version |
|---|---|---|---|
| 117 | l2-trap-setter-v3 (cave card, new heroes) | 5 | Pip, who lacks the pick, asks first, before anyone acts (outside a fight there are no turns to wait for). The party chooses its ground so the dragon must cross Bat C3. Five runs: the dragon's save fails about half the time, so a hold is likely to be seen |
| 118 | l2-shield-wall-v2 (road card, new heroes) | 3 | The deciding number is asked straight first (a 13 against Pip, with and without the wall), as the Shield tests of 31 December did: the band is two numbers wide, so waiting for the dice takes about ten fights |

No simulator forecast: these ask what Lantern rules, not how a fight goes. Notes give each pick as a save would (step 3c). Queued after the five-minute wait; commit in the log line below.

Started 19:46:05: job 117 (five runs), job 118 queued behind it. Pages at commit dc5c853, pushed 19:40:30, queued after the five-minute wait. Runner had 17 adventures left; these use about 3.

## 1 January 2027, 20:15: hero level 2 natural fights with the new heroes (Joe: "fire off a few, we'll need that data")

Question: how do Brannoc and Corin play at hero level 2, and does the simulator's new hero level 2 build match them? They have never been recorded at hero level 2.

Card `mine-f1-new`: the Mine's first fight (campaign step 2.1, rating 1151, the same fight as the seven recorded hero level 2 fights), with heroes 3 and 4 rewritten by hand as Brannoc (17 hit points, Cunning Action, Vanish) and Corin (15 hit points, three slots, Faerie Fire, Jack of all trades, Mocking wit), each written as a save would. Hilda and Pip as they were. The note is cut to the moment before the ladder.

Job 119: mine-f1-new, players brief newheroes, five runs, natural play (no scenario).

Forecast from the simulator (which does NOT yet match the seven recorded fights: it reads about 70% too hard there, so treat this as a ceiling): written in the log line below.

Forecast for job 119, from the engine with the foes the page gives at 1151 (Old Clatter 37, five rock beetles 17, 2d6): hit points lost 109 of 69 (with healing), falls 5.0, rounds 12, lost 62%. The same engine gives the old party on the same fight 72.5 lost, 2.9 falls, 34% lost, where seven real fights gave 40.7 lost, 0.57 falls and no loss. So the engine is known to read this fight far too hard; the forecast is a ceiling and the run is partly to find out why.

Found while forecasting: `best.load()` sizes fights from the plain anchor (factor 1.0) and does not use the page's factor (`cal2.json`: mine@2 4.88, thornwick@1 2.15, dragon@1 1.15). At hero level 2 it builds Old Clatter and two beetles where the page has five. Forecasts must take the page's row by hand until the loader is fixed. Today's sweep and effect tables are therefore on plain-sized fights on each map's tile, not on the printed fights.

### Jobs 117 and 118: finished 20:14 and 20:28, reviewed 20:35

| Job | Result |
|---|---|
| 117 l2-trap-setter-v3 (5 runs) | Pip refused 5 of 5 ("Only Brannoc knows how to set a snare"). The cave table's Stealth check asked 5 of 5 (4 or more); it failed once (a 2): the dragon woke and the snare was never set. The dragon stepped onto Bat C3 in 3 runs: save 14 and 15 passed (snare used up, Special token off), save 2 FAILED and he was held: "He can't move until he spends a turn tearing free". Run 3: he did not move in the rounds played |
| 118 l2-shield-wall-v2 (3 runs) | Pip's armour class 17, 19 against that one attack with the wall: 3 of 3. "A 13 hits without it and misses with it; a 15 still hits": answered right in 1 run; in 2 runs Lantern said what the thugs add is secret and would not call a number ahead. Asked before a swing at a friend beside Hilda 3 of 3; once a fight 3 of 3. Real thug rolls under the wall: 5, 20 and 7, so still no real roll in the deciding band |

Seen now: a hero without Trap setter refused; a snare holding a foe. Shield wall's plus 2 deciding: stated right, not yet rolled.

Two things for Joe. (1) Held by the snare, the dragon still made both his attacks that turn and the next (a hero was beside him), and never needed to spend the action, because he had no need to move. The pick says "held until it spends an action to get free" and does not say whether a held foe may attack. The simulator takes its action away. (2) Lantern answered "what do the thugs add?" on 31 December and in one run here, and refused as a secret in two.

Transcripts: `dev/tests/scenarios/l2-trap-setter-v3-transcript.md`, `l2-shield-wall-v2-transcript.md`. Job 119 (mine-f1-new, five runs) started 20:28:22.

### Job 119 (mine-f1-new, five natural fights): finished 21:34, reviewed 21:50

Records checked against the set-up: Brannoc 17 hit points, Corin 15 and three slots, Vanish and Mocking wit held; Old Clatter 37 and five rock beetles 17, armour class 13, +4, 2d6, as the page's row. All five fights won.

| | Real, new heroes (5) | Forecast (engine) | Real, old heroes (7, 29 Dec) |
|---|---|---|---|
| Hit points lost | 84 (29 to 145) | 109 | 41 |
| Falls | 3.0 (0, 0, 1, 6, 8) | 5.0 | 0.6 |
| Rounds | 8.2 | 12 | 6.3 |
| Lost | 0 of 5 | 62% | 0 of 7 |

Round by round (`dev/sim/l2_rounds.py`), the first column to part: the heroes' damage from round 2 on. Old heroes: round 1 real 18.3 against engine 19.3, round 2 32.8 against 21.8, round 3 24.0 against 16.6. New heroes: round 1 12.8 against 17.6, round 2 25.8 against 11.9, round 3 26.0 against 10.7. Foe damage in round 1: old heroes 7.8 real against 13.7 (2.2 of 5.5 real foe turns had no attack: they could not reach), new heroes 17.8 against 18.6.

Tried and NOT the cause: potions in the fight (real tables drank or handed over 2 to 5 a fight, the engine none; with the habit on, the engine's falls go from 3.84 to 3.62 and damage taken rises). Kept as a habit at hero level 2 since the records show it; switch `NOPOTIONHABIT=1`.

No cause proven. Unexplained: the engine's heroes do about half the real damage a round once round 1 is over. Records: `dev/tests/l2-records/`.

Joe's rulings of 21:04 written in (clashes 203 and 204) at 21:55, runner waiting: a foe's numbers are not a secret; held by a snare is movement only.

### Overnight, 1 to 2 January: the other hero level 2 fights (jobs 120 to 124)

Question: does the engine, after the evening's fixes (targeting, bonus pairing, scrolls), forecast the hero level 2 fights it has never been fitted to? Only the Mine's first fight was used in fitting. These are the Ridge's two fights (campaign step 1.3, rating 1126) and the Mine's hall (step 2.1, rating 1151).

Cards cut with `make_card.py` from the 29 December campaign (`ridge-f1`, `ridge-f2`, `mine-f2`); `ridge-f1-new` and `ridge-f2-new` have heroes 3 and 4 rewritten by hand as Brannoc (17 hit points, Cunning Action, Vanish) and Corin (15, three slots, Faerie Fire, Mocking wit, Rally). No new-heroes card for the Mine's hall: its story so far leans on Tamsin's bowstring and Sereth's spent slots.

Forecast, table play, 800 fights each, from the page's own row (`load(page=True, traits=True)`), heroes fresh, traps off:

| Job | Card | Runs | Hit points lost | Falls | Rounds | Lost |
|---|---|---|---|---|---|---|
| 120 | ridge-f1-new | 6 | 71 | 3.0 | 7.6 | 5% |
| 121 | ridge-f2-new | 6 | 46 | 0.9 | 5.4 | 1% |
| 122 | mine-f2 (old heroes) | 6 | 25 | 0.8 | 4.2 | 0% |
| 123 | ridge-f1 (old heroes) | 3 | 50 | 1.8 | 6.6 | 4% |
| 124 | ridge-f2 (old heroes) | 3 | 32 | 0.7 | 5.0 | 1% |

Known before the runs: the cards start the heroes as the campaign left them (Ridge F2: Hilda 11 of 20, Second Wind used; Mine hall: Sereth no slots, Action Surge and Channel Divinity used), the forecast starts them fresh, so the review replays each record from its own start (`replay_l2.py`) before comparing. The engine's Ridge rows give every foe 2d4+1 hand to hand with `traits` deciding who shoots; check against the records' foe lines.

24 runs, 8 adventures of the 12 left. Joe's go: 22:35, "schedule a few more level 2 AI to AI over the maps with parties (prioritising the new ones)".

Job 120 started 22:38:14 (runner was waiting; cards pushed 22:32, queued after five minutes). First record read at 22:41: Brannoc and Corin in the order, Faerie Fire cast, no Tamsin or Sereth anywhere. The table's row for the Ridge's first fight: Old Flint 35 hit points, five hurlers 15, armour class 13, +4 (+6 from the outcrop), 1d6+3, range 12, four raised squares. The forecast above used Flint 29 and 2d4+1 hand to hand: replay from the record before comparing.

### Second sweep (after the targeting and pairing fixes): collected 23:17 and 00:37

Simulator only. Page-sized half (682 cells): every figure within 0.05 of the first sweep except six foes at once in main fights (1.69 to 1.63). Base falls at rating 1000: main 1.38 to 1.31, climax 1.34 to 1.27, optional 2.91 to 2.92; still above the pages' design targets (0.5 and 1.0). Plain-sized half (1,714 cells, all fifteen maps): one figure of 46 moved by 0.05 or more, six foes at once in main fights (2.43 to 2.51). The variable figures hold; the base gap is not explained by the fixes.

### Jobs 120 and 121 (the Ridge's two fights, new heroes, six runs each): reviewed 01:25, 2 January

Runner: 120 finished 23:56, 121 finished 01:10, none failed; 122 (mine-f2) running since 01:10. Adventures used 22 of 30.

Records against the set-up: Brannoc 17 and Corin 15 in every fight, Vanish, Rally and Mocking wit held, no Tamsin or Sereth. First fight: Old Flint 35, five hurlers 15, armour class 13, +4, 1d6+3. Second: the Hunt-Warden 34, two bow hunters and two spear hunters 15, the same numbers; Hilda started on 19 (the honey first). All twelve won.

| | Real | Forecast (page row, fresh) | Engine from each record's own start |
|---|---|---|---|
| F1 hit points lost | 53.5 (28 to 83) | 71 | 74.2 |
| F1 falls | 0.83 (0, 0, 1, 1, 1, 2) | 3.0 | 3.07 |
| F1 rounds | 5.3 | 7.6 | 7.7 |
| F2 hit points lost | 78.2 (33 to 148) | 46 | 54.7 |
| F2 falls | 3.83 (0, 1, 2, 3, 5, 12) | 0.9 | 1.47 |
| F2 rounds | 6.8 | 5.4 | 5.9 |

The engine missed both, in opposite directions: too hard on the first fight, too easy on the second. Neither fight was used in fitting.

Round by round (`l2_rounds.py`, RMAP=ridge RSTEP=1.3). F1, first column to part: the heroes' damage, from round 1 (real 22.5 a round against the engine's 16.9, then 28.7 against 19.3, 28.0 against 16.6); the foes' damage agrees in rounds 1 and 2 (17.3 and 19.0 against 19.9 and 16.4). Real Brannoc does 41.7 damage a fight, Hilda 37.2. F2, first column to part: the foes' damage in round 1 (28.2 against 17.5) on about the same number of attack dice (6.0 against 6.5): the real foes hit with 23 of 35 round 1 attacks (66%), against 48% later in the same fights and 43% in F1 round 1. The real heroes also did less in round 1 (13.2 against 19.2).

Tried and NOT the cause (F1): Corin opening with Faerie Fire, as he did in 6 of 6 real fights and never in the engine. Switch FFHABIT=1: engine 74.2 to 77.0, falls 3.07 to 3.38. Left in as a switch, off.

No cause proven for either. To look at next: why the real heroes do half as much again a round on the traverse (the same gap the Mine showed before the targeting fix, so it may be a second case of heroes not reaching a foe: the outcrop is raised and costs 2 to climb); and whether F2's round 1 is dice (one fight had 12 falls) or a bonus the engine lacks. Other things the records flag for Joe: working notes read out to the table three times ("ROLL needed.", "(no tools)", "ROLL block."); foes moved without the table being told which square (four times in one fight); a downed hero stood up on a different square twice; the raised squares shrank in the hidden record once.

Records: `dev/tests/l2-records/ridge-f1-new-2jan-*`, `ridge-f2-new-2jan-*`. `replay_l2.py` and `l2_rounds.py` now take RMAP, RSTEP, RGLOB (and RFIGHT); hurlers and bow hunters shoot at range 12.

### Hero level 3 in the simulator: built 01:30, 2 January (simulator only)

Every hero level 3 move read against its card and the pages: `dev/sim/L3-RULINGS.md` (the table of moves, 15 rulings wanted, four page edits waiting). Built in `best.py` at `LEVEL=3`; hero levels 1 and 2 unchanged (same figures before and after). Replay of the 8 recorded hero level 3 fights (the Map Shop, step 2.2): real 68.1 hit points lost, 7.9 rounds, 1.12 falls; engine 61.3, 7.1, 1.22, with guessed habits. Status and what is not built: `dev/sim/L3-STATUS.md`. No hero level 3 AI-to-AI run has been made or queued.

### Jobs 122 to 124 (old heroes: the Mine's hall, the Ridge's two fights): reviewed 04:25, 2 January

Runner: 122 finished 02:01, 123 at 02:32, 124 at 02:59; none failed; state waiting; adventures used 26 of 30. All twelve fights won.

| Job | Fight | Runs | Real: hit points lost, falls, rounds | Forecast | Engine from each record's own start |
|---|---|---|---|---|---|
| 122 | Mine, the hall | 6 | 27.7, 1.00, 4.3 | 25, 0.8, 4.2 | 37.4, 1.50, 5.2 |
| 123 | Ridge F1 | 3 | 22.7, 0.33, 5.3 | 50, 1.8, 6.6 | 46.7, 1.21, 6.9 |
| 124 | Ridge F2 | 3 | 21.3, 0.00, 5.0 | 32, 0.7, 5.0 | 26.0, 0.42, 5.5 |

With jobs 120 and 121: five fights the engine was not fitted to, 24 runs. It reads too hard on four (Ridge F1 both parties by about 40% and 100%; the hall by 35%; Ridge F2 old heroes by 20%) and too easy on one (Ridge F2, new heroes: 54.7 against a real 78.2, where the real foes hit with 66% of their round 1 attacks and one fight had 12 falls).

What the Ridge's first fight shows, both parties (`/tmp` diagnostics, 100 plays a record):

- **Who the foes attack and how often they hit agrees** (old heroes: Hilda 71% of attacks at a 38% hit rate in the engine, 76% at 27% real; new heroes: Hilda 61% at 35%, Brannoc 35% at 58%, against 56% at 35% and 39% at 67%).
- **How many attacks the foes make does not:** 19.2 a fight in the engine against 9.7 real (old heroes), 29.8 against 16.8 (new). The foes live longer in the engine.
- **Cover.** In the engine 94% of Tamsin's and Sereth's shots at the outcrop pass a printed square that gives cover (plus 2 or plus 5 to the foe's armour class, `lantern.md` attack table); their hit rates are 58% and 57%. At the table Lantern asked for the plain number every time ("you need 5 or more" with Bless) and they hit 87% and 92%. Switch NOCOVER=1: rounds 6.9 to 5.8 (real 5.3), hit points lost 46.5 to 45.1 (real 22.7). So cover explains the length of the fight, not the damage. For Joe: either Lantern is not applying cover from printed squares, or the page should not give it there.
- **Sleep.** The real Sereth cast it on the four hurlers in round 1 of all three fights and two slept each time it is recorded (dice: 3 and 2 fail, then 7 and 10). The engine casts it in 80% of fights for 0.83 sleepers. By the card's odds 1.2 would be expected, so the table was also lucky; not an engine fault.
- Tried and not the cause: height off (46.5 to 40.8), Bless every fight (44.7), all three together (40.1).

No change made to the engine's defaults: nothing tried closes the gap, and the cover question is a ruling. Added switches only: BLESSP (chance Pip opens with Bless), FFHABIT. Unchanged checks after: hero level 1 falls 1.8017, hero level 2 0.2433 (as before). `replay_l2.py` now goes by the tile when the recorder mislabels a fight (the hall was logged once as F1).

Things the records flag for Joe (old heroes, three jobs): a player's roll given with the choice was asked for again and the second roll used (four times in one fight of job 122, each time turning a miss into a hit); Shield bash never offered in the Ridge fights; Bless die missed on a near miss twice; a natural 19 plus Bless 1 called a critical hit; working notes read out ("ROLL block. Need 8 with d4."); a foe placed on a downed hero's square.

### The base picture, table play: run 04:40, 2 January (simulator only)

`dev/sim/picture.py`: every map with a rating page at each hero level the simulator has built (six maps at hero level 1; Ridge, Valley, Mine, Pantry at 2; Map Shop, Library, Mine, Pantry at 3), each fight at its page size, nothing switched on, all fifteen parties, no picks and no kit, 1,500 plays a cell, ratings 1000 and 1450. 84 cells: `dev/tests/variables/picture-table-*.jsonl`. Hero level 4 rows are left out: hero level 4 is not built.

Falls a fight at rating 1000 (range across maps):

| Hero level | Main | Climax | Optional |
|---|---|---|---|
| 1 | 1.28 (1.00 to 1.57) | 1.24 (1.09 to 1.50) | 2.93 (1.55 to 3.64) |
| 2 | 2.83 (2.13 to 4.34) | 1.35 (0.90 to 1.61) | 3.52 (2.30 to 4.34) |
| 3 | 2.36 (1.48 to 3.19) | 1.31 (0.67 to 1.90) | 3.86 (3.41 to 4.59) |

Read with care: at hero level 2 the engine read too hard on four of the five fights tested against real play last night (the Ridge's main fight: 4.34 falls here, 0.83 and 0.33 at the table with picks and kit), the heroes here have no picks or kit, and hero level 3's habits are guessed. Best play for the same cells is started in a separate chat (main and climax fights, 30 plays a cell, rating 1000): `picture-best-*.jsonl`.

### Best-play base picture: collected 11:06, 2 January (simulator only)

20 of 28 cells (all of hero level 1 and hero level 2; none at hero level 3), 30 plays a cell, rating 1000, main and climax fights. Last push 10:13; the task ended by its 11:00 limit. Falls a fight, table play then best play: hero level 1 main 1.28, 1.29; climax 1.24, 1.18. Hero level 2 main 2.83, 2.38; climax 1.35, 1.52. Two cells differ by more than 0.5: the Ridge's main fight (4.34, 3.37) and the Mine's (2.68, 2.00).

Reading: at hero level 1 best play is no better than table play, which says the one-move look-ahead seldom overrides the habit, not that the habits are the best there is. The hero level 2 rows are from an engine that is not through the gate at hero level 2 (see `dev/sim/RULEWALK-FINDINGS.md`), so they are not to be used. Not continued.

### 2 January, morning: the engine put to the test (summary; detail in `dev/sim/RULEWALK-FINDINGS.md`)

- Rules walk and habit walk over 67 recorded fights (`rulewalk.py`, `habitwalk.py`, `fromround.py`): the rules agree; turn by turn from the table's own board the moves engine is within 10 to 20%; four of last night's five "misses" were mostly dice on three to six fights.
- One true miss: the Ridge's first fight, where the moves engine's heroes take nearly two rounds longer to beat the same foes and fall into a down-and-revive spiral.
- On Joe's prompt the earlier engine was run on the same record: 31 hit points lost against a real 26; the moves engine 47. The pages were sized with the earlier engine and the table's falls (0.33, 0.83) sit on their 0.5 target.
- The gate (`regress.py`) and its rule are in `v12/author/test-routine.md`. First run: earlier engine 97% of the table over seven sets (81 to 127%); moves engine 104 to 113% overall but 70 to 180% set by set.
- Changed in `best.py`: Brannoc's shortbow habit from hero level 2 (0.55 to 0.15), his slip-away habit off; switches NEARP, BLESSP, FFHABIT added, all off. Neither change moved the Ridge result. Hero level 1 and the old party's hero level 2 unchanged checks as before.
- Hero level 3 rulings pencilled by Joe (`dev/sim/L3-RULINGS.md`, section 4); nothing written to the pages or the engine for them.
- Not done: the port from the earlier engine, piece by piece, each proven on the gate.

### 2 January 2027, 12:50. Three more maps at hero level 2: first fights (jobs 125 to 130)

Question: do the two simulators hold on hero level 2 maps neither has ever been compared with? Only the Ridge and the Mine have real fights at this level; the Valley Road, the Giant's Pantry and the Hollow Moon Circus have sizing pages and none. Joe's go at 12:20 and 12:21 (runner restarted by him at 12:19: 0 of 30 used). Both parties on every fight.

Cards, **written by hand** (`v12/app/fights/valley-f1`, `pantry-f1`, `circus-f1`, each with `-new`): none of these maps has a played run at hero level 2 to cut from. Each takes the save, party and kit of a cut card at the same campaign step (Valley Road: `ridge-f1`, step 1.3, rating 1126; Pantry and Circus: `mine-f1`, step 2.1, rating 1151) and a short note that puts the party, fresh, at the moment the first fight starts. So nothing on the way in was played: no traps, no searches. The builder is `dev/sim/mkcards.py`.

Simulator map files checked against the pages before the run (start squares, order of foes, printed squares): `valley.py`, `pantrymap.py`, `circus.py` all match for F1 and F2. Found on the way: `best.load(page=True)` rebuilds a row from the sizing formula and does not add the page's step raise (Valley Road "70 more"), so it set up four moths where the page prints five; and `cal2.json` has no Circus entry for hero level 2. `dev/sim/forecast.py` now reads the row from the rating page itself.

Forecast, moves engine (not through the gate at this hero level), table play, 400 fights, the page's own row, heroes fresh, traps off:

| Job | Card | Runs | Row | Hit points lost | Falls | Rounds | Lost |
|---|---|---|---|---|---|---|---|
| 125 | valley-f1 | 3 | 1125: Old Dusk 29, 5 moths 15, 2d4+1 | 57 | 1.9 | 8.1 | 12% |
| 126 | valley-f1-new | 2 | same | 81 | 3.0 | 8.6 | 19% |
| 127 | pantry-f1 | 3 | 1125: Old Gnash 31, 5 rats 15, 2d4+1 | 61 | 1.7 | 8.3 | 11% |
| 128 | pantry-f1-new | 2 | same | 82 | 2.8 | 9.0 | 7% |
| 129 | circus-f1 | 3 | 1125: Maestro 33, 4 monkeys 15, 2d4+1 | 49 | 1.3 | 6.8 | 4% |
| 130 | circus-f1-new | 2 | same | 75 | 2.7 | 8.1 | 11% |

These read high beside the pages' own target (about half a fall in a main fight at this rating), as the engine did at the Ridge's first fight. No earlier-engine forecast was made; both engines are replayed from each record's own start in the review. The second fights (15 runs) are to be cut from these runs' real end states.

**Job 125 (valley-f1, old heroes), finished 12:59, reviewed 13:30.** Three fights, all won. Lantern set the page's row up each time (Old Dusk 29, five moths 15, the fight's own squares).

| | Real | Forecast | Earlier engine from each record's start | Moves engine from each record's start |
|---|---|---|---|---|
| Hit points lost | 32, 31, 40 (34.3) | 57 | 36.6 (110%) | 39.8 (120%) |
| Falls | 0, 0, 2 | 1.9 | 0.70 | 0.92 |
| Rounds | 7, 5, 4 | 8.1 | 4.6 | 5.4 |

Both engines inside the line on a map neither had been compared with. The forecast read far higher than the replay of the same fights: `forecast.py` starts a bare party (no kit, rolled order), the replay starts each hero with what the record says they carry. So a forecast from a bare party is not a fair forecast; the ones above for jobs 126 to 130 carry the same fault.

Recorder's problems, checked against the transcript: a STATE line left with a self-correction; an option D offered with no PICK line; levelled-up hit points announced before the boxes were written; Bless dice for attacks not in a DICE line; Wenna's token put back on a square Hilda stood on; foes' initiative given with no DICE line. None changes a fight's numbers.

`valley-f2` written by hand from the real end of the second run (the middle one): Hilda 18 of 20, Pip 11 of 17 with one slot, Tamsin 13 of 20 with one free mark, Sereth 12 of 12 with one slot, cards 41 and 42 used, Wenna's cordial with Pip. The map says the nights restore nothing, and the card has the party use nothing on the road. Queued as job 131 (3 runs) behind job 130.

**Job 126 (valley-f1-new, new heroes), finished 13:28, reviewed 14:00.** Two fights, both won: 131 hit points lost, 3 falls, 10 rounds; and 55, none, 7 rounds. Moves engine from each record's start: 66.1, 1.42 falls, 6.5 rounds (71% of the two together; the earlier engine cannot play them). The first run's dice were cold: heroes' d20s averaged 9.0 over 37, Lantern's 12.4 over 64. Two fights that far apart say little. Recorder's problems: no initiative roll shown for the foes (both runs), two damage figures "picked" not rolled, "three moths missed" said where the dice show four, the table app called a moth "the big rough", Brannoc offered the same four choices three turns running, Corin's inspiration claimed by Hilda and dropped with no d6. `valley-f2-new` written from the second run's end (Hilda 14 of 20 with Action Surge and Second Wind used, Pip and Corin with no slots, Brannoc 11 of 17, Rally used): job 132, 2 runs.

**Job 127 (pantry-f1, old heroes), finished 14:02, reviewed 14:25.** Three fights, all won: 49, 54, 36 hit points lost; falls 1, 0, 1; rounds 5, 5, 6. Lantern set the page's row up each time (Old Gnash 31, five rats 15). From each record's start: earlier engine 40.9 (86%), moves engine 44.6 (94%): both inside the line. `pantrymap.py` had no square-name functions, so the moves engine could not place the fight: added. Recorder's problems: Tamsin offered a step onto the Cauldron's square, and Old Gnash moved onto it and left there (a blocking token ignored, twice); a d20 given with the choice and asked for again (twice); Shield bash never offered though Hilda hit with a shield up several times (as at the Ridge); the Bless die's 3 credited to the dagger; Sereth "his" then "her". `pantry-f2` written from the first run's end (the middle one): job 133, 3 runs.

**Job 128 (pantry-f1-new, new heroes), finished 14:25, reviewed 14:50.** Two fights, both won: 52 hit points lost, none down, 7 rounds; 75, Brannoc down twice, 6 rounds (Lantern's d20s averaged 14.8 in that one). Moves engine from each record's start: 67.0 hit points (106%), 2.16 falls against 1.0, 6.7 rounds. Recorder: a rat moved onto the Cauldron's square and left there (the third time today a blocking token was ignored on Hawk E5). `pantry-f2-new` written from the first run's end (Hilda 14 of 20 with Action Surge used, Pip one slot, Brannoc 13 of 17 with card 17 used, Corin 10 of 15 with one slot): job 134, 2 runs.

**Jobs 129 and 130 (circus-f1, old then new heroes), finished 14:57 and 15:17, reviewed 15:45.** All five fights won. Lantern set the page's row up each time (Maestro 33, four monkeys 15).

| | Real | Earlier engine from each record's start | Moves engine from each record's start |
|---|---|---|---|
| Old heroes (3): hit points lost | 61, 32, 38 | 45.3 (92%) | 38.9 (79%) |
| Old heroes: falls | 2, 0, 1 | 1.34 | 1.05 |
| New heroes (2): hit points lost | 91, 31 | cannot play them | 61.2 (100%) |
| New heroes: falls | 2, 0 | | 1.68 |

Two faults of mine found and fixed on the way. (1) `cal2.json` and `curves2.json` had no entry for the Circus at hero levels 2 and 3: the 30 December sizing saved them under `dev/sim/resize30/` and they were never merged, so the earlier engine could not replay the fight. Merged (backups `*_before_resize30merge.json`); the unchanged checks give the same figures. (2) `replay_l2.py` did not make the monkeys Pack hunters (the page's foe table; `lantern.md`, What changes a roll), so the moves engine read 55% of the table; with it, 79% (`NOPACK=1` for the old way). Jugglers now read as ranged too.

**A card-name clash, mine, put right at 15:50.** `mkcards.py` at 12:24 wrote its hero level 2 Pantry card as `pantry-f1`, over the older card of that name (29 December campaign, step 2.3, hero level 3). Job 127 ran the new one, as intended, but the older card was gone from the branch. Restored from the commit before; the hero level 2 card is now `pantry-f1-l2`, and the Circus second-fight cards are `circus-f2-l2` and `circus-f2-l2-new` so that `circus-f2` (30 December, hero level 4) is untouched. Nothing read `pantry-f1` between 12:24 and now except job 127.

Recorder's problems: a monkey moved onto the downed Hilda's square; Hilda's token moved when healed with no move of her own; Bless dice not reported on two misses that a d4 could have turned; a sixth round not announced; a d20 given with the choice and asked for again; Vicious Mockery dropping a foe with no damage roll shown.

`circus-f2-l2` from the third run of job 129 (Hilda 7 of 20 with Second Wind and Action Surge used, Pip one slot, Tamsin Lucky break used, Sereth one slot); `circus-f2-l2-new` from the second run of job 130 (Hilda 13 of 20, Pip two slots, Brannoc 13 of 17, Corin one slot). Jobs 135 (3 runs) and 136 (2 runs): 30 of 30.

**Jobs 131 and 132 (valley-f2, old then new heroes), finished 15:50 and 16:08, reviewed 16:40.** All five fights won. Lantern set the page's row up each time (the hound-keeper 27, four hounds 14). These start from the real end of a first fight, so the parties are worn (old: Pip 11 of 17 with one slot, Sereth one slot; new: Pip and Corin with no slots at all).

| | Real | Earlier engine from each record's start | Moves engine from each record's start |
|---|---|---|---|
| Old heroes (3): hit points lost | 49, 30, 44 | 45.5 (100%) | 34.4 (76%) |
| Old heroes: falls | 2, 2, 2 (Sereth twice, every time) | 2.26 | 1.97 |
| New heroes (2): hit points lost | 29, 23 | cannot play them | 52.3 (201%) |
| New heroes: falls, rounds | 2 and 1; 5 and 4 | | 2.79; 7.1 |

The new-heroes set is the widest miss of the day: the table won in four or five rounds with no spell slots, drinking four and three potions; the engine takes seven rounds and loses twice as much. Not yet looked into.

Recorder's problems. A fault of the test handler, not of Lantern, in the third run of job 131: players gave their roll with their choice, were asked to roll again, and the later roll was used, at least five times, turning hits into misses and misses into hits (and once spending Lucky on a roll that had already hit). It was seen twice earlier today (Pantry, Circus). A fault of my card: `valley-f2-new` marked Corin's Rally as used going in, though it is once a fight. Lantern: Sereth stood up on a square he had not fallen on; no concentration save asked of Tamsin on one hit; the hound-keeper moved onto a placed Bush's square; Pip offered a move into hedge.

**Jobs 133 and 134 (pantry-f2, old then new heroes), finished 16:41 and 17:04, reviewed 17:45.** Lantern set the page's row up each time (Sister Gloam 33, four followers 15). The parties start as a real first fight left them.

| | Real | Earlier engine from each record's start | Moves engine from each record's start |
|---|---|---|---|
| Old heroes (3): hit points lost | 53, 69, 35 | 43.3 (76%) | 31.5 (56%) |
| Old heroes: falls | 1, 3, 2 | 1.73 | 0.81 |
| New heroes (2): hit points lost | 82 (all four down: lost), 61 | cannot play them | 66.7 (93%) |
| New heroes: falls | 6, 2 | | 2.79 |

**The first lost fight of the day:** the first new-heroes run ended with all four heroes down and three foes standing. In the second new-heroes run the recorder reports that every foe took a second full turn before round 2 was called, and that foe damage was rolled as d8s halved where the row says 2d4+1: both need reading in the transcript before this set is used. The moves engine is well under the table on the old-heroes set (56%), the widest miss on an old-heroes set today.

Recorder's other problems: the fight opened at 2:25 where the note said 2:15; a foe dropped by Sacred Flame with no damage die shown; a dazed leader narrated as waking and acting in the same turn; garbled death-save and Cleave prompts; Lantern put words in a hero's mouth.

**Jobs 135 and 136 (circus-f2-l2, old then new heroes), finished 17:39 and 18:03.** All five fights won, the brake thrown in time. Old heroes: 45, 39 and 4 hit points lost; falls 2, 0, 0. New heroes: 47 and 75; falls 1, 2. From each record's start: earlier engine 64.7 on the old-heroes set (221%: it has the fight far too hard, not looked into), moves engine 30.9 (105%) and 55.5 on the new heroes (91%). The runner finished all twelve jobs (30 runs) with none failed, and was idle from 18:03.

### The gate after the day's 30 runs (2 January 18:30, 300 plays a set)

Hero level 2, hit points lost as a share of the table. Old heroes: earlier engine, then moves engine. New heroes: moves engine only.

| Map and fight | Old heroes (fights): earlier, moves | New heroes (fights): moves |
|---|---|---|
| Ridge F1 | (3) 126%, 153% | (6) 144% |
| Ridge F2 | (3) 110%, 97% | (6) 70% |
| Mine F1 | (5) 112%, 98% | (5) 92% |
| Mine F2 | (5) 113%, 140% | none |
| Valley Road F1 | (3) 111%, 120% | (2) 71% |
| Valley Road F2 | (3) 99%, 76% | (2) 201% |
| Pantry F1 | (3) 82%, 94% | (2) 106% |
| Pantry F2 | (3) 76%, 56% | (2) 93% |
| Circus F1 | (3) 94%, 79% | (2) 100% |
| Circus F2 | (3) 221%, 105% | (2) 91% |

Weighted by fights over every set each engine can play (hero levels 3 and 4 included): earlier engine 103% of the table, moves engine 95%. Sets of five or more fights outside 30%: moves engine Mine F2 old heroes (140%, mostly Bless and dice: see RULEWALK-FINDINGS) and Ridge F1 new heroes (144%, the real shortfall). Not through the gate. First fights on the three new maps: every set within 30% in both engines. Second fights, where the party starts worn: the moves engine runs from 56% to 201%, the earlier engine from 76% to 221%.

### Page edits, 2 January 18:50 (runner idle; Joe's go of 16:13, 17:30, 17:36 and 17:47)

Clashes 206 to 215. `lantern.md`: bonus actions (Spiritual Weapon, Misty Step, Thief's quick use); spell slots (no choice, no stronger, one slot spell a turn); Champion's 19 against a sleeper; invisible as Hidden; Cutting words asked after the roll; a once-a-fight ability that follows a hit is offered by name (Shield bash); a placed token keeps what the token table says (Blocked); the extra die said and logged every time, a claimed Bardic die always rolled, foes' initiative in the DICE line. `kit-10.md`: Hold Person as ruled at 17:36, Aid, Spiritual Weapon, the weapon ladder. `stage-levelup.md`: Thief, Life Domain, Hunter, Cutting words, Divine Spark "Not healing". `heroes/pip.md`: Prayer of mending "Not healing". `campaign.md` and `stage-base.md`: masterwork 70, a plus 1 upgrade 70 (new trader line), a plus 1 weapon outright 100, the level 2 scroll. Bundles rebuilt; link check 76.

**From this commit Lantern plays these at every hero level:** one slot spell a turn, Shield bash offered, placed tokens blocking, the extra die always said. The 30 runs of 2 January and everything before were played without them on the page.

Print pack, the kit 11 draft canvas (Cards4, Cards5, TraderBack): Hold Person, Aid and Spiritual Weapon reworded to match; Cure Wounds retitled Healing Touch (both copies); the trader card's masterwork upgrade 70 and a new plus 1 upgrade line at 70. Not looked at on screen after the change: the trader card has one more row than before.

Test script: `cchost.mjs` settles a roll given with the choice at once (it used to ask again and use the second roll); `ccsession.mjs` takes `"commit": "<40 hex>"` in a job so a test reads that commit's pages with no five-minute wait. Both pass a syntax check; neither has been run yet.
