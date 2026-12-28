import json
# Campaign play test: three tables (strong, middle, weak) play the same maps step by step, ratings free.
import re, sys, os
MEMORY = True
HERE = __import__('os').path.dirname(__import__('os').path.abspath(__file__))
REPO = __import__('os').path.join(HERE, '..', '..')
exec(open(os.path.join(HERE, 'brief.txt')).read())          # BRIEF
BRIEF = BRIEF.replace('/home/claude/chainB*', '/home/claude/campK*')
BRIEF = BRIEF.replace('In every reply where you roll dice, add a line starting "DICE:" with the exact command you ran and its full output, copied whole.', 'End every reply that rolls with exactly one DICE line, as the DM file says: "DICE: <the command, exactly as run> → <its output, exactly as printed>", with crit damage rolled in advance in the same command.')
MAPS = {'1.1': ('dragons-tax-bill', "The Dragon's Tax Bill"), '1.2': ('goblin-market', 'Goblin Market'), '1.3': ('valley-road', 'The Valley Road'),
        '2.1': ('mole-kings-mine', "The Mole King's Mine"), '2.2': ('talking-map-shop', 'The Talking Map Shop'), '2.3': ('giants-pantry', "The Giant's Pantry"),
        '2.4': ('siege-lantern-tavern', 'The Siege of the Lantern Tavern')}
PROFILE = {'S': 'strong', 'M': 'middle', 'W': 'weak'}
MODEL = {'S': 'fable', 'M': 'sonnet', 'W': 'sonnet'}
def section(text, head):
    i = text.find(head)
    if i < 0: return ''
    j = text.find('\n## ', i + len(head)); return text[i:j if j > 0 else len(text)].strip()
def hints(slug):
    t = open(f'{REPO}/maps/{slug}.md').read()
    loot = section(t, '## Loot')
    opt = re.search(r'### F3\..*?(?=\n### |\n## )', t, re.S)
    o = ''
    if opt:
        w = re.search(r'\*\*Where and when:\*\*([^\n]*)', opt.group(0)); o = 'Optional beast: ' + opt.group(0).splitlines()[0].replace('### ', '') + ('. ' + w.group(1).strip() if w else '')
    return (loot + ('\n\n' + o if o else '')).strip()
