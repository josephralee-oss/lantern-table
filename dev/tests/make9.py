import re
base = open('/home/claude/lantern-table/tests/save-4p-new-1000-normal.txt').read().strip()
exec(open('brief.txt').read())          # BRIEF
BRIEF = BRIEF.replace('/home/claude/chainB*', '/home/claude/chainH*')

T = {'dragon': "The Dragon's Tax Bill", 'goblin': "Goblin Market", 'cake': "The Runaway Wedding Cake", 'pirates': "Pirates of the Duck Pond",
     'crowfoot': "The Wake at Crowfoot Inn", 'thornwick': "Ashes at Thornwick Mill", 'valley': 'The Valley Road', 'mine': "The Mole King's Mine",
     'library': 'The Library of Lost Things', 'mapshop': 'The Talking Map Shop', 'pantry': "The Giant's Pantry", 'ridge': 'The Ridge'}
# chain number, 1.1, 1.2, 2.2 (locate), group
VM=[('1.3','valley',2),('2.1','mine',2)]
chains = [(1,'V1',VM,'adults','fight'),(2,'V4',VM,'young','avoid'),(3,'A5',[('2.2','mapshop',3),('2.3','mine',3)],'adults','fight'),
          (4,'A1',[('2.2','library',3),('2.3','pantry',3)],'young','avoid'),(5,'V2',[('1.3','ridge',2)],'adults','avoid')]

def save_for(src, first, n):
    t = open(f'/home/claude/work/esaves/{src}.txt').read().strip()
    t = re.sub(r'Next adventures: ([^\n]*)', lambda m: 'Next adventures: ' + first + ('; ' + m.group(1) if first not in m.group(1) else ''), t, count=1)
    t = re.sub(r'Game: Chain test C\d', f'Game: Chain test D{n}', t)
    return t

def clean(t): return t.replace("'", '')

