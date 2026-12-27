"""Plain-foe sizing for any map: lineups and prices as pantry_plain, boards and squares per map, calibrated in mapsim."""
import mapsim as M, calib as C
SRC = open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'pantry_plain.py')).read().split('# ---------------------------------------------------------------- tiles')[0]
FACES = M.load_tiles(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', '..', 'kits', 'kit-10.md'))
BASE_ALL = {1: (12, 8, 4, 4.5), 2: (13, 13, 4, 5.5), 3: (14, 18, 5, 6.5), 4: (14, 22, 5, 7.5)}
ANCH_ALL = {1: (65, 75), 2: (130, 150), 3: (195, 270), 4: (325, 380)}
def G_for(fights, c=1.0):
    import sys; sys.argv = ['x', '/tmp/pp']
    G = {}; exec(SRC, G)
    G['BASE'].update(BASE_ALL); G['ANCHOR'] = {l: (a * c, b * c) for l, (a, b) in ANCH_ALL.items()}
    G['FIGHTS'] = {k: dict(role=v['role'], leader=v['leader'], minion=v['minion'], min_followers=v.get('min_followers', 1)) for k, v in fights.items()}
    G['FIGHTS'].get('F3', {}).update({})
    # Size measure (17 Dec): Tom Dunn's product of the foes' total hit points and total damage a round. Smooth in both,
    # unlike the 2014 tables (which barely move with hit points at level 1). Its link to drops comes from the simulator.
    def dunn(parts, heroes, extra=0):
        hp = 0; dpr = 0
        for i, (kind, nm, c, (ac, h, hit, die, bb, att)) in enumerate(parts):
            hp += c * h + (extra if i == 0 else 0); dpr += c * (G['DIE'][die] + bb) * att
        return hp * dpr / 2
    G['price'] = dunn
    return G
def build(MAP, G, level, heroes, rating):
    out = []; info = []
    for fid in ('F1', 'F2'):
        F = MAP[fid]; parts, extra = C.path_row(G, fid, level, heroes, rating)
        out.append((F['board'], F['heroes'][:heroes], C.foes_from(parts, extra, F['foes'], F['minion'][0], F.get('leader_range', 1))))
        info.append(f"{fid} {G['text'](parts)}" + (f" (+{extra} hp on {parts[0][1]})" if extra else ""))
    return out, info
def drops(MAP, c, level, heroes, rating, mode, n=1500, seed=7):
    G = G_for(MAP, c); fs, info = build(MAP, G, level, heroes, rating)
    rows = M.run(fs, n, mode=mode, seed=seed, level=level, heroes_n=heroes)
    return sum(r['capped'] for r in rows) / n, sum(r['failed'] for r in rows) / n, info, rows
def solve(MAP, level, heroes, target=1.5):
    lo, hi = 0.2, 1.6
    for _ in range(9):
        mid = (lo + hi) / 2
        if drops(MAP, mid, level, heroes, 1000, 'Normal')[0] > target: hi = mid
        else: lo = mid
    return (lo + hi) / 2
def report(MAP, level, heroes, c, ratings=((700, 'Easy'), (1000, 'Normal'), (1150, 'Hard'), (1450, 'Hard'))):
    out = []
    for r, mode in ratings:
        dv, fail, info, rows = drops(MAP, c, level, heroes, r, mode, 3000, 19); S = M.summary(rows)
        out.append(f"  {mode} {r}: drops {dv:.2f}, lost {fail:.0%}, hp lost F1 {S[0]['hp']:.0%} F2 {S[1]['hp']:.0%}\n     " + "\n     ".join(info))
    return "\n".join(out)

# ---- per-fight calibration: the main fight and the climax each get their own factor, because the map's shape
# (choke points, distance, cover) changes how hard the same foes are. Normal targets: main 0.5 drops, climax 1.0.
def G2(MAP, c1, c2):
    G = G_for(MAP, 1.0); G['ANCHOR'] = {l: (a * c1, b * c2) for l, (a, b) in ANCH_ALL.items()}; return G
def sim(MAP, c1, c2, level, heroes, rating, mode, n=1500, seed=7):
    G = G2(MAP, c1, c2); fs, info = build(MAP, G, level, heroes, rating)
    rows = M.run(fs, n, mode=mode, seed=seed, level=level, heroes_n=heroes)
    return rows, info
def fight_drops(rows, i):
    rr = [r['f'][i]['drops'] for r in rows if len(r['f']) > i]; return sum(rr) / max(1, len(rr))
def solve2(MAP, level, heroes, t1=0.5, t2=1.0):
    lo, hi = 0.05, 6.0
    for _ in range(9):
        mid = (lo + hi) / 2; rows, _ = sim(MAP, mid, 1.0, level, heroes, 1000, 'Normal')
        if fight_drops(rows, 0) > t1: hi = mid
        else: lo = mid
    c1 = (lo + hi) / 2; lo, hi = 0.05, 6.0
    for _ in range(9):
        mid = (lo + hi) / 2; rows, _ = sim(MAP, c1, mid, level, heroes, 1000, 'Normal')
        if fight_drops(rows, 1) > t2: hi = mid
        else: lo = mid
    return c1, (lo + hi) / 2
def report2(MAP, level, heroes, c1, c2, ratings=((700, 'Easy'), (1000, 'Normal'), (1150, 'Hard'), (1300, 'Hard'))):
    out = []
    for r, mode in ratings:
        rows, info = sim(MAP, c1, c2, level, heroes, r, mode, 3000, 19); S = M.summary(rows)
        dv = sum(x['capped'] for x in rows) / len(rows); fail = sum(x['failed'] for x in rows) / len(rows)
        out.append(f"  {mode} {r}: drops {dv:.2f} (F1 {fight_drops(rows,0):.2f}, F2 {fight_drops(rows,1):.2f}), lost {fail:.0%}, hp lost F1 {S[0]['hp']:.0%} F2 {S[1]['hp']:.0%}\n     " + "\n     ".join(info))
    return "\n".join(out)
