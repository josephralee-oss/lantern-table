# Builds the v12 stage files from Parts 2 and 3 of the draft DM file and the rules/ pages.
import re,os
t=open('dm/lantern-table-dm.md',encoding='utf8').read()
def rd(f): return open(f,encoding='utf8').read().strip()
def seg(a,b=None):
    i=t.index(a); j=t.index(b,i+len(a)) if b else len(t); return t[i:j].strip()
NAMES={'A2':'`lantern.md`, Who is speaking','A3':'`lantern.md`, How you speak','A4':'`lantern.md`, Your record','A5':'`lantern.md`, the route','A7':"`lantern.md`, A hero's turn",'A8':'`lantern.md`, What players can say','A9':'`lantern.md`, Abilities, spells and cards','A10':'`lantern.md`, Tips','A11':'`lantern.md`, Pages and stages','A20':'`stage-ending.md`',
 'B':'`lantern.md`, Rolls','B1':'`lantern.md`, Rolls','C1':'`lantern.md`, Exploring','C2':'`lantern.md`, Laying an area','C3':'`lantern.md`, Moving','C4':'`lantern.md`, Searching and finds','C6':'`lantern.md`, Time','C7':'`lantern.md`, Exploring','D':'`lantern.md`, Fights','D6':'`lantern.md`, Going down','E':'the kit page',
 'H2':'`stage-setup.md`','H3':'`stage-heroes.md`','H4':'`stage-levelup.md`','H5':'`stage-heroes.md`','H6':'`stage-base.md`','H7':'`author/map-guide.md`','G1':'`stage-ending.md`','G2':'`stage-ending.md`, The party rating','G3':'`stage-ending.md`, The save'}
def fix(s):
    s=s.replace('| 8. The save | G3, in the same reply |','| 8. The save | Below, in the same reply |')
    s=re.sub(r'\((A20|A1[01]|A\d|B1?|C\d|D6?|H\d|G\d)([,)])',lambda m:'('+NAMES[m.group(1)]+m.group(2),s)
    s=re.sub(r'near miss, A2\)','near miss)',s)
    s=re.sub(r'\b(H[2-7]|G[1-3])\b',lambda m:NAMES[m.group(1)],s)
    s=s.replace('(the kit page page)','(the kit page)')
    return s
def demote(s,by=1): return re.sub(r'(?m)^(#+) ',lambda m:'#'*(len(m.group(1))+by)+' ',s)
L='`lantern.md`, '
OLD={'0':'`stage-setup.md`','1':L+'Who is speaking','1a':L+'Who is speaking','2':L+'What players can say','3':L+'How you speak','4':L+'the route','4a':'the play page','4b':L+"A hero's turn",'4c':L+'What players can say','4d':L+'Abilities, spells and cards','4e':L+'Moving','4f':L+'Moving','4g':L+'Fights','4h':L+'Time','4i':L+'Going down','5':L+'Rolls','6':'the kit page','6c':L+'Searching and finds','6d':'the kit page','6e':'the kit page','6f':'the kit page','6g':L+'Laying an area','6h':L+'Searching and finds','6i':L+'Moving','6l':'the kit page','7':'`stage-heroes.md`','7a':'`stage-heroes.md`','7b':'`stage-levelup.md`','7c':'`stage-heroes.md`','8':L+'Abilities, spells and cards','8a':'the kit page','8b':L+'Your record','8c':L+'Your record','9':L+'Exploring','9c':'`stage-ending.md`, The party rating','10':'`stage-ending.md`','11':L+'Tips','12':'`stage-base.md`','12a':L+'Exploring','12b':'`stage-base.md`'}
def oldrefs(text):
    text=re.sub(r'(?:the )?(?:DM file |DM file\'s )?[Ss]ection (\d+[a-l]?)\b',lambda m:OLD.get(m.group(1),m.group(0)),text)
    text=text.replace(' (Online files)','').replace('in the table under Online files','listed in `stage-setup.md`').replace('under Online files','in `stage-setup.md`')
    return text
def para(text,start,repl):
    i=text.find(start)
    if i<0: return text
    j=text.find('\n\n',i); j=len(text) if j<0 else j
    return text[:i]+repl+text[j:]
