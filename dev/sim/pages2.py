import os
import json, importlib, os, sys
from multiprocessing import Pool
import mapsim as M, plainmap as P, calib as C, pages as PG, resize as RS
cal = json.load(open('cal2.json'))
TITLE = {'stargazer': ("The Stargazer's Tower", 'stargazers-tower'), 'circus': ('The Hollow Moon Circus', 'hollow-moon-circus'), 'crowfoot': ('The Wake at Crowfoot Inn', 'wake-at-crowfoot'), 'pirates': ('Pirates of the Duck Pond', 'pirates-of-the-duck-pond'), 'cake': ('The Runaway Wedding Cake', 'runaway-wedding-cake'), 'goblin': ('Goblin Market', 'goblin-market'), 'dragon': ("The Dragon's Tax Bill", 'dragons-tax-bill'), 'thornwick': ('Ashes at Thornwick Mill', 'thornwick-mill'),
         'pantrymap': ("The Giant's Pantry", 'giants-pantry'), 'library': ('The Library of Lost Things', 'library-lost-things'),
         'mine': ("The Mole King's Mine", 'mole-kings-mine'), 'mapshop': ('The Talking Map Shop', 'talking-map-shop'), 'valley': ('The Valley Road', 'valley-road'), 'ridge': ('The Ridge', 'the-ridge'), 'dragon_mixed': ("The Dragon's Tax Bill", 'dragons-tax-bill-mixed'), 'pantry_mixed': ("The Giant's Pantry", 'giants-pantry-mixed'), 'library_mixed': ('The Library of Lost Things', 'library-lost-things-mixed'), 'clockwork': ('The Clockwork Informant', 'clockwork-informant')}
def key(mod, level): return f"{mod}@{level}"
def curve(args):
    mod, level, h = args; MAP = importlib.import_module(mod).MAP; c = cal[key(mod, level)][str(h)]
    out = []
    for x in range(350, 2201, 25):
        rows = RS.sim(MAP, c, level, h, x, 'Normal', int(os.environ.get('CURVE_N', 1500)), int(os.environ.get('CURVE_SEED', 11))); out.append((x, sum(r['capped'] for r in rows) / len(rows)))
    return mod, level, h, out
def inv_snap(xs, fit, d):
    """Inverse of the drops curve. Where the curve jumps (a follower added), snap to whichever side is nearer the target
    instead of landing mid-jump, which puts the row past the jump."""
    if d <= fit[0]: return xs[0]
    for i in range(1, len(xs)):
        if fit[i] >= d and fit[i] > fit[i - 1]:
            if fit[i] - fit[i - 1] > 0.2: return xs[i - 1] if d - fit[i - 1] <= fit[i] - d else xs[i]
            return xs[i - 1] + (d - fit[i - 1]) / (fit[i] - fit[i - 1]) * (xs[i] - xs[i - 1])
    return xs[-1]
