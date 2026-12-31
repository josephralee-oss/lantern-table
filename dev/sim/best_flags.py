"""What each always-on pick, upgrade or loadout is worth on table play: falls a mission with it, less without, over every party the hero is in."""
import itertools, json, os, sys
from multiprocessing import Pool
import best as B
ALL = ['Hilda', 'Pip', 'Tamsin', 'Sereth', 'Brannoc', 'Corin']
FLAGS = dict(Hilda=['axes', 'tough', 'fleet', 'masterwork', 'shield1', 'alert', 'savage'], Pip=['symbol', 'tough', 'fleet', 'masterwork', 'alert'],
             Tamsin=['blades', 'barbed', 'masterwork', 'studded', 'tough', 'alert'], Sereth=['magearmor', 'wand', 'robes', 'tough', 'lucky', 'alert'],
             Brannoc=['bow', 'crossbow', 'masterwork', 'studded', 'tough', 'alert', 'fleet'], Corin=['lute', 'studded', 'tough', 'alert', 'fleet'])
N = int(os.environ.get('N', 600))
def job(a):
    h, f = a; B.load(); w = wo = hp = hpo = 0.0; k = 0
    for p in itertools.combinations(ALL, 4):
        if h not in p: continue
        r0 = B.run(list(p), {}, N, 'table', seed=3); r1 = B.run(list(p), {h: [f]}, N, 'table', seed=3)
        wo += r0['drops']; w += r1['drops']; hpo += r0['hp']; hp += r1['hp']; k += 1
    return h, f, wo / k, w / k, hpo / k, hp / k
if __name__ == '__main__':
    with Pool(2) as pool: res = pool.map(job, [(h, f) for h in ALL for f in FLAGS[h]])
    print(f"{'hero':8s} {'pick, upgrade or loadout':26s} {'falls without':>13s} {'with':>6s} {'change':>7s} {'hit points lost change':>23s}")
    for h, f, a, b, c, e in res: print(f"{h:8s} {f:26s} {a:13.2f} {b:6.2f} {b - a:+7.2f} {e - c:+23.1f}")
    json.dump(res, open(os.environ.get('OUT', '/tmp/flags.json'), 'w'))
