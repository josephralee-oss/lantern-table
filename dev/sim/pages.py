"""Rating pages sized by the simulator. Each map rating r maps to a target of drops per mission D(r):
600 -> 0.5, 1000 -> 1.5, 1450 -> 3.0 (straight lines between, carried on past the ends). The sums rating s
that gives D(r) in the simulator is found per map and party size, then the lineup at s is written for r."""
import sys, json, importlib, bisect
from multiprocessing import Pool
import mapsim as M, plainmap as P, calib as C
PTS = [(600, 0.5), (1000, 1.5), (1450, 3.0)]
import os as _os
DSCALE = float(_os.environ.get('DSCALE', 1))   # 24 Dec 2026: Act 2 sized to 1.4 times the drop target (the simulator over-counts drops at levels 2 and 3)
def D(r, h=4):
    return max(0.1, D4(r) * h / 4 * DSCALE)
def D4(r):
    if r <= 1000: v = 0.5 + (r - 600) * (1.0 / 400)
    else: v = 1.5 + (r - 1000) * (1.5 / 450)
    return v
def mode(r): return 'Easy' if r < 800 else 'Normal'
def curve(args):
    mod, level, h, c1, c2 = args; MAP = importlib.import_module(mod).MAP
    out = []
    for x in range(350, 2201, 50):
        rows, _ = P.sim(MAP, c1, c2, level, h, x, 'Normal', 1200, 11)
        out.append((x, sum(r['capped'] for r in rows) / len(rows)))
    return mod, h, out
def monotone(pts):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    # pool adjacent violators
    blocks = [[y, 1] for y in ys]; i = 0
    vals = []
    for y in ys:
        vals.append([y, 1])
        while len(vals) > 1 and vals[-2][0] > vals[-1][0]:
            a, b = vals.pop(), vals.pop(); vals.append([(a[0] * a[1] + b[0] * b[1]) / (a[1] + b[1]), a[1] + b[1]])
    fit = [v for v, n in vals for _ in range(n)]
    return xs, fit
def inverse(xs, fit, d):
    if d <= fit[0]: return xs[0]
    for i in range(1, len(xs)):
        if fit[i] >= d and fit[i] > fit[i - 1]:
            return xs[i - 1] + (d - fit[i - 1]) / (fit[i] - fit[i - 1]) * (xs[i] - xs[i - 1])
    return xs[-1]
if __name__ == '__main__':
    cal = json.load(open('cal.json'))
    jobs = [(m, v['level'], int(h), c[0], c[1]) for m, v in cal.items() for h, c in v['c'].items()]
    res = {}
    with Pool(2) as p:
        for mod, h, out in p.imap(curve, jobs):
            res.setdefault(mod, {})[h] = out; print(mod, h, [(x, round(y, 2)) for x, y in out[::4]], flush=True)
    json.dump(res, open('curves.json', 'w'))
