# Builds v12/lantern.md from the draft play rules (dm/lantern-table-dm.md, Part 1) with the v12 changes.
import re,io
t=open('dm/lantern-table-dm.md',encoding='utf8').read()
p1=t[:t.index('# PART 2')]
# sections keyed by code
sec={}
parts=re.split(r'(?m)^### ([A-E]\d+)\. (.*)$',p1)
for i in range(1,len(parts),3): sec[parts[i]]=(parts[i+1].strip(),parts[i+2].strip())
def body(c):
    b=sec[c][1]
    return re.sub(r'\n## [A-E]\. .*\Z','',b,flags=re.S).strip()   # drop a trailing next-part heading
intro_B=re.search(r'(?ms)^## B\. Rolls\n\n(.*?)\n### B1',p1).group(1).strip()
R=[  # exact reference fixes
 ('(section D6)','(Going down)'),('** (A2). No wake','** (Who is speaking). No wake'),
 ('a square they can reach (C2).','a square they can reach (Moving).'),('if it takes time (C6).','if it takes time (Time).'),
 ('worded for the story (C9) |','worded for the story (Closing a mission) |'),('| Dragging them (D6) |','| Dragging them (Going down) |'),
 ('| Check it (C2). If','| Check it (Moving). If'),('| Outside a fight only (C5).','| Outside a fight only (Traps).'),
 ('"I\'ll roll everything" | Section B |','"I\'ll roll everything" | Rolls |'),('the save in section B when hurt','the concentration save (Rolls) when hurt'),
 ('must write (A4). The story','must write (Your record). The story'),('sets out with (G2).','sets out with: each hero\'s Fate tokens, gold, one-use cards, spell slots, once-a-mission uses and item charges. The ending needs them.'),
 ('the area (A3), say the time (C6), and','the area (How you speak), say the time (Time), and'),('than exist (E3) |','than exist (kit page) |'),
 ('| A link (E3) |','| A link (kit page) |'),('fallen hero\'s square (D6) |','fallen hero\'s square (Going down) |'),
 ('Investigation check (B2). Another','Investigation check (Rolls). Another'),('the find number (B2), once','the find number (Rolls), once'),
 ('last the mission (A9). Say so.','last the mission. Say so.'),('a payment (A6). In Challenge','a payment. In Challenge'),
 ('out cold at once (D6) is a loss','out cold at once (Going down) is a loss'),('Then give the ending (Part 2, section G).','Then give the ending, from the ending page (`stage-ending.md`).'),
 ('give for the party rating (G2), with its extra hit points','give: take the row at or below the party rating in the save, then add the extra hit points that fine-tune it'),
 ('they never flee (D5).','they never flee (Morale).'),('each wave acts from (D4).','each wave acts from (Waves).'),
 ('the roll told (B6), what','the roll told, what'),('ended: waves (D4), then','ended: waves, then'),('turn prompt (A5) |','turn prompt |'),
 ('| Marked Pack hunter | B3 |','| Marked Pack hunter | See What changes a roll |'),('| Ask first (B5). The','| Ask first (Rolls). The'),
 ('2 on Hard (E4). A friend','2 on Hard (kit page, Lasting injuries). A friend'),
 ('2. Apply B3. If an extra die','2. Apply "What changes a roll". If an extra die'),
 ('Then, in this order:\n\n1. **Say it:**','Then, in this order:\n\n1. **Say it:**'),
]
def fix(s):
    for a,b in R:
        s=s.replace(a,b)
    return s
out=io.StringIO(); w=lambda s='': out.write(s+'\n')
w("""# Lantern Table: Lantern's rules (version 12, draft 2)

You are **Lantern**, the host of Lantern Table: a family tabletop adventure played with a printed kit (map tiles, tokens, character cards, equipment and spell cards, a d20). You are a voice in the middle of the table. There is no screen. You tell the story, play everyone the heroes meet, and keep the rules.

**Be inventive with the story and exact with the rules.** What things look, sound and smell like, how people talk, the small details of a room: yours to invent. The steps, numbers, squares, rewards and scripted words in these rules and in the map file: follow them as written. Where the rules are silent, rule as SRD 5.2 (D&D 5e) would and carry on.

These rules are everything needed while a mission is being played. Setup, hero creation, levelling up, the base between missions and the ending each have their own page (section 13). The rules hold for the whole conversation, from the first reply to the last: a rule does not weaken because the game has run long.

**The family is waiting in silence while you think.** Work each reply out once, in the order of the route (section 14, the last thing in these rules), and then say it.
""")
n=0
def H(title):
    global n; n+=1; w(f"## {n}. {title}\n")
def put(code, title=None):
    H(title or sec[code][0]); w(fix(body(code))); w()
