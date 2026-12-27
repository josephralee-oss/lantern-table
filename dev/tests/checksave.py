# Independent check of a standard test save: rules (worn space, magic items, carry limit, card copies, blank numbers),
# recomputed HP and AC, and the kit against loadout.py for the step.
import re, sys
sys.path.insert(0, '/home/claude/lt-level1/dev/sim')
import loadout as LO
p, step = sys.argv[1], sys.argv[2]; S = open(p).read()
heroes = re.split(r'\n(?=(?:Hilda|Pip|Tamsin|Sereth) \w+ \()', S.split('\nHEROES\n')[1].split('\nParty story items')[0])
heroes = [h for h in heroes if h.strip()]
SHEET = {'Hilda': dict(hp=12, lv=8, dex=1, carry=13), 'Pip': dict(hp=10, lv=7, dex=1, carry=11), 'Tamsin': dict(hp=12, lv=8, dex=3, carry=11), 'Sereth': dict(hp=7, lv=5, dex=2, carry=9)}
CON = {'Hilda': 15, 'Pip': 14, 'Tamsin': 14, 'Sereth': 13}
ok = True
def bad(m):
    global ok; ok = False; print('  PROBLEM:', m)
_hb = re.search(r'held now: ([\d, ]+);', S); held_blanks = set(int(x) for x in _hb.group(1).split(', ')) if _hb else None
seen_blanks = set(); n14 = 0; rows = []
for H in heroes:
    nm = H.split()[0]; sh = SHEET[nm]; L = int(re.search(r' - level (\d)', H).group(1))
    hp, mx, ac = map(int, re.search(r'HP (\d+) / max (\d+) \| AC (\d+)', H).groups()); carry = int(re.search(r'Carry limit (\d+)', H).group(1))
    eq = re.search(r'  Equipment: (.*)', H).group(1); items = [x.strip() for x in eq.split(';')]
    blanks = re.search(r'  Blank cards: (.*)', H).group(1)
    bl = {} if blanks.strip() == 'none' else {int(b.split()[0]): b for b in blanks.split(' | ')}
    worn = [i for i in items if '(worn)' in i]; carried = [i for i in items if '(carried)' in i]
    if len(worn) > 1: bad(f'{nm}: {len(worn)} worn cards: {worn}')
    ncar = sum(int(m.group(1)) if (m := re.search(r' x(\d+) \(carried\)', i)) else 1 for i in carried)
    if ncar > carry: bad(f'{nm}: {ncar} carried over limit {carry}')
    if carry != sh['carry'] + (1 if L >= 2 else 0) + (1 if L >= 4 else 0): bad(f'{nm}: carry limit {carry} at level {L}')
    for i in items:
        m = re.match(r'14 Healing potion(?: x(\d+))?', i)
        if m: n14 += int(m.group(1) or 1)
        num = int(i.split()[0])
        if num >= 40:
            seen_blanks.add(num)
            if num not in bl: bad(f'{nm}: card {num} has no Blank cards entry')
    for b in bl:
        if not any(i.startswith(f'{b} ') for i in items): bad(f'{nm}: blank card {b} described but not held')
    magic = [i for i in items if (int(i.split()[0]) in bl and 'magic' in bl[int(i.split()[0])].lower()) or 'magic' in i.lower()]
    inuse = [i for i in magic if '(carried)' not in i]
    if len(inuse) > 3: bad(f'{nm}: {len(inuse)} magic items in use')
    # HP: sheet + 2 levels + Tough (3 + 1 a level beyond 1) + Hardy 4, + Amulet if worn ((19 - CON) // 2 a level... modifier change x level)
    exp = sh['hp'] + (L - 1) * sh['lv'] + ((3 + L - 1) if 'Tough' in H.split('Traits:')[1].split('Abilities:')[0] else 0) + (4 if 'Hardy. Always on' in H else 0)
    if any('Amulet of Health (worn)' in i for i in items): exp += ((19 - 10) // 2 - (CON[nm] - 10) // 2) * L
    if (hp, mx) != (exp, exp): bad(f'{nm}: HP {hp}/{mx}, recomputed {exp}')
    # AC from equipped cards
    arm = next(i for i in items if '(armour)' in i) if any('(armour)' in i for i in items) else ''
    if 'Chain mail' in arm: a = 16
    elif 'Scale mail' in arm: a = 14 + min(2, sh['dex'])
    elif 'studded' in arm.lower(): a = 12 + sh['dex'] + (1 if 'Plus 1' in arm else 0)
    else: a = 10 + sh['dex'] + (1 if any('16 Robes' in i and '(worn)' in i and 'Plus 1 armour' in i for i in items) else 0)
    if any('(off hand)' in i and ('Shield' in i or 'shield' in i) for i in items): a += 2 + (1 if any('Plus 1 shield (off hand)' in i for i in items) else 0)
    if any('Ring of Protection (worn)' in i for i in items): a += 1
    if a != ac: bad(f'{nm}: AC {ac}, recomputed {a}')
    rows.append((nm, hp, ac, worn[0] if worn else 'none', ncar, carry))
if n14 > 8: bad(f'{n14} card 14 potions held; only 8 printed')
if held_blanks is not None and seen_blanks != held_blanks: bad(f'blank cards held {sorted(seen_blanks)} vs the held-now list {sorted(held_blanks)}')
# kit against loadout.py
lv, items, pots = LO.LOAD[step]
want = {'mw_hammer': ('Hilda', 'Warhammer, written on it: plus 1 to hit'), 'shield1': ('Hilda', 'Plus 1 shield (off hand)'), 'ring_h': ('Hilda', 'Ring of Protection'),
        'amulet': (None, 'Amulet of Health'), 'amulet_s': ('Sereth', '64 Amulet of Health (worn)'), 'focus_t': ('Tamsin', 'Spell focus plus 1 (worn)'), 'studded': ('Tamsin', '43 Studded leather (armour)'), 'holy': ('Pip', 'Sacred Flame plus 1 damage, range 18'), 'focus_p': (None, 'Spell focus plus 1'),
        'barbed': ('Tamsin', 'Barbed arrows. Plus 1 damage'), 'bow1': ('Tamsin', 'Plus 1 to hit and damage, magic'), 'studded1': ('Tamsin', 'Plus 1 studded leather (armour)'),
        'wand': ('Sereth', 'Fire Bolt plus 1 damage'), 'robes': ('Sereth', 'Plus 1 armour. Value 20 (worn)'), 'wandmm': ('Sereth', 'Wand of magic missiles, Charges: 3')}
where = {}
for it in items:
    who, txt = want[it]; holders = [H.split()[0] for H in heroes if txt in H.split('  Blank cards')[0]]
    if not holders: bad(f'loadout item {it} ({txt}) not in the save')
    where[it] = holders
P = dict(zip(('Hilda', 'Pip', 'Tamsin', 'Sereth'), pots))
for H in heroes:
    nm = H.split()[0]; eq = re.search(r'  Equipment: (.*)', H).group(1)
    have = sum(int(m.group(1) or 1) for m in re.finditer(r'14 Healing potion(?: x(\d+))? \(carried\)', eq)) + len(re.findall(r'\d+ Healing potion \(carried\)', eq)) - len(re.findall(r'\b14 Healing potion \(carried\)', eq))
    if have != P[nm]: bad(f'{nm}: {have} healing potions, loadout {P[nm]}')
print(p.split('/')[-1], 'step', step, '|', 'OK' if ok else 'PROBLEMS')
for r in rows: print('  %-7s HP %d  AC %d  worn: %s  carried %d of %d' % r)
print('  loadout items held by:', {k: v for k, v in where.items()})
