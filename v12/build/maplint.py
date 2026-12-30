#!/usr/bin/env python3
"""maplint: refuses a map file that breaks the v12 layout.

    python3 -I v12/build/maplint.py v12/maps/<map>.md [more maps...]

Exit code 1 if any map has an ERROR. Warnings do not fail a map but should be read.
What it checks is listed in v12/author/map-guide.md, section "The checker". It reads the tiles and
token counts from v12/kit-10.md, so it never needs changing when the kit page changes.
"""
import re, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
V12 = os.path.dirname(HERE)
KIT = open(os.path.join(V12, 'kit-10.md'), encoding='utf8').read()

# ---- the kit: faces, which tile each is on, furnishing counts ----
FACES, TILE = {}, {}
for m in re.finditer(r'\*\*([A-Z][a-z]+)\*\* \(tile (\d+),[^\n]*\n```\n((?:.{5}\n){5})```', KIT):
    FACES[m.group(1)] = m.group(3).split('\n')[:5]; TILE[m.group(1)] = int(m.group(2))
assert len(FACES) == 24, 'kit page: expected 24 faces, found %d' % len(FACES)
FURN = {}
sec = KIT[KIT.index('**Furnishings:**'):KIT.index('**Story tokens:**')]
for m in re.finditer(r'^\| ([A-Z][A-Za-z ]+?) \| (\d+) \|', sec, re.M): FURN[m.group(1)] = int(m.group(2))
BLOCKED = set('#PBFsHo')          # squares nothing can stand on
LINKS = {'Stairs 1', 'Stairs 2', 'Ladder 1', 'Ladder 2', 'Trapdoor 1', 'Trapdoor 2', 'Shaft 1'}
AREA_ROWS = {'Trap', 'Way on', 'To find', 'Nothing', 'People', 'Furnishings', 'Hazard'}
PART1 = ['Synopsis', 'Hook', 'Start (for the setup sheet)', 'Mission information (for sale before the mission)', 'App']
PART2 = ['Opponent', 'Opponent numbers', 'Fights', 'Party rating', 'Clock', 'Areas']
APP = ['Title', 'Type', 'Audience', 'Style', 'Length', 'In a few words', 'Description', 'Reward']
FACE_RE = '|'.join(FACES)
SQ = re.compile(r'\b(%s) ([A-E][1-5])((?:(?:, | and | to |, and )[A-E][1-5])*)' % FACE_RE)

def squares(text):
    """Every 'Face X#' in text, with lists ('Hawk B3, E5 and D3') and ranges ('Raven A4 to C4') opened out."""
    out = []
    for m in SQ.finditer(text):
        face, first, rest = m.group(1), m.group(2), m.group(3)
        cells = [first]; parts = re.split(r'(, and |, | and | to )', rest)
        for i in range(1, len(parts) - 1, 2):
            sep, c = parts[i], parts[i + 1]
            if sep == ' to ':
                a = cells[-1]
                if a[0] == c[0]: cells += [a[0] + str(n) for n in range(int(a[1]) + 1, int(c[1]) + 1)]
                elif a[1] == c[1]: cells += [chr(x) + a[1] for x in range(ord(a[0]) + 1, ord(c[0]) + 1)]
                else:  # a block, such as B4 to C5
                    cells += [chr(x) + str(n) for x in range(ord(a[0]), ord(c[0]) + 1) for n in range(int(a[1]), int(c[1]) + 1) if chr(x) + str(n) != a]
            else: cells.append(c)
        out += [(face, c) for c in cells]
    return out
def char(face, cell): return FACES[face][int(cell[1]) - 1]['ABCDE'.index(cell[0])]
def section(text, head, level='## '):
    m = re.search(r'^%s%s[^\n]*\n' % (re.escape(level), re.escape(head)), text, re.M)
    if not m: return None
    n = re.search(r'^(#{1,%d}) ' % len(level.strip()), text[m.end():], re.M)
    return text[m.end():m.end() + n.start()] if n else text[m.end():]

