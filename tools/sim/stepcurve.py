# The drops curve of a campaign step's expected party against a map's current page, per difficulty (GUIDE section 5).
# python3 stepcurve.py MOD STEP [plain]   (CN = missions a point, CS = rating step; 27 Dec used CN=1000 CS=50, Pantry 2.3 1500 and 25)
import json, sys, importlib, mapsim as M, resize as RS, pages2 as PG2, loadout as LO
from multiprocessing import Pool
mod, step = sys.argv[1], sys.argv[2]; PLAIN = 'plain' in sys.argv
cur = json.load(open('curves2.json')); cal = json.load(open('cal2.json'))
lvl, L = LO.party(step)
if PLAIN: L = M.LV[lvl]
def one(a):
    x, mode = a; M.LV[lvl] = L
    MAP = importlib.import_module(mod).MAP; c = cal[f'{mod}@{lvl}']['4']; f = PG2.s_of(cur[f'{mod}@{lvl}']['4'], 4)
    rows = RS.sim(MAP, c, lvl, 4, f(x), mode, int(__import__('os').environ.get('CN', 1500)), 11 + x); return mode, x, sum(r['capped'] for r in rows) / len(rows)
if __name__ == '__main__':
    jobs = [(x, m) for m in ('Easy', 'Normal', 'Hard') for x in range(300, 2401, int(__import__('os').environ.get('CS', 25)))]
    out = {}
    with Pool(2) as p:
        for mode, x, dr in p.imap_unordered(one, jobs): out.setdefault(mode, []).append((x, dr))
    for m in out: out[m].sort()
    tag = 'plain' if PLAIN else step
    json.dump(out, open(f'steptest/curve_{mod}_{tag}.json', 'w')); print('done', mod, tag)
