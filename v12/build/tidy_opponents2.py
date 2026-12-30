# Second pass on Opponent numbers: handles the old table with no Move column, fills "As a ..." rows with the
# numbers they point to, and keeps tags (Ranged, Pack hunter, fight numbers) in the first table only.
import re, sys
H1 = '| Opponent | Token | Attack | Armour class | Hit points | To hit | Damage | Attacks a turn | Saves |'
H2 = '| Opponent | Hero level | Armour class | Hit points | To hit | Damage | Saves |'
def cells(r): return [c.strip() for c in r.strip().strip('|').split('|')]
def short(n): return re.sub(r'\s*\(F\d\)|\.\s*\*\*[^*]+\*\*|\s*\([^)]*placed[^)]*\)|\s*\(the second[^)]*\)', '', n).strip()
for f in sys.argv[1:]:
    t = open(f, encoding='utf8').read()
    lvl = (re.search(r'[Hh]ero levels? (\d)', t.split('\n')[2])).group(1)
    if H1 in t:
        a = t.index(H1); b = t.index('\n\n', a)
        rows = [cells(r) for r in t[a:b].split('\n')[2:]]
        one = ['| Opponent | Token | Attack | Attacks a turn |', '|---|---|---|---|']; two = [H2, '|---|---|---|---|---|---|---|']
        for r in rows:
            r += [''] * (9 - len(r))
            one.append('| ' + ' | '.join([r[0], r[1], r[2], r[7]]) + ' |'); two.append('| ' + ' | '.join([r[0], lvl, r[3], r[4], r[5], r[6], r[8]]) + ' |')
        t = t[:a] + '\n'.join(one) + '\n\n' + '\n'.join(two) + t[b:]
    a = t.index(H2); b = t.index('\n\n', a); rows = [cells(r) for r in t[a:b].split('\n')[2:]]
    base = rows[0]
    out = [H2, '|---|---|---|---|---|---|---|']
    for r in rows:
        r += [''] * (7 - len(r))
        if r[2].startswith('As a'): r = [r[0], r[1]] + base[2:]
        out.append('| ' + ' | '.join([short(r[0])] + r[1:]) + ' |')
    t = t[:a] + '\n'.join(out) + t[b:]
    # first table: an empty Attacks a turn cell is one attack
    a = t.index('| Opponent | Token | Attack |'); b = t.index('\n\n', a)
    t = t[:a] + re.sub(r'\|\s*\|$', '| one attack |', t[a:b], flags=re.M) + t[b:]
    open(f, 'w', encoding='utf8').write(t); print(f, 'ok')