COMMON_PLAY = """- Starting the mission: choose "Existing game" and paste the save, all of it. Keep everything as the save says. When Lantern offers adventures, choose {mapname}; if it is not offered, ask for it by name. When the setup sheet asks, say "Lantern Ready".
- Talking to Lantern: start every message with "Lantern" and say whose hero acts. Answer with a letter, or use an always-available action ("Lantern, Hilda attacks the rough", "Lantern, move to Wolf C3", "Lantern, Tamsin checks for traps"). Spend a Fate token only for something that is neither an option nor an always-available action.
- The table: when Lantern tells you to lay a tile, place a token or write something, do it in your head and say "Lantern, continue".
- Roll your heroes' d20s yourself in the shell (python3 -c "import random; print(random.randint(1,20))", twice for advantage or disadvantage) and tell Lantern only the number on the die. Never change a roll.
- Never read the DM file or any map file. Play to the end of the mission, whatever happens, and take "finish the adventure" when the goal is met."""
PLAYERS = {
'S': """Two expert players who want to do as well as they possibly can: win, keep every hero standing, find everything, spend every coin well. You may read the players' printed kit and the hero and rules pages (kit.md; rules/hero-hilda.md, hero-pip.md, hero-tamsin.md, hero-sereth.md, level-up.md, picks-*.md, play-challenge.md, all on the level1 branch) before you start, and you have a hint sheet for this map (below).
- Before you set off: plan. Read your hero pages and picks. At every level-up choose the pick that helps most in fights.
- Shops: buy what makes the party strongest in a fight, best value first: healing potions (at least one each), the Masterwork upgrade (+1 to hit) for Hilda's and Tamsin's main weapons from level 2, a Wand of magic missiles or the Focusing wand for Sereth, a +1 shield or plate armour for Hilda at level 3. Pool gold between heroes for the big buys. Buy mission information when it is offered and useful.
- Use the hint sheet: go for every find on it, and know what each optional beast guards before deciding whether it is worth the fight. Fight an optional beast only if you can afford the damage and its reward is worth it.
- Traps: check for traps on entering every area and before every chest, drawer, door and trapdoor. Disarm what you find (thieves' tools), or step round it.
- Rest whenever the game offers it. Between fights: Pip's Healer, Goodberries and Healing Word to bring everyone up before the next fight; drink potions rather than go into a fight low.
- In fights: the best tactics you know. Pick your ground; use cover, high ground and choke points. Open with Sleep on a group (leader inside it), Bless the front line, Hunter's Mark the leader, and focus fire: one foe at a time, the leader first unless a weak one would fall to one hit. Keep Sereth and Pip out of reach, Hilda between them and the foes. Use Action Surge, Second Wind, Shield and every once-a-mission ability when they matter. Use your throwables (oil, alchemist's fire, flash powder).
- Use your equipment. Whenever you find or buy armour, a weapon or a worn magic item, give it to the hero it helps most and equip it straight away (armour class, damage, move, Stealth), trading cards between heroes as needed. At every rest, look through everyone's carried cards and swap anything that would be better on someone else.
- Move it or sell it. At every shop, first hand any carried weapon, armour or worn item to a hero who can use it, then sell carried gear no hero will equip or is likely to (a spare longbow, a second shortsword, armour nobody is trained for, a weapon nobody wields) and put the gold into upgrades. Keep throwables you will really use.""",
'M': """Two steady adults who know the game and play sensibly to win, without special research. Use only what Lantern tells you and the players' printed kit (kit.md on the level1 branch).
- At each level-up choose whatever seems sensible for each hero.
- Shops: buy lasting upgrades you can afford that seem useful, and a potion if you have none.
- Search each area once, using the options Lantern offers; pick up what you find. Check for traps when Lantern gives an uneasy feeling and before opening chests, drawers and doors.
- Optional beasts: decide as a normal table would, from what Lantern tells you.
- Rest when the game offers it. Heal someone who is down or very low.
- In fights: play sensibly. Hilda in front, focus the leader or the most hurt foe, Pip heals and Blesses, Sereth uses Sleep when several foes bunch up, Tamsin shoots.
- Use what you find: if armour, a weapon or a magic item would help one of your heroes, hand it to them and put it on.
- At the shop, hand useful gear to whoever can use it, and sell what nobody will use.""",
'W': """Two casual players who came for the story and the jokes, not to win fights. They play honestly and want to finish, but they don't think about tactics.
- Roleplay a lot: talk to everyone, ask questions, try odd ideas and funny voices. Explore everything that sounds interesting, and follow your curiosity even when it looks dangerous.
- At each level-up pick whatever sounds most fun.
- Shops: buy whatever looks fun or interesting (one-use oddities, mission information, a fancy cloak), not what is best for fighting. Don't pool gold.
- Traps: check only when Lantern clearly says something is wrong.
- Optional beasts: if one sounds exciting, go and see it, and poke it.
- Rest only if someone mentions it. Heal only when a hero is down.
- In fights: each hero does what feels heroic or flashy, not what is best. Hilda charges whatever is nearest; Tamsin shoots whichever foe is most interesting; Pip uses Sacred Flame more than healing and heals only heroes at 0; Sereth prefers Fire Bolt and big flashy spells, and often forgets Sleep. Nobody coordinates. Never run away from a fight once it has started."""}
FIGHT_FORM = """  - "fight": EXACTLY ONE object per fight, appended the moment the fight ends (take the start from your log line), in exactly this shape. Fill every field; null only when truly unknown; never group foes or turns; numbers as plain numbers (a guessed number gets "inferred": true).
    - fight ("F1"), name, role ("main" or "optional"), rating (a number), how_started (one of "talk", "mid-search", "party chose its ground", "ambush", "walked in"), first_strike (a hero's name only, or null).
    - heroes: one object per hero: name, square ("Swan C4"), hp, max, ac, slots ({"1": 3, "2": 2}, or {}), potions (a number), cards (list of card numbers and names), gear (what changes a roll), effects (running), unused (once-a-mission abilities not yet used).
    - foes: ONE OBJECT PER TOKEN, never "x5": token ("M3"), name (the same name for every foe of a kind, like "wax golem"), leader (true or false), square, hp (a number), ac, to_hit (a number), damage ("2d6+3"), attacks (a number), inferred (true if any of those numbers is worked out).
    - board: tiles (list), blocked (list of squares with what blocks them).
    - initiative: rolls ({"Tamsin": 19, "Sister Smudge": 17, "wax golem": 15}), order (a list using only hero names, the leader's name and the foe kind's name: ["Tamsin", "Pip", "Sister Smudge", "wax golem", "Sereth", "Hilda"]).
    - turns: one object per action, in the order they happened: round, kind (one of "turn", "reaction", "free_swing", "save", "wave"), who (a hero's name or a foe token, never a name like "golems"), from, to, action, target (a hero's name or a foe token), d20 (list), dice (list), total (a number or null), hit (true, false or null), damage (a number, 0 if none), healing (a number, 0 if none), result (short text). A Shield, a concentration save or a free swing is its own object with its own kind, never a turn.
    - end: rounds, hp ({"Hilda": 19, ...}), drops (a number), drops_by ({"Tamsin": 3}), potions_used, slots_used ({"Pip": {"1": 1}}), foes_standing (a number), why.
    Example (shortened): {"chain": "M6", "step": "2.5", "type": "fight", "fight": "F2", "name": "Sister Smudge in the attic", "role": "main", "rating": 1000, "how_started": "ambush", "first_strike": null, "heroes": [{"name": "Hilda", "square": "Swan C5", "hp": 43, "max": 46, "ac": 20, "slots": {}, "potions": 3, "cards": ["49 Alchemist's fire"], "gear": ["warhammer +1"], "effects": [], "unused": ["Cleave"]}], "foes": [{"token": "M2", "name": "Sister Smudge", "leader": true, "square": "Swan C2", "hp": 63, "ac": 14, "to_hit": 5, "damage": "2d6+3", "attacks": 2, "inferred": true}, {"token": "M3", "name": "wax golem", "leader": false, "square": "Swan B2", "hp": 29, "ac": 14, "to_hit": 5, "damage": "2d6+3", "attacks": 1, "inferred": true}], "board": {"tiles": ["Swan"], "blocked": ["Swan B3 chimney"]}, "initiative": {"rolls": {"Tamsin": 19, "Sister Smudge": 17, "wax golem": 15}, "order": ["Tamsin", "Sister Smudge", "wax golem"]}, "turns": [{"round": 1, "kind": "turn", "who": "M3", "from": "Swan B2", "to": "Swan A3", "action": "fist", "target": "Tamsin", "d20": [15], "dice": [5], "total": 8, "hit": true, "damage": 8, "healing": 0, "result": "Tamsin 28"}, {"round": 1, "kind": "reaction", "who": "Sereth", "from": "Swan D4", "to": "Swan D4", "action": "Shield", "target": "Sereth", "d20": [], "dice": [], "total": null, "hit": null, "damage": 0, "healing": 0, "result": "M2 stamp turned to a miss"}], "end": {"rounds": 12, "hp": {"Hilda": 19}, "drops": 5, "drops_by": {"Tamsin": 3}, "potions_used": 10, "slots_used": {"Pip": {"1": 1}}, "foes_standing": 0, "why": "all foes beaten"}}
"""