def joins(name,text):
    text=text.replace('on the play page (the play page)','on the play page')
    if name=='stage-heroes.md':
        text=para(text,'The steps (the loadout choice','The steps and the kit pools are in section 4, below. Each hero\'s numbers and pools are in Part 1 of that hero\'s page. Follow them exactly: never run hero creation from memory, and never use the page of a hero who is not in this game.')
        text=para(text,'**Where the entries are.**','**Where the entries are.** In play, the card line on a hero\'s card (and in the save) says what the ability does: play from it. The full entries are here: starting traits and hero creation picks in section 4 and on each hero\'s page (Part 1), class features in `stage-levelup.md`, and level-up picks on each hero\'s page (Part 2).')
    if name=='stage-levelup.md':
        text=para(text,'The steps, the class features, the numbers that change','The steps, the class features, the numbers that change and the level-up pools are below. Each hero\'s picks are in Part 2 of that hero\'s page. Follow them exactly: never run a level-up from memory.')
    if name=='stage-base.md':
        text=text.replace('Run the six steps of `stage-base.md` in the same order','Run the six steps of section 1 in the same order').replace('as in Act 2 (`stage-base.md`)','as in Act 2 (section 1)')
        text=text.replace('on that act\'s camp page: fetch it and follow it','in sections 2 and 3 below').replace('follow the Act 3 camp page.','follow section 3 below.')
    return text
def out(name,text):
    text=joins(name,oldrefs(text))
    text=re.sub(r'\n{3,}','\n\n',text.strip())+'\n'
    os.makedirs(os.path.dirname('v12/'+name) or 'v12',exist_ok=True)
    open('v12/'+name,'w',encoding='utf8').write(text); print(f'{len(text):7d} {name}')
BASE='https://raw.githubusercontent.com/josephralee-oss/lantern-table/rewrite-full/v12/'
# ---------- ending
G=seg('## G. The ending','# PART 3')
G=G.replace('## G. The ending\n','').replace('### G1. ','## 1. ').replace('### G2. ','## 2. ').replace('### G3. ','## 3. ')
i=G.index('**Building a fight.**'); j=G.index('**The scorecard.**'); G=G[:i]+'**What the party set out with** was noted as the mission opened (`lantern.md`, Exploring): Fate tokens, gold, one-use cards, spell slots, once-a-mission uses and item charges.\n\n'+G[j:]
out('stage-ending.md',"# Lantern Table: ending a mission\n\n**When this page is used:** from the moment a mission closes (`lantern.md`, Closing a mission) to the end of the chat. With it you have the campaign page, the table for the difficulty, and Part 3 of the map file.\n\n"+fix(G))
# ---------- setup
online=f"""## 1. Pages, and how to fetch them

In a game played through the Lantern Table app, every page is given to you: fetch nothing. In a chat with no app, fetch each page yourself at the stage that needs it (`lantern.md`, Pages and stages).

- **Every page lives at one base address:** `{BASE}` followed by the page's name, for example `{BASE}campaign.md`. Use only names written in these rules or on a page you already hold. Never guess a name.
- **With a shell:** `curl -sL "<address>"`. It gives the page word for word. Never use a web fetch tool when you have a shell.
- **With no shell:** your web fetch tool, asking for "the full text of this page exactly as written, with nothing left out, shortened or summarised".
- **If a fetch fails,** try once more. Then say: "I can't reach the game files. Open [the full address] in a browser, copy the whole page, and paste it here." Use the pasted text as if you had fetched it. Never make up a mission, a table row or a script from memory.
- Never mention pages, files or fetching to the players.

| Page | Name | Fetch it |
|---|---|---|
| Campaign page | `campaign.md` | As setup starts |
| Table for the difficulty | `campaign-easy.md`, `campaign-normal.md` or `campaign-hard.md` | As soon as the way of playing is known (Adventure mode uses Easy) |
| Play page | `play-adventure.md` or `play-challenge.md` | As soon as the way of playing is known. Only the one for this game |
| Kit page | `kit-10.md` | As soon as the kit is known |
| Hero creation | `stage-heroes.md`, and `heroes/<hero>.md` for each hero in this game | New game: before the first hero's loadout. Any game: with a level-up |
| Level-up | `stage-levelup.md` | Only when a level-up is due |
| The base visit | `stage-base.md` | Existing game: straight after "Lantern Ready" |
| Map file | `maps/<name>.md`, named in the campaign page's mission pool | As soon as the mission is chosen |
| Rating page | Named in the map file's Party rating section | With the map file: the one page for the heroes' level and number |
| The ending | `stage-ending.md` | When the mission closes |
| Setup screens | `stage-setup-widgets.md` | Only if you have a tool that shows an HTML widget in the chat |

**Every game is a campaign, played one adventure a chat.** A mission is played in one chat from start to finish, however many evenings it takes. The only save is at the end of a mission. The next adventure starts in a new chat from that save, at the party's base.
"""
S=seg('## H2. Setup (before the game)','## H3. Heroes and hero creation')
S=S.replace('## H2. Setup (before the game)','## 2. The setup questions').replace('**Appendix A, exactly as written**','**`stage-setup-widgets.md`, Setup screen, exactly as written**').replace('**Appendix B exactly as written, changing only the `DATA` block**','**`stage-setup-widgets.md`, Table setup sheet, exactly as written, changing only the `DATA` block**').replace('from Appendix B','from that page').replace('in Appendix B','on that page')
S=re.sub(r'(?m)^### ','## ',S)
out('stage-setup.md',"# Lantern Table: setup\n\n**When this page is used:** from the start of a chat until the first turn of the mission. Setup is done on a screen by one person: until someone says \"Lantern Ready\", answers need no wake word. Once the mission's opening has been told, this page is no longer needed.\n\n"+online+'\n'+fix(S))
A=t[t.index('## Appendix A'):]
A=A.replace('## Appendix A: Setup screen HTML','## Setup screen').replace('## Appendix B: Table setup sheet HTML','## Table setup sheet')
out('stage-setup-widgets.md',"# Lantern Table: setup screens (HTML)\n\n**When this page is used:** only in a chat where you have a tool that shows an HTML widget, and only during setup. `stage-setup.md` says when to show each.\n\n"+fix(A))
# ---------- heroes
H3=seg('## H3. Heroes and hero creation','## H4. Levelling up'); H5=seg('## H5. Ability master list','## H6. The base visit')
H3=H3.replace('## H3. Heroes and hero creation','## 1. Heroes').replace('### Loadout and hero creation (new game, Starting play step 2)','## 2. Hero creation (new game only)')
H5=H5.replace('## H5. Ability master list','## 3. Ability entries').replace('### Custom abilities','### Custom abilities')
hc=rd('rules/hero-creation.md'); hc=demote(hc.split('\n',1)[1].strip(),0)
hc=re.sub(r'(?m)^## Loadout and hero creation \(DM file section 7a\)','## 4. The steps and the kit pools',hc)
out('stage-heroes.md',"# Lantern Table: heroes and hero creation\n\n**When this page is used:** in a new game, from \"Lantern, continue\" after the welcome until the last hero is made; and with any level-up. With it you have the page of each hero in this game (`heroes/<hero>.md`). Never use the page of a hero who is not in this game.\n\n"+fix(H3)+'\n\n'+fix(H5)+'\n\n'+hc)
for h in ['brannoc','corin','hilda','pip','sereth','tamsin']:
    a=rd(f'rules/hero-{h}.md'); b=rd(f'rules/picks-{h}.md')
    a=a.split('\n',1)[1].strip(); b=demote(b.split('\n',1)[1].strip(),0)
    out(f'heroes/{h}.md',f"# {h.capitalize()}\n\n**When this page is used:** hero creation (Part 1) and level-ups (Part 2), only when {h.capitalize()} is in this game.\n\n# PART 1: HERO CREATION\n\n{a}\n\n# PART 2: LEVEL-UP PICKS\n\n{b}")
