# Round 1: damage on the leader before the leader's own first turn, real vs sim, same start and order.
import os, re, random, collections
import replayE as R, mapsim as M, mirror as MI
HE = MI.HE; N = 300
def real_burst(f, S):
    rf = [x for x in (f['r'].get('foes') or []) if isinstance(x, dict)]
    if len(rf) < 2 or rf[0].get('name') == rf[1].get('name'): return None
    ltok = str(rf[0].get('token')); lname = str(rf[0].get('name', '')).lower().split()[-1]
    dmg = 0; miss_tot = 0; killed = False; att = 0; hits = 0
    for t in [t for t in (f['r'].get('turns') or []) if isinstance(t, dict)]:
        if str(t.get('round')) not in ('1', '1.0'): break
        w = str(t.get('who', '')); res = str(t.get('result', '')).lower()
        hero = next((h for h in HE if w.startswith(h)), None)
        if not hero:
            if re.search(r'\b%s\b' % ltok, w) or lname in w.lower(): break     # the leader's own turn
            continue
        tg = str(t.get('target', '')).lower()
        if not (re.search(r'\b%s\b' % ltok.lower(), tg) or lname in tg): continue
        att += 1
        if 'miss' in res: continue
        hits += 1
        v = t.get('total'); v = R.num(v) if v is not None and R.num(v) > 0 else None
        if v is None: miss_tot += 1
        else: dmg += v
        if re.search(r'kill|dead|beaten|defeated|down\b|drops|falls', res): killed = True
    return dict(dmg=dmg, unknown=miss_tot, killed=killed, att=att, hits=hits, hp=S['fs'][0][0]['hp'])
def sim_burst(f, S):
    hs = MI.hero_squares(f, S); fo = MI.real_order(f, S)
    if 'leader' not in fo: return None
    D = [0.0]; K = [0]; A = [0, 0]
    oft = M.Mission.foe_turn; ohf = M.Mission.hurt_foe
    st = {'on': True}
    def ft(s, x):
        if x.num == 1 and s.st['rounds'] == 1: st['on'] = False
        return oft(s, x)
    def hf(s, x, n):
        if st['on'] and x.num == 1 and s.st['rounds'] == 1: D[0] += min(n, max(x.hp, 0)) / N
        r = ohf(s, x, n)
        if st['on'] and x.num == 1 and s.st['rounds'] == 1 and x.hp <= 0: K[0] += 1 / N
        return r
    M.Mission.foe_turn = ft; M.Mission.hurt_foe = hf; random.seed(4)
    for _ in range(N):
        st['on'] = True; m = M.Mission('Normal', S['lvl'], 4); MI.start(f, S, m); m.force_order = fo; m.fight(S['b'], hs, S['fs'], cap=1)
    M.Mission.foe_turn = oft; M.Mission.hurt_foe = ohf
    return dict(dmg=D[0], killed=K[0])
if __name__ == '__main__':
    F = [f for f in R.load() if f['mod']]
    G = collections.defaultdict(lambda: collections.Counter())
    show = os.environ.get('SHOW', 'mine')
    for f in F:
        S, _ = R.setup(f)
        if S is None or S.get('default') or len(S['fs']) < 2: continue
        rb = real_burst(f, S)
        if rb is None: continue
        sb = sim_burst(f, S)
        if sb is None: continue
        k = (f['mod'], f['fid']); g = G[k]
        g['n'] += 1; g['rd'] += rb['dmg']; g['ru'] += rb['unknown']; g['rk'] += rb['killed']; g['sd'] += sb['dmg']; g['sk'] += sb['killed']; g['hp'] += rb['hp']
        if f['mod'] == show and f['fid'] == os.environ.get('SF', 'F2'):
            print('%-3s leader HP %d | before his turn: real %d damage%s, %s | sim %.1f damage, killed %.0f%% | order %s' % (
                f['c'], rb['hp'], rb['dmg'], ' (+%d hits with no total)' % rb['unknown'] if rb['unknown'] else '', 'KILLED' if rb['killed'] else 'alive', sb['dmg'], 100 * sb['killed'], MI.real_order(f, S)))
    print()
    T = collections.Counter()
    for k, g in sorted(G.items()):
        for kk, vv in g.items(): T[kk] += vv
        if g['n'] >= 3: print('%-9s %s n=%2d leader HP %4.1f | dealt before his turn: real %4.1f sim %4.1f | killed: real %d sim %.1f' % (k[0], k[1], g['n'], g['hp'] / g['n'], g['rd'] / g['n'], g['sd'] / g['n'], g['rk'], g['sk']))
    print('ALL n=%d | real %.1f sim %.1f | killed real %d sim %.1f | real hits with no total %d' % (T['n'], T['rd'] / T['n'], T['sd'] / T['n'], T['rk'], T['sk'], T['ru']))