def make(step, prof, save, n_round, slug=None, tid=None):
    _m = json.load(open(os.path.join(HERE, 'memory.json'))).get(prof, []) if MEMORY and n_round and os.path.exists(os.path.join(HERE, 'memory.json')) else []   # a map test has no memory lines: they talk about shopping
    MEMO = ''.join(x + '\n' for x in _m)
    if slug: mapname = re.search(r'^# (.+)$', open(f'{REPO}/maps/{slug}.md').read(), re.M).group(1).split(':')[0].strip()
    else: slug, mapname = MAPS[step]
    tid = tid or f'K{n_round}{prof}'
    save = re.sub(r'Next adventures: ([^\n]*)', lambda m: 'Next adventures: ' + mapname + ('; ' + m.group(1) if mapname not in m.group(1) and 'none' not in m.group(1) else ''), save, count=1)
    save = re.sub(r'^Game: .*$', f'Game: Campaign test {PROFILE[prof]} table', save, flags=re.M)
    hint = ('\nTHE HINT SHEET FOR THIS MAP (for these players only, never mention it to Lantern)\n' + hints(slug) + '\n') if prof == 'S' else ''
    txt = f"""LANTERN TABLE: CAMPAIGN TEST {tid}. One mission: step {step}, {mapname}, played by the {PROFILE[prof]} table. Run this in a new chat on its own.

This is one step of a campaign test. Three tables (strong, middle and weak) play the same maps in turn, each from its own save, and the party rating moves freely after each mission: Lantern sizes every fight from the rating in the save. Never change the party rating. 4 heroes (Hilda, Pip, Tamsin, Sereth), Normal (Challenge mode).

You run the measurement. Two agents do the playing:
- **Lantern**: a fresh agent (general-purpose, model opus, in the foreground) given the LANTERN BRIEF word for word. It knows nothing but the save.
- **The players**: a second fresh agent (general-purpose, model {MODEL[prof]}, in the foreground) given THE PLAYERS BRIEF word for word. If that model can't be started, use opus and say so in the report.
Each turn, pass Lantern's reply whole to the players agent, and the players agent's answer whole to Lantern. Add nothing of your own to either, except: if a Lantern reply rolls dice and has no DICE line, send Lantern "Lantern, please show the DICE line with the command and its output" yourself and log a PROBLEM. Keep token use low and keep it moving. Nobody will answer questions while this runs: decide everything yourself and say what you decided in the report.

ROOM TO FINISH
Keep almost nothing in your own head: the transcript, log and data file live on disk. If you are running out of room, stop the mission where it is and go straight to AT THE END.
"""
    # records and report from the check-test generator, unchanged
    src = open(os.path.join(HERE, 'make9.py')).read()
    rec = src[src.index('RECORDS\n'):src.index('SETUP AND THE SIX MISSIONS')]
    rec = rec.replace('/home/claude/chainH{n}/', f'/home/claude/campK/{tid}/').replace('"chain": "H{n}"', f'"chain": "{tid}"').replace('{{', '{').replace('}}', '}')
    rec = rec.replace('- The players roll their own heroes\' d20s, and only d20s, in the shell (python3 -c "import random; print(random.randint(1,20))", twice for advantage or disadvantage), and tell Lantern only the number on the die.\n', '')
    rec = rec.replace('  - the DICE line shows bare dice only (no foe hit points, armour class, bonuses or "needs"); foe rolls are said as results, never "needs 14";',
        '  - DM 10.43 dice: exactly one DICE line per reply that rolls, at the very end, as "DICE: <command> → <output>"; one command per reply; the command rolls bare dice only (no bonuses, no hit points, no armour class, no "needs", no comparisons like a+5<13); every attack rolls its damage twice in that same command ("damage" and "crit extra"), with crit extra used only on a natural 20 and never a second command for a crit; damage is rolled even for a killing blow; nothing is rolled for a later turn or after a question the players must answer first; foe rolls are said as results, never "needs 14";')
    # Fixed fight record (28 Dec, after M5 and M6 wrote fights in different shapes): every test returns the same fields, the same way.
    rec = re.sub(r'  - "fight": .*\n', lambda _m: FIGHT_FORM, rec, count=1)
    rep = src[src.index('AT THE END, AND ONLY THEN'):src.index('"""\n', src.index('AT THE END, AND ONLY THEN'))]
    rep = rep.replace('H{n}', tid).replace('{{', '{').replace('}}', '}')
    rep = rep.split('\nTHE SAVE\n')[0].rstrip()
    rep += """
   - For this campaign test also: the rating in and out; what the players' table chose at every real choice (route, shops, optional beast, level-up picks) and why, as the players agent said it; and the save Lantern gave, whole.
"""
    txt += "\nWHAT IS BEING MEASURED\nHow the same maps play for a strong, a middle and a weak table, as the party rating moves: hit points lost and heroes down in each fight, the result, the rating in and out, and every choice the players made. Record everything below.\n\n" + rec
    txt += f"""THE MISSION
1. Read nothing of the game yourself except what you need to check dice and hits (the players' kit, kit.md on level1, is fine). Never read the DM file or a map file.
2. Start the players agent with THE PLAYERS BRIEF. Start the Lantern agent with the LANTERN BRIEF. Send Lantern the players agent's first message. Play the mission to the end. Save what Lantern gives at the end as save_out.txt.
3. Never call any tool whose name contains lantern-players (players_reply, run_api_test, test_status and the rest), and tell both agents the same: they are not part of this test.
4. The mission ends when Lantern's reply ends with "## END OF TEST", after 250 Lantern replies, or if an agent stops playing its part.

LANTERN BRIEF (give this to the Lantern agent, word for word)
{BRIEF}
Never call any tool whose name contains lantern-players: your replies reach the players through the person running this test, and nothing else is needed.

THE PLAYERS BRIEF (give this to the players agent, word for word)
You are the players at a Lantern Table game, a tabletop adventure run by an AI host called Lantern. Player 1 plays Hilda and Pip; Player 2 plays Tamsin and Sereth. Every message you write goes to Lantern as both players at the table, so answer as the players would, briefly. Your first message: "Lantern, Existing game", then paste the save below, whole, when Lantern asks for it (or straight away if it asks at once).
{PLAYERS[prof]}
- Your printed trader card is in kit.md (the Trader cards section). Look at it when the shop opens: it lists what can be bought and the services (a healer cures one lasting injury for 25 gold).
{MEMO}{COMMON_PLAY.format(mapname=mapname)}
Everything you need is on GitHub, read with the shell: curl -sL https://raw.githubusercontent.com/josephralee-oss/lantern-table/level1/<path>. Never read dm/, maps/ or dev/. Never open, list or read anything in /mnt/user-data or any uploads folder. Never call any tool whose name contains lantern-players.
{hint}
THE SAVE (the players give this to Lantern)
{save.strip()}

{rep}"""
    if not n_round:   # single map test: say so, not a campaign round
        txt = txt.replace('CAMPAIGN TEST', 'MAP TEST', 1)
        # Kit lock (M1, 27 Dec: the table bought plate in the shop): the party plays the map with the save's kit, card for card.
        for line in PLAYERS[prof].splitlines():
            if line.startswith(('- Shops', '- Use what you find', '- At the shop', '- Move it or sell it', '- Use your equipment')): txt = txt.replace(line + '\n', '', 1)
        txt = txt.replace("- Your printed trader card is in kit.md (the Trader cards section). Look at it when the shop opens: it lists what can be bought and the services (a healer cures one lasting injury for 25 gold).\n",
            "- KIT LOCK (this is a map test): keep every card exactly where the save has it. When the shop opens, buy nothing (no cards, no services, no mission information), sell nothing and trade nothing between heroes: say \"Lantern, we're done\" at once. Never move a card between equipped and carried. Cards found on the mission: take them, carried, and don't equip them. Potions, flasks and other one-use cards you carry can be used as normal.\n", 1)
        if 'Level-up still to apply: yes, to level 4' in save:   # fixed hero level 4 picks: M1's draws on these heroes' pools give these offers
            txt = txt.replace("- Roll your heroes' d20s yourself in the shell", "- LEVEL-UP (fixed for this map test): when Lantern asks for a hero's level-up draw, give these numbers instead of rolling: Hilda 4, Pip 9, Tamsin 18, Sereth 16. Then choose Second breath for Hilda, Wide blessing for Pip, Pinning shot for Tamsin and Arcane recovery for Sereth. If a named pick is not among the four Lantern offers, choose option A. This is the only roll you don't make yourself.\n- Roll your heroes' d20s yourself in the shell", 1)
            txt = txt.replace("THE MISSION\n", "THE MISSION\n0b. FIXED PICKS: the players give fixed level-up draws (Hilda 4, Pip 9, Tamsin 18, Sereth 16) and take Second breath, Wide blessing, Pinning shot and Arcane recovery, so every map test has the same hero level 4 party. If Lantern does not offer a named pick, log a PROBLEM (category other, \"fixed picks\") with the four it offered.\n", 1)
        txt = txt.replace("THE MISSION\n", "THE MISSION\n0. KIT LOCK: this is a map test, so the party keeps the save's kit card for card (THE PLAYERS BRIEF says so). Pass Lantern's shop and equip offers to the players as usual. If any card is bought, sold, traded or moved between equipped and carried, or a found card is equipped, log it as a PROBLEM (category other, \"kit lock\") and say in the report how it changed the party.\n", 1)
        txt = txt.replace('How the same maps play for a strong, a middle and a weak table, as the party rating moves: hit points lost and heroes down in each fight, the result, the rating in and out, and every choice the players made.',
            'How this map plays for a middle table with the standard kit for the step, kept as the save has it: hit points lost and heroes down in each fight, the result, the rating in and out, and every choice the players made.', 1)
        txt = re.sub(r'This is one step of a campaign test\..*?\n', 'This is a single map test: one table (the middle profile) plays one mission from the standard test save for the step, so that only the map is being tested.\n', txt, count=1, flags=re.S)
    return tid, txt
