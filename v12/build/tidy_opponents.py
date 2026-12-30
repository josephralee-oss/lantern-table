# Turns a map's old one-table Opponent numbers into the two tables every new map uses:
# who and how they attack; numbers by hero level. No number changes. Usage: tidy_opponents.py <map.md> ...
import re, sys
HEAD = '| Opponent | Token | Attack | Move | Armour class | Hit points | To hit | Damage | Attacks a turn | Saves |'
for f in sys.argv[1:]:
    t = open(f, encoding='utf8').read()
    if HEAD not in t: print(f, 'no old table'); continue
    m = re.search(r'Hero levels? (\d)', t.split('\n')[2]) or re.search(r'[Hh]ero level (\d)', t.split('\n')[2])
    lvl = m.group(1)
    a = t.index(HEAD); b = t.index('\n\n', a)
    rows = [[c.strip() for c in r.strip().strip('|').split('|')] for r in t[a:b].split('\n')[2:]]
    moves = {r[3] for r in rows}
    plain = moves == {'6 squares'}
    one = ['| Opponent | Token | Attack |' + ('' if plain else ' Move |') + ' Attacks a turn |', '|---|---|---|' + ('' if plain else '---|') + '---|']
    two = ['| Opponent | Hero level | Armour class | Hit points | To hit | Damage | Saves |', '|---|---|---|---|---|---|---|']
    for r in rows:
        one.append('| ' + ' | '.join([r[0], r[1], r[2]] + ([] if plain else [r[3]]) + [r[8]]) + ' |')
        two.append('| ' + ' | '.join([r[0], lvl, r[4], r[5], r[6], r[7], r[9]]) + ' |')
    t = t[:a] + '\n'.join(one) + '\n\n' + '\n'.join(two) + t[b:]
    if plain:
        t = re.sub(r'(## Opponent numbers\n\n[^\n]*?)(\n)', lambda m: m.group(1).rstrip() + ' Every opponent moves 6 squares.' + m.group(2), t, count=1)
    open(f, 'w', encoding='utf8').write(t); print(f, 'done', 'plain moves' if plain else 'Move column kept')