def s_of(cur, h):
    if not os.environ.get('PAGEOLD'): return s_of_skip(cur, h)
    xs, fit = PG.monotone([p for p in cur if p[0] >= 500])
    grid = list(range(400, 2101, 100)); vals = [inv_snap(xs, fit, PG.D(r, h)) for r in grid]
    for i in range(1, len(vals)): vals[i] = max(vals[i], vals[i - 1] + 5)
    def f(r):
        if r <= grid[0]: return vals[0] * r / grid[0]
        i = min(len(grid) - 2, (int(r) - grid[0]) // 100); t = (r - grid[i]) / 100
        return vals[i] + (vals[i + 1] - vals[i]) * t
    f.slope = lambda r: max(0.05, (f(r + 100) - f(r - 100)) / 200)
    return f
def s_of_skip(cur, h, tol=0.06):
    """27 Dec: rows never come from a dip. Where the measured curve falls back (a lineup switch that plays easier than its
    price: a follower added at lower hit points, a die swap), those points are skipped; the rest are fitted (pool adjacent
    violators) and a rating that would land in a skipped stretch snaps to whichever edge plays nearer its target.
    PAGEOLD=1 gives back the old fit, which averaged the dips into flat stretches."""
    pts = sorted(p for p in cur if p[0] >= 500); step = min(b[0] - a[0] for a, b in zip(pts, pts[1:]))
    kept = []; top = -1
    for x, d in pts:
        if d >= top - tol: kept.append((x, d)); top = max(top, d)
    xs, fit = PG.monotone(kept)
    gaps = [(xs[i], xs[i + 1], fit[i], fit[i + 1]) for i in range(len(xs) - 1) if xs[i + 1] - xs[i] > step]
    def snap(sv, d):
        for xa, xb, fa, fb in gaps:
            if xa < sv < xb: return xa if d - fa <= fb - d else xb
        return sv
    grid = list(range(400, 2101, 100)); vals = [snap(inv_snap(xs, fit, PG.D(r, h)), PG.D(r, h)) for r in grid]
    for i in range(1, len(vals)): vals[i] = max(vals[i], vals[i - 1] + 5)
    def f(r):
        if r <= grid[0]: return vals[0] * r / grid[0]
        i = min(len(grid) - 2, (int(r) - grid[0]) // 100); t = (r - grid[i]) / 100
        return snap(vals[i] + (vals[i + 1] - vals[i]) * t, PG.D(r, h))
    f.slope = lambda r: max(0.05, (f(r + 100) - f(r - 100)) / 200)
    f.gaps = gaps
    return f
def page(mod, level, h, s):
    MAP = importlib.import_module(mod).MAP; c = cal[key(mod, level)][str(h)]
    G = RS.G3(MAP, c[0], c[1], c[2] or 1.0); name, slug = TITLE[mod]
    out = [f"# {name}: party rating tables, hero level {level}, {h} heroes", "",
           f"For the map file `maps/{slug}.md`, section Party rating. Take the row with the highest rating at or below the rating played, set the fight up exactly as it says, then add extra hit points = (rating played - row rating) / rating per extra hit point, rounded, to the foe named. Everything the row doesn't give comes from the map file.", "",
           "Sized by the fight simulator on this map's own boards and starting squares (17 December 2026, foes may stand over a fallen hero): a rating of 600 should cost about half a hero down a mission, 1000 about one and a half, 1450 about three (three quarters of that with 3 heroes). The optional fight, where there is one, costs about the same as the first fight.", ""]
    for fid in [f for f in ('F1', 'F2', 'F3') if f in MAP]:
        F = MAP[fid]; out += [f"## {fid}. {F.get('title', fid)}", "", "| Rating | The fight | Extra hit points go on | Rating per extra hit point |", "|---|---|---|---|"]
        last_t = None; acc = []
        for i in range(0, 70):
            r = round(450 * 1.03 ** i)
            if r > 2000: break
            parts, extra = C.path_row(G, fid, level, h, s(r)); t = G['text'](parts)
            if t == last_t: continue
            A = G['anchor'](level, G['FIGHTS'][fid]['role'], h)
            base = G['price'](parts, h) / A * 1000; per_s = max(0.5, (G['price'](parts, h, 5) / A * 1000 - base) / 5)
            acc.append([r, t, parts[0][1], per_s]); last_t = t
        for i, (r, t, who, per_s) in enumerate(acc):
            if i + 1 < len(acc): r2 = acc[i + 1][0]; slope = max(0.02, (s(r2) - s(r)) / (r2 - r))
            else: slope = s.slope(r)
            out.append(f"| {r} | {t} | {who} | {round(max(0.5, per_s / slope), 1)} |")
        out.append("")
    return "\n".join(out)
def check(args):
    mod, level, h, cur = args; MAP = importlib.import_module(mod).MAP; c = cal[key(mod, level)][str(h)]; s = s_of(cur, h); res = []
    for r, m in ((600, 'Easy'), (1000, 'Normal'), (1450, 'Hard')):
        rows = RS.sim(MAP, c, level, h, s(r), m, 3000, 23)
        line = f"  {m} {r} (target {PG.D(r, h):.2f}): drops {sum(x['capped'] for x in rows)/len(rows):.2f} (F1 {P.fight_drops(rows,0):.2f}, F2 {P.fight_drops(rows,1):.2f}), lost {sum(x['failed'] for x in rows)/len(rows):.0%}"
        if c[2]:
            r3 = RS.sim(MAP, c, level, h, s(r), m, 3000, 29, fids=('F1', 'F3')); line += f", F3 after F1 {P.fight_drops(r3,1):.2f}"
        res.append(line)
    return mod, level, h, "\n".join(res)
if __name__ == '__main__':
    jobs = [(m, l, h) for m, l in RS.JOBS for h in ((4,) if os.environ.get('ONLY4') else (4, 3))]
    if len(sys.argv) > 2: jobs = [j for j in jobs if j[0] in sys.argv[2:]]
    if 'curves' in sys.argv:
        cur = {}
        with Pool(2) as p:
            for mod, level, h, out in p.imap_unordered(curve, jobs):
                cur.setdefault(key(mod, level), {})[str(h)] = out; print('curve', mod, level, h, flush=True)
        json.dump({**json.load(open('curves2.json')), **cur}, open('curves2.json', 'w'))
    cur = {**json.load(open('curves2.json')), **cur} if 'curves' in sys.argv else json.load(open('curves2.json'))
    os.makedirs('/tmp/newpages', exist_ok=True)
    for mod, level, h in jobs:
        s = s_of(cur[key(mod, level)][str(h)], h)
        open(f"/tmp/newpages/{TITLE[mod][1]}-rating-{level}-{h}.md", 'w').write(page(mod, level, h, s))
    print('pages written', flush=True)
    with Pool(2) as p:
        for mod, level, h, txt in p.imap(check, [(m, l, h, cur[key(m, l)][str(h)]) for m, l, h in jobs]): print(f"{mod} L{level} {h}h\n{txt}", flush=True)
