"""17 Dec, rule E re-size: per-fight factors c1 (main), c2 (climax), c3 (optional, same target as the main fight)."""
import json, importlib, sys
from multiprocessing import Pool
import mapsim as M, plainmap as P, calib as C
JOBS = [('crowfoot', 1), ('pirates', 1), ('cake', 1), ('goblin', 1), ('pantry_mixed', 2), ('library_mixed', 3), ('dragon', 1), ('dragon_mixed', 1), ('thornwick', 1), ('pantrymap', 2), ('pantrymap', 3), ('mine', 2), ('mine', 3), ('library', 3), ('mapshop', 3), ('valley', 2), ('ridge', 2)]
def G3(MAP, c1, c2, c3):
    G = P.G2(MAP, c1, c2); orig = G['anchor']
    G['anchor'] = lambda l, role, h: P.ANCH_ALL[l][0] * c3 * h if role == 'optional' else orig(l, role, h)
    return G
def build(MAP, G, level, h, s, fids=('F1', 'F2')):
    out = []
    for fid in fids:
        F = MAP[fid]; parts, extra = C.path_row(G, fid, level, h, s)
        tr = None
        if F.get('traps'):
            p0 = [p for p in parts if p[0] != 'leader'] or parts; die = p0[0][3][3]; tr = dict(n=F['traps'], dmg=(int(die[0]), int(die[2:]), p0[0][3][4]), spot=F.get('trap_spot', 14), save=F.get('trap_save', 11))
        tr = dict(tr or {}); tr.update({k: F[k] for k in ('hazards', 'challenge') if F.get(k)})
        foes = C.foes_from(parts, extra, F['foes'], F['minion'][0] if F['minion'] else '', F.get('leader_range', 1), F.get('minion_kind'))
        if F.get('variants'):
            tr['variants'] = [(w, vb, vh[:h], [(sp, q) for (sp, _), q in zip(foes, vf)] if vf else foes, vc) for w, vb, vh, vf, vc in F['variants']]
        for k in ('kind', 'asleep'):
            if F.get(k): tr[k] = F[k]
        out.append((F['board'], F['heroes'][:h], C.foes_from(parts, extra, F['foes'], F['minion'][0] if F['minion'] else '', F.get('leader_range', 1), F.get('minion_kind')), tr))
    return out
def sim(MAP, c, level, h, s, mode, n=1500, seed=7, fids=('F1', 'F2')):
    G = G3(MAP, *c); rows = M.run(build(MAP, G, level, h, s, fids), n, mode=mode, seed=seed, level=level, heroes_n=h)
    return rows
def bis(f, target, start=None):
    lo, hi = (0.05, 8.0) if not start else (start * 0.6, start * 1.6)
    for _ in range(10 if not start else 6):
        mid = (lo + hi) / 2
        if f(mid) > target: hi = mid
        else: lo = mid
    return (lo + hi) / 2
import os as _os
DS = float(_os.environ.get('DSCALE', 1))
def solve(args):
    mod, level, h = args[:3]; w = args[3] if len(args) > 3 else [None, None, None]; MAP = importlib.import_module(mod).MAP
    # 24 Dec: per-fight corrections from the real play tests (F1X, F2X, F3X multiply each fight's own target)
    X1, X2, X3 = (float(_os.environ.get(k, 1)) for k in ('F1X', 'F2X', 'F3X'))
    c1 = bis(lambda x: P.fight_drops(sim(MAP, (x, 1, 1), level, h, 1000, 'Normal'), 0), 0.5 * DS * X1, w[0])
    c2 = bis(lambda x: P.fight_drops(sim(MAP, (c1, x, 1), level, h, 1000, 'Normal'), 1), 1.0 * DS * X2, w[1])
    c3 = bis(lambda x: P.fight_drops(sim(MAP, (c1, c2, x), level, h, 1000, 'Normal', fids=('F1', 'F3')), 1), 0.5 * DS * X3, w[2]) if 'board' in MAP.get('F3', {}) else None
    return mod, level, h, [c1, c2, c3]
if __name__ == '__main__':
    jobs = [(m, l, h) for m, l in JOBS for h in (4, 3)]
    if len(sys.argv) > 1: jobs = [j for j in jobs if j[0] in sys.argv[1:]]
    try: cal = json.load(open('cal2.json'))
    except Exception: cal = {}
    with Pool(2) as p:
        for mod, level, h, c in p.imap_unordered(solve, jobs):
            cal.setdefault(f"{mod}@{level}", {})[str(h)] = c; json.dump(cal, open('cal2.json', 'w'), indent=0)
            print(mod, level, h, [round(x, 3) if x else x for x in c], flush=True)