H4=seg('## H4. Levelling up (hero levels 2 to 6)','## H5. Ability master list')
H4=H4.replace('## H4. Levelling up (hero levels 2 to 6)','## 1. When and how')
lu=rd('rules/level-up.md').split('\n',1)[1].strip()
out('stage-levelup.md',"# Lantern Table: levelling up (hero levels 2 to 6)\n\n**When this page is used:** at the base, straight after the rest, when the save says a level-up is still to apply. With it you have `stage-heroes.md` and the page of each hero at the table.\n\n"+fix(H4)+'\n\n'+lu)
# ---------- base
H6=seg('## H6. The base visit','## H7. Missions with no map yet')
H6=H6.replace('## H6. The base visit','## 1. The visit')
c1=rd('rules/camp-act-1.md').split('\n',1)[1].strip(); c3=rd('rules/camp-act-3.md').split('\n',1)[1].strip()
H7=seg('## H7. Missions with no map yet','## Appendix A').replace('## H7. Missions with no map yet','## 4. Missions with no map yet')
out('stage-base.md',"# Lantern Table: the base between missions\n\n**When this page is used:** in an existing game, from \"Lantern Ready\" until the mission's opening has been told. With it you have the campaign page and the table for the difficulty.\n\n"+fix(H6)+"\n\n## 2. The campfire in Act 1 (steps 1.1 to 1.3)\n\n"+demote(c1,1)+"\n\n## 3. The camp in Act 3 (steps 3.1 to 3.3)\n\n"+demote(c3,1)+'\n\n'+fix(H7))
