"""Each effect a map can add, played alone on a fight (fresh party, table habits), against the same fight with nothing added. 1 Jan 2027.
Run: PYTHONPATH=. CAL=cal2.json CUR=curves2.json MAP=dragon|thornwick N=2000 python3 effects_alone.py"""
import os, sys, json, statistics as st
argv = list(sys.argv)
import best as B, mapsim as M
PARTY = os.environ.get('PARTY', 'Hilda,Pip,Tamsin,Sereth').split(','); N = int(os.environ.get('N', 2000))
def run(fi, btf=None, add=None, flat=False, notraps=False, n=N):
    b = B.FIGHTS[fi][0]; keep = dict(b.sq); X = dict(B.EXTRA[fi]); out = dict(hp=[], falls=[], rounds=[], lost=0, late=0, fatt=0, fturn=0, peak=0, peakn=0)
    if flat:
        for q, c in b.sq.items():
            if c in M.DIFF or c in M.CLIMB or c in M.RAISED or c in 'PBsTOx': b.sq[q] = '.'
    if notraps: B.EXTRA[fi] = dict(X, traps=0, hazards=[], board_traps=[])
    B.BTF.clear(); B.ADD.clear()
    if btf: B.BTF[str(fi)] = btf
    if add: B.ADD[str(fi)] = add
    try:
        for i in range(n):
            B.R.seed(7 * 100003 + i); s = B.State(PARTY, {}); s.fi = fi - 1; s.start_fight(); s.play(B.table, mission=False)
            out['hp'].append(s.stats['hp']); out['falls'].append(s.stats['drops']); out['rounds'].append(s.stats['rounds'] + 1); out['lost'] += s.lost; out['late'] += s.stats['burnt'] > 0
            for k in ('fatt', 'fturn', 'peak', 'peakn'): out[k] += s.stats[k]
    finally:
        b.sq.clear(); b.sq.update(keep); B.EXTRA[fi] = X; B.BTF.clear(); B.ADD.clear()
    return dict(hp=st.mean(out['hp']), falls=st.mean(out['falls']), rounds=st.mean(out['rounds']), lost=out['lost'] / n, late=out['late'] / n, engaged=out['fatt'] / max(1, out['fturn']), peak=out['peak'] / max(1, out['peakn']))
CASES = [('as printed', {}), ('tile flattened', dict(flat=True)), ('no traps on the way or the squares', dict(notraps=True)),
         ('first spell', dict(btf=dict(first_spell=1))), ('first strike', dict(btf=dict(first_strike=1))), ('ambush by the foes', dict(btf=dict(ambush=1))),
         ('one of the two followers shoots, range 8', dict(add=dict(ranged=1, range=8))), ('one of the two followers shoots, range 12', dict(add=dict(ranged=1, range=12))),
         ('both followers come in round 2', dict(add=dict(late=[[2, 2]]))), ('both followers come in round 3', dict(add=dict(late=[[3, 2]]))),
         ('2 more foes in round 2', dict(add=dict(more=[[2, 2]]))), ('2 more foes in round 3', dict(add=dict(more=[[3, 2]]))),
         ('goal beside the leader, by round 2', dict(add=dict(goal=2))), ('goal beside the leader, by round 3', dict(add=dict(goal=3))), ('goal beside the leader, by round 4', dict(add=dict(goal=4)))]
if __name__ == '__main__':
    info = B.load(); res = []
    for fi in (0, 1):
        print(B.MAPNAME, 'fight', fi + 1, info[fi]); base = None
        if B.EXTRA[fi].get('challenge'): print('   (this fight has its own goal as printed; the goal rows replace it)')
        for nm, kw in CASES:
            r = run(fi, **kw); base = base or r
            print(f"  {nm:38s} hit points lost {r['hp']:5.1f} ({r['hp'] / base['hp']:.2f})  falls {r['falls']:.2f}  rounds {r['rounds']:.1f}  lost {r['lost']:.0%}  goal missed {r['late']:.0%}  foes' attacks made {r['engaged']:.0%}  most foes on one hero {r['peak']:.1f}", flush=True)
            res.append(dict(map=B.MAPNAME, fight=fi + 1, case=nm, **r))
    open(os.path.join('..', 'tests', 'variables', f'effects-alone-{B.MAPNAME}.json'), 'w').write(json.dumps(res, indent=1))