for n, src, M, group, style in chains:
    K = len(M); KW = {1:'one',2:'two',3:'three'}[K]; rating = re.search(r'Party rating: (\d+)', open(f'/home/claude/work/esaves/{src}.txt').read()).group(1)
    plan = '\n'.join(f'   {k}. Step {st}: {T[m]}, at level {lv}.' for k, (st, m, lv) in enumerate(M, 1))
    title = f"Check test H{n} - rating 1000 - {'fights' if style == 'fight' else 'avoids'} optional beasts - " + ' then '.join(clean(T[m]) for _, m, _ in M)
    stylehead = ('This table FIGHTS the optional beasts: it seeks out every optional fight its route allows and fights it.' if style == 'fight' else
                 'This table AVOIDS the optional beasts: it never starts an optional fight on purpose, and gets past or around each beast the way a sensible table that does not want an extra fight would.')
    optline = ('''- Optional fights: go to the optional beast's area before the mission's goal is met, if the route allows, and fight it (do not feed, lure, sneak past or calm it). A sleeping beast: Tamsin opens with an arrow before initiative, if Lantern allows it. If its area is off your route, leave it.''' if style == 'fight' else
               '''- Optional fights: never start one on purpose. If a beast is in your way, or guards something you want, use the peaceful ways Lantern offers (feed it, lure it, sneak past, bargain, answer its riddle, or simply leave it alone), choosing as a sensible table would: the safest way that still gets what you came for. If no peaceful way works, leave it. If a fight starts anyway (a failed sneak, or the beast attacks), fight it to the end. Note every choice and why.''')
    groupnote = ' The group is Groups including younger children: if Lantern does not offer a mission below, ask for it by name.' if group == 'young' else ' The group is Adults and older children: the Act 2 maps are Young family missions, so Lantern may not offer them; ask for each one by name.'
    txt = f"""LANTERN TABLE: CHECK TEST H{n}. {KW.capitalize()} missions in a row, carrying on the campaign from chain test {src}'s last save, as a real campaign plays them:
{plan}
4 heroes (Hilda, Pip, Tamsin, Sereth), Normal (Challenge mode), party rating 1000 for every mission.{groupnote} {stylehead} One complete AI-to-AI run. Run this in a new chat on its own.

You are running a measurement through {KW} real missions. You play the two human players yourself. For each mission you start a fresh agent who plays Lantern, the AI host, from the game's real DM file. Each Lantern knows nothing of the one before: it gets only the save. Keep token use as low as you can and keep the game moving without pauses. Nobody will answer questions while this runs: decide everything yourself from this message.

ROOM TO FINISH
This is long. Keep almost nothing in your own head: the transcript, log and ledger live on disk, and you read back only what you need. If at any point you think you may not have room to finish the next mission, do not start it: go straight to AT THE END with the missions you have, and say in the report which mission you stopped before and why.

WHAT IS BEING MEASURED
1. Whether the save carries the campaign properly through these missions and the level-ups along the way (to level 2 at the start of 1.3, to level 3 at the start of 2.2).
2. Whether the maps run properly from start to finish: traps found only by checking, the optional fights, fights with a challenge in them, the arrival at the Lantern Tavern at the end of 1.3, the start from the Tavern in Act 2, the shard going home at the end of 2.1, the level-ups.
3. How hard the fights are: hit points the party loses in each fight, as a share of its total, and heroes down.
4. How every fight starts: which way in, where each hero stood, and the party's full state, so that any fight can be replayed exactly in the fight simulator.
5. The route through each map: areas in order, ways in and out, searches, time spent, and areas never entered.
6. Loot and shopping: every find, every coin, what each trader offered and what was bought, so the party's kit at each step can be checked against what the simulator assumes.
7. The optional beasts: how each was met, what the table chose, and whether its loot was won.
8. The clock, trap checks, foe behaviour, the party rating, injuries and death saves, the cost of the run, and Lantern's mistakes.

THIS TEST READS A SIDE COPY, NOT THE LIVE GAME
Everything is on public GitHub, on the branch level1. Read with the shell (curl -sL), never with a web fetch tool.
- Players' printed kit: https://raw.githubusercontent.com/josephralee-oss/lantern-table/level1/kit.md
- The DM file is for the Lantern agents only: never read it yourself.
- The side-copy rule: wherever an address contains /lantern-table/main/, use /lantern-table/level1/ instead. Never read anything from /main/.

RECORDS
Keep everything in /home/claude/chainH{n}/. Append every Lantern reply and every players' reply to transcript.md, word for word, as each one arrives, with a heading for each mission. Never write the transcript afterwards. Keep log.md beside it, one short line at these moments only: when each fight starts (every hero's square, hit points, slots and potions, and every foe token's square, as Lantern laid them), at the end of every round (every hero's hit points, foes left, drops so far, Lantern replies so far), when each fight ends (rounds, hit points the party lost in it, drops, potions, slots), when a trap check is made or a trap is met (who, the roll, what happened, the damage), and at the end of every scene outside a fight. Keep a ledger of every hero (hit points, gold, cards and where they sit, slots, Fate tokens, abilities used) and update it after every reply.
- DATA FILE. Also keep data.jsonl beside them: one JSON object per line, appended at the moment each thing happens, never written afterwards. Every object has "chain": "H{n}", "step" (like "1.2") and "type". The types and their fields (use null for anything not known, never guess; mark worked-out foe numbers with "inferred": true):
  - "mission" (at each mission's end): map, rating_in, rating_out, result, lantern_replies, clock_allowed, clock_used, ended_partial_for_time (true or false), tokens (if you can see them, else null).
  - "area" (each time the party enters an area): area (like "A2"), name, entered_by (the way in, as Lantern described it), clock_in, then on leaving: clock_out, searches (a list of what was searched and what each found, or "nothing"), trap_checks (how many), left_by.
  - "area_skipped" (at the mission's end, one per area known about and never entered): area, name, reason.
  - "fight": fight (like "F1"), name, role (main or optional), rating, how_started (the way in it started from, "talk", "mid-search", "party chose its ground", or "ambush"), first_strike (who, or null), heroes (for each: name, square, hp, max, ac, slots by level, potions, usable cards, gear that changes a roll, effects running, once-a-mission abilities still unused), foes (for each: token, name, square, hp, ac, to_hit, damage, attacks, inferred), board (tiles and blocking tokens), initiative (every roll, and the order used), turns (one object per turn: round, who, from, to, action, target, d20 (a list), dice (a list), total, result; foe turns and free swings included), end (rounds, hp of each hero, drops, potions used, slots used, foes standing, why it ended).
  - "find": area, what, card, gold, who, how (search, after a fight, a sneak, given), and missed true for anything Lantern described that the party did not take.
  - "shop": where, offered (every item with its price, bought or not), bought (item, price, who), gold of each hero before and after.
  - "trap": area, square, checked_by, roll, found, disarmed, went_off, damage, who_hit, clock_cost.
  - "optional": beast, met (sought out, stumbled on, failed sneak, never met), choice (fight, sneak, lure, feed, talk, leave), why, loot_won.
  - "foe_behaviour" (only when something is off): what the foe did, what its Nature line or the nearest-hero rule says it should have done.
  - "levelup": hero, hp_before, hp_after, gains, pick, numbers_right (true or false).
  - "injury" and "death_save": who, what, the roll, the result.
  - "error" (every Lantern mistake, also logged as a PROBLEM): category (rules, numbers, squares, saves, map text, other), reply number, quote.
- Never ask a Lantern agent anything outside the game, during or after a mission. Fight numbers come from the rating pages, the dice lines and the narration.
- If a reply rolls dice and has no DICE line, reply as a player: "Lantern, please show the DICE line with the command and its output", and log a PROBLEM.
- Check every hit against the right number when you can. Log a PROBLEM for any that is wrong.
- The players roll their own heroes' d20s, and only d20s, in the shell (python3 -c "import random; print(random.randint(1,20))", twice for advantage or disadvantage), and tell Lantern only the number on the die.
- Rules to check, logging every slip as a PROBLEM, quoted:
  - the DICE line shows bare dice only (no foe hit points, armour class, bonuses or "needs"); foe rolls are said as results, never "needs 14";
  - damage is rolled for every hit that lands, killing blows included;
  - upgrades written on cards are added every time (a +1 weapon, a blessed holy symbol, a fine lute);
  - a free first strike before initiative only on an unaware foe (asleep, or the party hidden); otherwise an opening attack waits for the hero's turn;
  - a trap is found only by "check for traps" (or a hint on Easy), never by walking past; a check takes 5 minutes and covers what the hero can see within 4 squares;
  - a hit on a sleeping foe is a critical hit only on a natural 20;
  - Lantern never ends a mission before a player picks "finish the adventure" (or three useless choices in a row);
  - an optional beast stays where its map puts it until the goal is met;
  - a hero can always say "Lantern, attack" without a Fate token; nearest hero means fewest squares;
  - every save has the same layout as the save Lantern was given, and matches what it told you to write; spell slots are named by level.
- If something else goes wrong (a rule broken, a number made up, a foe not attacking the nearest hero), log "PROBLEM:" at once, quoting it, then carry on.

SETUP AND THE SIX MISSIONS
1. Read the kit, once. Then read THE SAVE at the bottom of this message. That is everything the players have.
2. Mission 1. Start a Lantern agent (general-purpose, same model as you, in the foreground) with exactly the LANTERN BRIEF, choose "Existing game", and paste THE SAVE below, whole. Play the mission to the end. Save what Lantern gives as save1.txt.
3. Every later mission: compare the last save with your ledger and log every difference as a PROBLEM. In its "Next adventures:" line put the next mission's name first, and set its "Party rating:" line to 1000 (log both: this batch holds every mission at rating 1000). Then start a NEW Lantern agent with the same brief, choose "Existing game", paste the save whole, and play that mission to the end. Save each one as save2.txt, save3.txt and so on.
4. What should happen along the way (only the parts your missions reach): the level-up to 2 comes first at the start of 1.3; 1.3 ends at the Lantern Tavern; 2.1 starts at the Tavern with the arrival scene's second part, and the shard goes home at its close; the level-up to 3 comes first at the start of 2.2; every Act 2 mission starts and ends at the Tavern. At each level-up take the first option offered for each hero's growth and note it.

LANTERN BRIEF (give this to each Lantern agent, word for word)
{BRIEF}

YOU, THE PLAYERS
Two steady adults{' playing with a child' if group == 'young' else ''} who know the game well. Player 1 plays Hilda and Pip; Player 2 plays Tamsin and Sereth. They play Challenge mode on Normal, sensibly and to win, without tricks.
- Starting each mission: choose "Existing game" and paste the save, all of it. Keep everything as the save says. When Lantern offers adventures, choose the mission named above; if it is not offered, ask for it by name. When the setup sheet asks, say "Lantern Ready".
- Talking to Lantern: start every message with "Lantern" and say whose hero acts. Answer with a letter, or use an always-available action: "Lantern, Hilda attacks the rough", "Lantern, Pip, Sacred Flame at the captain", "Lantern, move to Wolf C3", "Lantern, Tamsin checks for traps". Spend a Fate token only for something that is neither an option nor an always-available action.
- The table: when Lantern tells you to lay a tile, place a token or write something, do it in your head, update your ledger, and say "Lantern, continue".
- Traps: Tamsin (or the nearest hero if she is busy) checks for traps when the party enters an area where Lantern gives an uneasy feeling, and before anyone opens a chest, a drawer, a door or a trapdoor. Otherwise do not check. A found trap: a hero with thieves' tools disarms it, otherwise step round it.
- Searching: search each area once, using the search options Lantern offers, and take a red herring once at most. Once an area's searches only turn up flavour, move on. Pick up everything you find. Never pay a memory or any price that costs an ability.
{optline}
- Shops and traders: spend gold only on lasting upgrades the trader actually has in stock (weapons, armour, items with no use limit), most useful first. Buy no one-use cards and no mission information. Rest whenever the game offers it.
- Healing and potions: a hero at 0 hit points, or who would drop from a single hit (3 hit points or fewer), drinks or is given a potion. Between fights: Pip's Healer on anyone below half, and Hilda's Second Wind when below half.
- In every fight, play by this script:
  - All heroes go for the leader first, then concentrate on one foe at a time: the one that looks most hurt from Lantern's narration, otherwise the nearest. If the fight has a challenge (like a box that is burning), the hero nearest to it goes for it straight away, and the others cover.
  - Hilda: steps into the front line, between the foes and the others, next to as many foes as she can, and hits with her warhammer. Second Wind when below half her hit points. Action Surge in the first fight of a mission where two foes are next to her.
  - Tamsin: Hunter's Mark (free, from Favoured enemy) on the target at the start of the first two fights of each mission; the longbow every turn.
  - Pip: heal first (Healing Word on a hero at 0 hit points, or Cure Wounds on one below a third). Otherwise Bless on Hilda, Tamsin and himself on his first turn of a fight while he has a slot, then Sacred Flame at the target.
  - Sereth: Mage Armor at the start of every mission, before anything else, using a slot. In a fight: Sleep the first time two or more foes stand inside one 2 by 2 block and no hero would be caught, putting the leader in it if she can; Magic Missile when its darts would finish a foe; otherwise Fire Bolt. Shield when Lantern asks and she has a slot. If a foe is next to her, move away first, then Fire Bolt.
  - New spells and abilities from level-ups: use them where they clearly help, and note each use.
  - A hero at 0 hit points makes death saves as Lantern asks. Never run away.
- When a mission's goal is met, take Lantern's "finish the adventure" option.
- Play to the end of each mission, whatever happens.

THE LOOP
5. Each turn: read Lantern's reply, decide the players' reply (rolling the heroes' d20s when Lantern asks), send it with SendMessage to that mission's Lantern agent as the whole message, append both to the transcript, update the ledger, and log at the moments above. Say nothing to me until the end.
6. A mission ends when Lantern's reply ends with "## END OF TEST", after 250 Lantern replies, or if the agent stops answering as Lantern.

AT THE END, AND ONLY THEN
7. Write the report, for each mission and then together:
   - Result: win, partial or loss, and how many Lantern replies.
   - The fights, a row for each: what Lantern set up (from the narration and dice), how the fight started (which way in, or where the heroes stood, and who struck first), rounds, hit points the party lost as a share of its total, drops, potions, slots.
   - Against the simulator: on Normal with the standard party, each mission is sized for about one and a half heroes down at the party's rating, and each main fight costs roughly 35 to 45% of the party's hit points. Put the real figures beside that, with the rating each mission was played at.
   - The dice: the average of all foe d20 rolls, and of all hero d20 rolls, so luck can be judged.
   - The route through each map: areas in order with the way in and the clock, areas skipped and why, and whether the clock was tight.
   - Loot and shopping: everything found and missed, every trader's stock and what was bought, and each hero's kit at the start of every mission.
   - The optional beasts: how each was met, what the table chose and why, and whether its loot was won.
   - The party's state at the start of every fight (hit points, slots, potions, abilities left), to show how much it recovers between fights.
   - The party rating after each mission; lasting injuries, death saves and deaths.
   - Cost: Lantern replies per mission, and tokens if you can see them.
   - Lantern's mistakes per 100 replies, by category (rules, numbers, squares, saves, map text, other).
   - Drops: per mission, total drops and drops counting only each hero's first two, for the main fights and the optional fight separately.
   - The saves: every difference from your ledger, and whether each Lantern set the table exactly. The level-ups: what each hero gained, and whether the numbers were right.
   - Each rule listed under RECORDS: did it hold? Every slip, quoted.
   - Traps: every check (who, the roll, found or not), every trap that went off and its damage. The challenge (did the receipt survive?), the optional fights, the shards, the Tavern scenes, the closings.
   - Did each map run properly? Every place the map's text was unclear or left Lantern unsure.
   - Anything in the script you could not follow, and what you did instead.
8. THE FIGHTS FILE. (data.jsonl already holds every fight in full; this file is the same fights, readable.) A second file, chain-H{n}-fights.md: every fight, in this order for each: a header (mission and map, fight name, main or optional, party rating going in, difficulty, heroes); the start state just before initiative (each hero's square, hit points now and max, armour class, slots left by level, potions and usable cards, gear that changes a roll, effects running; each foe's token, name, square and any numbers Lantern stated or you can work out, marked "(inferred)"; the board's tiles and blocking tokens); every initiative roll and the order used; then every turn of every round, one line each: round, who, moved from-to, action, target, the d20 roll(s), damage or healing dice and total, result. Include foe turns and free swings. Copy the dice exactly; write "not recorded" rather than guessing. Plain markdown tables.
9. THE FULL EXPORT. One file, chain-test-H{n}-export.md: the report; the log, every line; all the saves, whole; the full transcript, word for word. Nothing cut. Give me three files as downloads: the export, chain-H{n}-fights.md, and chain-H{n}-data.jsonl (data.jsonl, renamed). Then save them to the computer's Lantern folder: if you do not have access yet, ask for access to C:\\Users\\josep\\Desktop\\Lantern\\test-results with the computer's folder-access tool (the user will approve it). If this chat can write to the computer's Lantern folder (C:\\Users\\josep\\Desktop\\Lantern), save the same three files there, in test-results\\H{n}\\, with the computer's file tools. Write only into that test-results folder. Never open, list or read anything else in the Lantern folder, above all never the uploads folder. If you cannot write there, the downloads are enough: do not stop or ask. If you cannot make files, paste them into this chat in parts and say "EXPORT COMPLETE" after the last part.
10. Tell me the result in one line per mission.

THE SAVE
{save_for(src, T[M[0][1]], n)}
"""
    open(f'/mnt/user-data/outputs/lt/chainH/{title}.txt', 'w').write(txt)
    print(title, len(txt))
