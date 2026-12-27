# Sandbox: measure the rating raise for a campaign step on a map (party = the step's expected loadout).
import json, sys, time, importlib, mapsim as M, resize as RS, pages2 as PG2, pages as PG, loadout as LO  # stepcheck: drops for a step's expected party at a rating and raise
cur = json.load(open('curves2.json')); cal = json.load(open('cal2.json'))
def setup(mod, lvl):
    MAP = importlib.import_module(mod).MAP; c = cal[f'{mod}@{lvl}']['4']; f = PG2.s_of(cur[f'{mod}@{lvl}']['4'], 4); return MAP, c, f
def drops(mod, step, r, R, n=2000, seed=31, mode=None):
    lvl, L = LO.party(step); MAP, c, f = setup(mod, lvl); keep = M.LV[lvl]; M.LV[lvl] = L
    try:
        m = mode or ('Easy' if r < 800 else 'Hard' if r > 1300 else 'Normal')
        rows = RS.sim(MAP, c, lvl, 4, f(r + R), m, n, seed); return sum(x['capped'] for x in rows) / len(rows)
    finally: M.LV[lvl] = keep
def plain(mod, lvl, r, n=2000, seed=31):
    MAP, c, f = setup(mod, lvl); m = 'Easy' if r < 800 else 'Hard' if r > 1300 else 'Normal'
    rows = RS.sim(MAP, c, lvl, 4, f(r), m, n, seed); return sum(x['capped'] for x in rows) / len(rows)
def find(mod, step, r=1000, lo=-400, hi=1200, it=7, n=2000):
    tgt = PG.D(r, 4)
    for _ in range(it):
        mid = (lo + hi) / 2
        if drops(mod, step, r, mid, n) > tgt: hi = mid
        else: lo = mid
    return (lo + hi) / 2
if __name__ == '__main__':
    t = time.time(); print(PG.D(600, 4), PG.D(1000, 4), PG.D(1450, 4)); print('plain pantry@3 1000', plain('pantrymap', 3, 1000), round(time.time() - t), 's')