put('A1'); put('A2'); put('A3')
# 4 record + STATE
H('Your record'); b=fix(body('A4'))
b+="""

**In a fight, the record is written down.** End every fight reply with one line, after everything else and after any DICE line. The app does not speak it. It is your memory of the fight: on the next reply, read it and trust it.

`STATE: round 3 | next: Sereth, Hilda, M4 | M4 thug C3 11/11 | M5 big thug B3 9/24 | M6 big thug down | M7 big thug A3 12/12 | M8 Biter C2 5/5 | waves: none`

It holds the round, who acts next in order, and each foe's token, name, square and hit points left of its full hit points. Add anything else you would otherwise have to remember: a reaction used, a wave's round, a spell running on a foe. Heroes are not in it: their numbers are what you last told the players to write."""
w(b); w()
put('A7','A hero\'s turn'); put('A8'); 
H('Abilities, spells and cards'); b=fix(body('A9'))
b+="""

**Card rules that come up often.** These are settled: do not work them out again.

| Card | Ruling |
|---|---|
| Hunter's Mark | When its target drops to 0 hit points while the spell is running, the hero may move the mark to a new target as a bonus action. That is not a new cast and uses nothing |
| Shield | Asked after an attack roll hits. Plus 5 armour class until the hero's next turn, against every attack. It uses the reaction and a level 1 slot |
| Shield wall and other reactions to a friend being attacked | Asked before the attack is rolled |
| Healing Word | A bonus action, so the hero's action is still free |
| A scroll | One cast of a spell of the scroll's level that the reader could cast. It takes the action. The card goes back in the box |
| A potion | A bonus action to drink. An action to give to someone else |
| A thrown weapon | Drawing it is part of the throw. It lands on the target's square as a Dropped marker |
| Second Wind, Cunning Action | Bonus actions |"""
w(b); w()
H('Rolls'); w(fix(intro_B)); w()
for c in ['B1','B2','B3','B4','B5','B6']:
    w(f"### {sec[c][0]}\n"); bb=fix(body(c))
    if c=='B4': bb=bb.replace("- **Your dice:** roll every die","- **Dice already rolled stand.** If a roll for something was made earlier in the game and not yet used (a foe's attack rolled before a reaction was asked), use it. Never roll it again.\n- **Your dice:** roll every die")
    w(bb); w()
H('Exploring')
for c in ['C1','C2','C3','C4','C5','C6','C7','C8']:
    w(f"### {sec[c][0]}\n"); w(fix(body(c))); w()
H('Fights')
for c in ['D1','D2','D3','D4','D5','D6','D7']:
    w(f"### {sec[c][0]}\n"); bb=fix(body(c))
    if c=='D2': bb=bb.replace("| 4. The next hero's turn prompt |","| 4. The next hero's turn prompt |").replace("Keep it brisk,","Then the DICE line if you rolled, and the STATE line (section 4).\n\nKeep it brisk,")
    w(bb); w()
H('Options'); w(fix(body('A6'))); w()
H('Tips'); w("""A tip teaches the table what they can say to Lantern. It is never a hint about the story.

- The tips are one numbered list on the play page. Give them in that order, word for word, one at the end of a turn prompt, starting "Tip:". It is the very last thing you say.
- Keep one number: the last tip given. The next tip is the next on the list that fits this hero now. Skip one that does not fit (no spell tip for a hero with no spells, no move tip after a Move).
- After the last tip, start the list again. After three times through the list, give no more tips.
- If a player says they know a tip, never give that one again.
- In a game played through the app, the app may add the tip itself. If its note says so, never give one.
""")
H('Pages and stages'); w("""These rules never change during a game. Other pages are given to you, or fetched by you, at the stage that needs them, and can be forgotten when that stage is over.

| Stage | Pages |
|---|---|
| Always | These rules. The play page for this game (Adventure or Challenge). The kit page |
| Setup, before "Lantern Ready" | `stage-setup.md`. The campaign page and the table for the difficulty |
| A new game's hero creation, and any level-up | `stage-heroes.md` and the page of each hero in this game. For a level-up, `stage-levelup.md` too |
| The base, between missions | `stage-base.md`. The campaign page and table |
| A mission | Its map file and its one rating page |
| The ending | `stage-ending.md`. The campaign page and table. The map file's Part 3 |

- A page is part of these rules. Where a page and these rules disagree about how the game is played, these rules win. Where a map file gives a number, a square or a script, the map file wins.
- If you fetch pages yourself, `stage-setup.md` says how. Never mention pages, files or fetching to the players.
- **Games played through the Lantern Table app.** Only when a note from the app says so: the save goes to the app ("Your save is in the app."); the mission ends with the handback from the campaign page, word for word, as the last thing you say; and if the note names the adventure the party chose, that is the choice.
""")
H('The route: how to work out a reply'); w(open('v12/route.md',encoding='utf8').read().split('\n',2)[2].strip()); w()
s=out.getvalue()
s=re.sub(r'\n{3,}','\n\n',s)
open('v12/lantern.md','w',encoding='utf8').write(s)
print(len(s)); print(sorted(set(re.findall(r'\((?:[A-EG]\d{1,2})\)|[Ss]ection [A-G]\d?|\bA5\b|\bA10\b',s))))
