"""Calibrate a map's fight sizes with the simulator: find the anchor factor c so that the rating 1000 rows
give 1.5 capped drops a mission on Normal (foes attack the nearest hero); then report Easy and Hard."""
import sys, math
import mapsim as M
def row_at(G, fid, level, heroes, target):
    A = G['anchor'](level, G['FIGHTS'][fid]['role'], heroes); cap = G['CAP'][heroes]
    ms = [0] if fid == 'F3' else list(range(0, cap)); best = None
    for m in ms:
        for i in range(40, 400):
            k = i / 100; parts = G['lineup'](fid, level, heroes, k, m); r = G['price'](parts, heroes) / A * 1000
            if r >= target:
                inband = 0.83 <= k <= 1.2 or fid == 'F3'
                cand = (1 if r > target * 1.04 else 0, 0 if inband else 1, abs(k - 1), m, r, parts); break
        else: continue
        if best is None or cand[:4] < best[:4]: best = cand
    r, parts = best[4], best[5]
    extra = (target - r) / max(0.5, (G['price'](parts, heroes, 5) / A * 1000 - r) / 5)
    return parts, max(0, round(extra))
def foes_from(parts, extra, squares, name_of, leader_range=1, minion=None):
    out = []; i = 0
    for kind, nm, c, (ac, hp, hit, die, b, att) in parts:
        n, sd = int(die[0]), int(die[2:])
        for j in range(c):
            mk = minion[j % len(minion)] if isinstance(minion, (list, tuple)) else minion
            out.append((dict(name=nm if kind == 'leader' else name_of, hp=hp + (extra if kind == 'leader' else 0), ac=ac, hit=hit,
                             attacks=att, dmg=(n, sd, b), **{'range': leader_range if kind == 'leader' else 1, **({} if kind == 'leader' or not mk else mk)}), squares[i])); i += 1
    return out

def path_row(G, fid, level, heroes, target):
    """Smooth ladder: the fewest followers (at least 1, none for F3) for which the scale k needed is 1.2 or less;
    k is then found to 0.01. Counts never go down as the rating rises. Returns (parts, 0)."""
    A = G['anchor'](level, G['FIGHTS'][fid]['role'], heroes); cap = G['CAP'][heroes]
    ms = [0] if fid == 'F3' or not G['FIGHTS'][fid]['minion'] else list(range(min(G['FIGHTS'][fid].get('min_followers', 1), cap - 1), cap))
    def k_for(m):
        lo, hi = 0.3, 4.0
        for _ in range(30):
            mid = (lo + hi) / 2
            if G['price'](G['lineup'](fid, level, heroes, mid, m), heroes) / A * 1000 >= target: hi = mid
            else: lo = mid
        return hi
    for m in ms:
        k = k_for(m)
        if k <= 1.2 or m == ms[-1]: break
    return G['lineup'](fid, level, heroes, round(k, 2), m), 0