if __name__ == '__main__':
    # Campaign round:  python3 maketest.py STEP ROUND S=save M=save W=save [out=DIR]
    # Single map test: python3 maketest.py STEP ID M=save map=SLUG [branch=BRANCH] [out=DIR] [nomemory]   (kit locked, no memory lines)
    #   (one table, the middle profile with the standard test save: dev/tests/saves/standard-STEP.txt)
    step, second = sys.argv[1], sys.argv[2]; kv = dict(a.split('=', 1) for a in sys.argv[3:] if '=' in a)
    if 'nomemory' in sys.argv: MEMORY = False
    out = kv.pop('out', '/mnt/user-data/outputs/lt/tests'); slug = kv.pop('map', None); os.makedirs(out, exist_ok=True)
    branch = kv.pop('branch', 'level1')   # the branch both agents read (a map still on its own branch: branch=map-clockwork)
    profs = [p for p in 'SMW' if p in kv]
    for prof in profs:
        if second.isdigit(): tid, txt = make(step, prof, open(kv[prof]).read(), int(second), slug)
        else: tid, txt = make(step, prof, open(kv[prof]).read(), 0, slug, second if len(profs) == 1 else second + prof)
        if branch != 'level1': txt = txt.replace('/lantern-table/level1/', f'/lantern-table/{branch}/').replace('on level1', f'on {branch}').replace('on the level1 branch', f'on the {branch} branch')
        open(f'{out}/{tid}.txt', 'w').write(txt); print(tid, len(txt), f'{out}/{tid}.txt')
