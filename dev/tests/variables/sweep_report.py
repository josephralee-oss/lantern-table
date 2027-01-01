"""Read the sweep: each effect's figure (hit points lost against the same fight with nothing changed) and how it spreads across fights. python3 sweep_report.py"""
import json, glob, collections, statistics as st
R = [json.loads(l) for f in sorted(glob.glob(__import__('sys').argv[1] if len(__import__('sys').argv) > 1 else 'sweep-[0-9]of*.jsonl')) for l in open(f)]
R = [r for r in R if 'skipped' not in r]; K = lambda r: (r['map'], r['rating'], r['fight'])
base = {K(r): r for r in R if r['case'] == 'as printed'}; six = {K(r): r for r in R if r['case'] == 'six foes'}
sixflat = {}; by = collections.defaultdict(dict)
for r in R: by[K(r)][r['case']] = r
def ratio(r, ref): return r['hp'] / ref['hp'] if ref and ref['hp'] > 0 else None
def line(name, vals, extra=''):
    vals = sorted(v for v in vals if v is not None)
    if not vals: return
    q = lambda p: vals[min(len(vals) - 1, int(p * len(vals)))]
    print(f"| {name} | {len(vals)} | {st.median(vals):.2f} | {q(0.1):.2f} to {q(0.9):.2f} | {vals[0]:.2f} to {vals[-1]:.2f} |{extra}")
print(len(R), 'cells,', len(base), 'fights (map, rating, fight)')
for role in ('main', 'climax', 'optional'):
    print(f"\n{role}: against the same fight unchanged\n| Effect | Fights | Middle | 8 in 10 fights | Range |\n|---|---|---|---|---|")
    cases = collections.defaultdict(list)
    for k, cs in by.items():
        if cs['as printed']['role'] != role: continue
        for c, r in cs.items():
            if c != 'as printed' and not c.startswith('six foes,'): cases[c].append(ratio(r, cs['as printed']))
    for c in sorted(cases, key=lambda c: st.median([v for v in cases[c] if v])): line(c, cases[c])
print("\nsix foes: against the same six foes on the printed tile, all at once\n| Setting | Fights | Middle | 8 in 10 | Range |\n|---|---|---|---|---|")
pairs = [('three at a time', 'six foes, three at a time', 'six foes'), ('two at a time', 'six foes, two at a time', 'six foes'), ('tile flat (the map\'s own kinds)', 'six foes, tile flat', 'six foes'),
         ('all hand to hand: tile flat against printed', 'six foes, all hand to hand, tile flat', 'six foes, all hand to hand'), ('every second follower shoots: tile flat against printed', 'six foes, every second follower shoots, tile flat', 'six foes, every second follower shoots (range 8)'),
         ('all followers shoot: tile flat against printed', 'six foes, all followers shoot, tile flat', 'six foes, all followers shoot (range 8)'),
         ('every second shoots against all hand to hand (printed tile)', 'six foes, every second follower shoots (range 8)', 'six foes, all hand to hand'), ('all shoot against all hand to hand (printed tile)', 'six foes, all followers shoot (range 8)', 'six foes, all hand to hand')]
for name, a, b in pairs: line(name, [ratio(cs[a], cs[b]) for cs in by.values() if a in cs and b in cs])
print('\nwhere the tile matters most (six foes, flat against printed), by kind of foe')
rows = []
for k, cs in by.items():
    if any(c not in cs for c in ('six foes, all hand to hand', 'six foes, all hand to hand, tile flat', 'six foes, every second follower shoots, tile flat', 'six foes, every second follower shoots (range 8)', 'six foes, all followers shoot, tile flat', 'six foes, all followers shoot (range 8)')): continue
    b = cs['as printed']; rows.append((k, b['slow'], b['raised_or_climb'], b['blocked'], b['nearest_foe'], b['squares'], ratio(cs['six foes, all hand to hand, tile flat'], cs['six foes, all hand to hand']), ratio(cs['six foes, every second follower shoots, tile flat'], cs['six foes, every second follower shoots (range 8)']), ratio(cs['six foes, all followers shoot, tile flat'], cs['six foes, all followers shoot (range 8)']), ratio(cs['six foes, all followers shoot (range 8)'], cs['six foes, all hand to hand'])))
print('| Fight | Slow | Raised | Nearest foe | Flat/printed: hand to hand | half shoot | all shoot | All shoot / hand to hand |\n|---|---|---|---|---|---|---|---|')
for k, sl, ra, bl, nf, sq, a, b, c, d in sorted(rows, key=lambda x: -abs((x[8] or 1) - 1) - abs((x[6] or 1) - 1))[:14]: print(f"| {k[0]} {k[1]} F{k[2]} | {sl} | {ra} | {nf} | {a:.2f} | {b:.2f} | {c:.2f} | {d:.2f} |")
# does slow ground / distance explain it
import math
def corr(xs, ys):
    n = len(xs); mx, my = sum(xs) / n, sum(ys) / n; sx = math.sqrt(sum((x - mx) ** 2 for x in xs)); sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy) if sx and sy else 0
print('\nlinks across fights (six foes): slow squares with flat/printed hand to hand %.2f, with all shoot %.2f; nearest foe with all-shoot / hand-to-hand %.2f; raised squares with flat/printed all shoot %.2f' % (
    corr([r[1] for r in rows], [r[6] for r in rows]), corr([r[1] for r in rows], [r[8] for r in rows]), corr([r[4] for r in rows], [r[9] for r in rows]), corr([r[2] for r in rows], [r[8] for r in rows])))
print('\nchoke as arrivals: "six foes, three at a time" / "six foes" against "followers come in round 2" / "as printed"')
print('by rating, main fights, first strike / first spell / ambush / two more foes:')
for rt in sorted({k[1] for k in by}):
    v = lambda c: st.median([ratio(cs[c], cs['as printed']) for k, cs in by.items() if k[1] == rt and cs['as printed']['role'] != 'optional' and c in cs])
    print(' ', rt, ' '.join(f"{c}: {v(c):.2f}" for c in ('first spell', 'first strike', 'ambush by the foes', 'two more foes in round 3', 'followers come in round 2', 'goal one move away, by round 3', 'no traps')))