def lint(path):
    E, W = [], []
    t = open(path, encoding='utf8').read(); slug = os.path.basename(path)[:-3]
    # 1. the four parts
    parts = [m.start() for m in re.finditer(r'^# PART [1-4]: ', t, re.M)]
    heads = re.findall(r'^# (PART [1-4]: [^\n]*)', t, re.M)
    if heads != ['PART 1: BEFORE PLAY', 'PART 2: IN PLAY', 'PART 3: THE ENDING', 'PART 4: AUTHOR NOTES']:
        E.append('the four PART headings must be exactly: PART 1: BEFORE PLAY, PART 2: IN PLAY, PART 3: THE ENDING, PART 4: AUTHOR NOTES (found %s)' % heads); return E, W
    head, p1, p2, p3, p4 = t[:parts[0]], t[parts[0]:parts[1]], t[parts[1]:parts[2]], t[parts[2]:parts[3]], t[parts[3]:]
    if '`%s`' % slug not in head: E.append('the header line must name the map file as `%s`' % slug)
    if '**How this file is used.**' not in head: E.append('missing the "How this file is used." line before Part 1')
    hl = re.search(r'Hero levels? (\d)(?: (?:to|and) (\d))?', head); hero_level = int(hl.group(2) or hl.group(1)) if hl else None
    if not hero_level: E.append('the header line must say "Hero level N" (or "Hero levels N to M")')
    # 2. Part 1
    h1 = re.findall(r'^## ([^\n]+)', p1, re.M)
    if h1 != PART1: E.append('Part 1 sections must be, in order: %s (found %s)' % (PART1, h1))
    mi = section(p1, 'Mission information') or ''
    if len(re.findall(r'^\d\. \*\*', mi, re.M)) != 4: E.append('Mission information needs exactly 4 numbered lines: the opponent, the challenge, a hint, the rarest find')
    if '`stage-base.md`, Trade' not in mi: E.append('Mission information must open with the pointer (`stage-base.md`, Trade)')
    app = section(p1, 'App') or ''
    got = re.findall(r'^- \*\*([^:*]+):\*\*', app, re.M)
    if got != APP: E.append('App block fields must be, in order: %s (found %s)' % (APP, got))
    # 3. Part 2
    h2 = re.findall(r'^## ([^\n]+)', p2, re.M)
    pos = [h2.index(x) if x in h2 else -1 for x in PART2]
    if -1 in pos or pos != sorted(pos): E.append('Part 2 must have these sections in this order (others may follow Areas): %s (found %s)' % (PART2, h2))
    on = section(p2, 'Opponent numbers') or ''
    two = re.search(r'^\| Opponent \| Token \| Attack \|(?: Move \|)? Attacks a turn \|', on, re.M) and '| Opponent | Hero level | Armour class | Hit points | To hit | Damage | Saves |' in on
    one = re.search(r'^\| Opponent \| Token \| Attack \|[^\n]*Armour class \| Hit points \| To hit \| Damage \| Attacks a turn \| Saves \|', on, re.M)
    if not two and not one: E.append('Opponent numbers needs two tables: | Opponent | Token | Attack | Attacks a turn | and | Opponent | Hero level | Armour class | Hit points | To hit | Damage | Saves |')
    elif one and not two: E.append('Opponent numbers is in the old one-table form: use the two tables (who and how they attack; numbers by hero level)')
    if '**Nature lines**' not in on or '| Who | Nature |' not in on: E.append('Opponent numbers must end with **Nature lines** and a | Who | Nature | table')
    fights = re.findall(r'^### (F\d+)\. ([^\n(]+)', section(p2, 'Fights') or '', re.M)
    if not fights: E.append('Fights: no "### F1. Title" entries')
    fsec = section(p2, 'Fights') or ''
    for fid, title in fights:
        body = section(fsec, fid + '.', '### ') or ''
        if '**Where and when:**' not in body: E.append('%s: missing **Where and when:**' % fid)
        if not re.search(r'^\| Token \| Square \|', body, re.M): E.append('%s: missing the | Token | Square | table' % fid)
        tab = re.search(r'^\| Token \| Square \|\n\|[-|]+\|\n((?:\|[^\n]*\n)+)', body, re.M)
        if tab:
            seen = {}
            for face, cell in squares('\n'.join(l for l in tab.group(1).split('\n') if not l.startswith('| Which'))):
                if char(face, cell) in BLOCKED: E.append('%s: token or hero placed on %s %s, which is Blocked on the printed tile (%s)' % (fid, face, cell, char(face, cell)))
                seen[(face, cell)] = seen.get((face, cell), 0) + 1
            for k, n in seen.items():
                if n > 1: W.append('%s: %s %s is named %d times in the token table (two tokens on one square?)' % (fid, k[0], k[1], n))
    pr = section(p2, 'Party rating') or ''
    pages = re.findall(r'`(maps/[a-z0-9-]+-rating-\d-\d\.md)`', pr)
    if not pages: E.append('Party rating: names no rating page')
    if 'Expected loot' not in pr: E.append('Party rating: missing the **Expected loot** line')
    for pg in pages:
        fp = os.path.join(V12, pg)
        if not pg.startswith('maps/' + slug + '-rating-'): E.append('rating page %s does not carry this map\'s name' % pg)
        if not os.path.exists(fp): E.append('rating page %s does not exist' % pg); continue
        r = open(fp, encoding='utf8').read(); rf = re.findall(r'^## (F\d+)\. ([^\n]+)', r, re.M)
        if [a for a, _ in rf] != [a for a, _ in fights]: E.append('%s: its fights %s do not match the map\'s %s' % (pg, [a for a, _ in rf], [a for a, _ in fights]))
        for (a, rt), (b, mt) in zip(rf, fights):
            if rt.strip().lower() != mt.strip().lower(): W.append('%s: %s is titled "%s" on the page and "%s" in the map' % (pg, a, rt.strip(), mt.strip()))
        for s in r.split('\n## ')[1:]:
            rows = [int(x) for x in re.findall(r'^\| (\d+) \|', s, re.M)]
            if rows != sorted(rows): E.append('%s: ratings do not rise down the table in "%s"' % (pg, s.split('\n')[0]))
    ck = section(p2, 'Clock') or ''
    if not re.search(r'^\| Setting \| [^\n]+\|', ck, re.M) or not all(('| %s |' % s) in ck for s in ('Easy', 'Normal', 'Hard')): E.append('Clock: needs a | Setting | Deadline | table with Easy, Normal and Hard rows')
    if '**The goal is met**' not in ck: W.append('Clock: no "**The goal is met**" line (lantern.md falls back on the Win or Partial exit)')
    if re.search(r'red herring takes', ck): E.append('Clock: do not give a time for an empty search (every search is ten minutes, lantern.md, Time)')
    ar = section(p2, 'Areas') or ''
    areas = re.findall(r'^### (A\d+)\. ([^\n(]+)\(([^)]*)\)', ar, re.M)
    if not areas: E.append('Areas: no "### A1. Name (Tiles; Level)" entries')
    used = []
    for aid, name, faces_s in areas:
        body = section(ar, aid + '.', '### ') or ''
        fs = [f for f in re.findall(r'[A-Z][a-z]+', faces_s.split(';')[0]) if f in FACES]
        if not fs: E.append('%s: the heading must name its tiles, as "(Hawk, Seal; Upper 1)"' % aid)
        if len(fs) > 3: E.append('%s: at most three faces an area' % aid)
        used += fs
        if '**Lay:**' not in body: E.append('%s: missing **Lay:**' % aid)
        rows = re.findall(r'^\| ([A-Z][A-Za-z ]*?)(?: \((\d+)\))? \| ', body, re.M)
        labels = [r for r in rows if r[0] in AREA_ROWS]
        bad = [r[0] for r in rows if r[0] not in AREA_ROWS and r[0] not in ('Way', 'Sneak', 'Lure', 'Fight', 'Token', 'Special rule', 'When', 'Part', 'Case', 'Thing', 'Setting', 'Link', 'Result')]
        traps = [r for r in labels if r[0] == 'Trap']
        if not traps: E.append('%s: every area needs at least one Trap row' % aid)
        elif traps[0][1] == '0' and len(traps) == 1: W.append('%s: no trap ("Trap (0) | None"): new maps have at least one in every area' % aid)
        else:
            n = traps[0][1]
            if not n: E.append('%s: the first Trap row must give the count, as "Trap (2)"' % aid)
            elif int(n) != len(traps): E.append('%s: "Trap (%s)" but %d Trap rows' % (aid, n, len(traps)))
            if hero_level and len(traps) > hero_level: E.append('%s: %d traps is more than the hero level (%d)' % (aid, len(traps), hero_level))
        ways = sum(1 for r in labels if r[0] == 'Way on')
        if ways < 1: E.append('%s: every area needs a Way on row' % aid)
        elif ways < 2: W.append('%s: only one Way on row (the kit page asks for two ways on where the story allows)' % aid)
        if not any(r[0] == 'To find' for r in labels): W.append('%s: no To find row' % aid)
        for face, cell in squares(body):
            if face not in fs and not re.search(r'%s %s' % (face, cell), ''.join(l for l in body.split('\n') if 'Way on' in l or 'Lay:' in l or 'join' in l or 'Ladder' in l or 'Stairs' in l)): W.append('%s: names %s %s, a tile that is not in this area\'s heading' % (aid, face, cell))
        for l in re.findall(r'^\| (?:People|Furnishings) \| ([^\n]*)', body, re.M):
            for face, cell in squares(l):
                if char(face, cell) in BLOCKED: E.append('%s: a person or furnishing on %s %s, which is Blocked on the printed tile' % (aid, face, cell))
    hero_sq = set(squares('\n'.join(x for x in (section(p1, 'Start') or '').split('\n') if 'Player' in x)))
    for x in re.findall(r'^\| Players? [^\n]*', fsec, re.M): hero_sq |= set(squares(x))
    for x in re.findall(r'^\| Trap[^\n]*', ar, re.M):
        for face, cell in squares(x):
            if (face, cell) in hero_sq: E.append('a trap is on %s %s, where a hero starts the mission or a fight' % (face, cell))
    # 4. tiles: each face once, never two faces of one tile
    uniq = list(dict.fromkeys(used)); tiles = [TILE[f] for f in uniq]
    for tno in set(tiles):
        fs = [f for f in uniq if TILE[f] == tno]
        if len(fs) > 1: E.append('%s are the two faces of tile %d: they can never both be in play' % (' and '.join(fs), tno))
    dup = [f for f in set(used) if used.count(f) > 1]
    if dup: W.append('face used in more than one area: %s' % ', '.join(dup))
    # 5. every square named anywhere in Parts 1 to 3 exists (the regex only matches real faces and A-E, 1-5); heroes at the start not Blocked
    st = section(p1, 'Start') or ''
    for face, cell in squares(st):
        if char(face, cell) in BLOCKED: E.append('Start: %s %s is Blocked on the printed tile' % (face, cell))
    if len(re.findall(r'Player \d on ', st)) != 4: E.append('Start: must place Player 1, 2, 3 and 4, each "Player N on Tile X0"')
    for m in re.finditer(r'\b([A-Z][a-z]+) ([A-Z]\d)\b', p1 + p2 + p3):
        if m.group(1) in FACES and not re.match(r'[A-E][1-5]$', m.group(2)): E.append('no such square: %s %s' % (m.group(1), m.group(2)))
    # 6. tokens within the kit
    furn = {}
    for l in re.findall(r'(?:Furnishings:\*\*|\| Furnishings \|) ([^\n]*)', p1 + p2):
        for name in FURN:
            furn[name] = furn.get(name, 0) + len(re.findall(r'\b%s\b on ' % name, l)) + sum(int(x) for x in re.findall(r'\b(\d) %ss?\b' % name, l))
    for name, n in furn.items():
        if n > FURN[name]: E.append('%d %s tokens placed, the kit has %d' % (n, name, FURN[name]))
    for lk in set(re.findall(r'\b((?:Stairs|Ladder|Trapdoor|Shaft) \d)\b', p2)):
        if lk not in LINKS: E.append('%s is not a link token in the kit' % lk)
    ms = [int(x) for x in re.findall(r'\bM(\d+)\b', p1 + p2)]
    if ms and max(ms) > 14: E.append('monster token M%d: the kit has M1 to M14' % max(ms))
    levels = set(re.findall(r';\s*(Ground|Cellar|Deep|Upper 1|Upper 2)\)', ar))
    if len(levels) > 1 and '## Links between levels' not in p2: E.append('more than one level but no "## Links between levels" table')
    # 7. Part 3 and Part 4
    ex = section(p3, 'Exits and rewards') or ''
    if not re.search(r'^\| Exit \| What happens \| Reward \|', ex, re.M) or not all(('| %s |' % s) in ex for s in ('Win', 'Partial', 'Lose')): E.append('Part 3: needs | Exit | What happens | Reward | with Win, Partial and Lose rows')
    if 'Example win speech' not in ex: W.append('Part 3: no example win speech')
    if 'Lantern never reads or uses this part' not in p4[:400]: E.append('Part 4 must open with "Lantern never reads or uses this part"')
    pl = re.findall(r'Expected loot\*\*[^:]*: (\d+) for 4 heroes and (\d+) for 3', t)
    if len(set(pl)) > 1: E.append('Expected loot is given with different numbers in different places: %s' % sorted(set(pl)))
    # 8. writing rules, in the parts Lantern reads
    play = head + p1 + p2 + p3
    if '\u2014' in t: E.append('em dash found: use a full stop, comma or colon')
    for m in re.finditer(r'[^\n]*\blevel\b[^\n]*', play):
        l = m.group(0)
        if re.search(r'(?<![Hh]ero )(?<!\bthe )\blevel\b(?! card| \d (?:spell|slot)|s\b)', re.sub(r'(Ground|Cellar|Deep|Upper \d) level', '', l)) and not re.search(r'[Hh]ero level|level card|heroes\' level', l):
            W.append('bare "level": say hero level or campaign step: "%s"' % l.strip()[:90])
    if re.search(r'\bmelee\b', play): W.append('"melee": v12 says "hand to hand"')
    # 9. departures an author has recorded on purpose: Part 4, "## Kept as it is", | What the checker says | Why it stays |
    kept = [k.strip().lower() for k in re.findall(r'^\| ([^|\n]+) \|[^\n]*\|$', section(p4, 'Kept as it is') or '', re.M) if not k.startswith(('What', '---'))]
    for e in list(E):
        if any(e.lower().startswith(k) for k in kept): E.remove(e); W.append('kept on purpose (Part 4): ' + e)
    return E, W

if __name__ == '__main__':
    bad = 0
    for p in sys.argv[1:]:
        E, W = lint(p)
        print('%s: %s' % (os.path.basename(p), 'FAIL' if E else 'ok') + (' (%d errors, %d warnings)' % (len(E), len(W)) if E or W else ''))
        for e in E: print('  ERROR  ' + e)
        for w in W: print('  warn   ' + w)
        bad += bool(E)
    sys.exit(1 if bad else 0)
