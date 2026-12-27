import os, sys, json, random, collections
import replayE as R, mapsim as M, mirror as MI
def set_party(m, f, S):
    r = f['r']
    for h in r['heroes']:
        if not isinstance(h, dict) or h.get('name') not in m.H: continue
        u = m.H[h['name']]; u.max = R.num(h.get('max'), u.max); u.hp = max(1, R.num(h.get('hp'), u.max)); u.ac = R.num(h.get('ac'), u.ac)
        for a in ('succ', 'fail'):
            if not hasattr(u, a): setattr(u, a, 0)
        sl = h.get('slots') or {}
        m.slots[h['name']] = sum(R.num(v) for v in sl.values()) if isinstance(sl, dict) else R.num(sl)
        m.pots[h['name']] = R.num(h.get('potions'), 0)
    m.wallpick = 'shield wall' in json.dumps(r['heroes']).lower()
def results(chains):
    res = {}
    for c in chains:
        p = f'ctest/chain-{c}-data.jsonl' if c[0] == 'C' else f'{__import__("os").environ.get("RESULTS", "/mnt/user-data/uploads/Lantern/test-results")}/{c}/chain-{c}-data.jsonl'
        for l in open(p):
            if not l.strip(): continue
            d = json.loads(l)
            if d.get('type') == 'mission': res[(c, d.get('step'))] = str(d.get('result')).lower()
    return res
F = [f for f in R.load() if f['mod']]
G = collections.OrderedDict()
for f in F: G.setdefault((f['c'], f['step']), []).append(f)
res = results(sorted({f['c'] for f in F}))
N = int(sys.argv[1]) if len(sys.argv) > 1 else 400
out = []
for (c, st), fs in G.items():
    fs = sorted(fs, key=lambda f: f['nth']); SS = []
    for f in fs:
        S, why = R.setup(f)
        if S is None: SS = None; break
        SS.append(S)
    if SS is None: continue
    rd = sum(R.num((f['r'].get('end') if isinstance(f['r'].get('end'), dict) else {}).get('drops')) for f in fs)
    random.seed(7); M.OPT.clear(); M.OPT.update({k: True for k in os.environ.get('SIMOPT', '').split(',') if k})
    tot = 0; lost = 0; php2 = []; php1 = []
    for _ in range(N):
        m = M.Mission('Normal', SS[0]['lvl'], 4)
        if os.environ.get('OLDX'): set_party(m, fs[0], SS[0]); m.chal = None
        else: MI.start(fs[0], SS[0], m); m.fightno = 0; m.marks = 2
        for i, (f, S) in enumerate(zip(fs, SS)):
            if m.failed: break
            tr = S['tr'] or {}
            ex = {k: v for k, v in tr.items() if k in ('n', 'dmg', 'spot', 'save')}
            if 'traps' in tr and 'n' not in ex: ex['n'] = tr['traps']
            if ex: m.traps(**ex)
            if tr.get('hazards'): m.hazards(tr['hazards'])
            m.patch_up()
            share = sum(h.hp for h in m.H.values()) / sum(h.max for h in m.H.values())
            (php2 if f['fid'] == 'F2' else php1 if f['fid'] == 'F1' else []).append(share)
            m.prestrike = False; m.climax = (f['fid'] == 'F2')
            if os.environ.get('OLDX'): m.fight(S['b'], S['H'], S['fs'])
            else: m.force_order = MI.real_order(f, S); m.fight(S['b'], MI.hero_squares(f, S), S['fs'])
        tot += sum(min(2, v) for v in m.dropcount.values()) if os.environ.get('CAP') else sum(m.dropcount.values())
        lost += 1 if m.failed else 0
    rr = res.get((c, st), '?')
    out.append(dict(c=c, step=st, mod=fs[0]['mod'], n=len(fs), real=rd, sim=tot / N, lost_real=('los' in rr), lost_sim=lost / N,
                    php1=sum(php1) / max(len(php1), 1), php2=sum(php2) / max(len(php2), 1), real_php2=None))
    print(c, st, fs[0]['mod'], 'real', rd, 'sim %.2f' % (tot / N), 'lost sim %.0f%%' % (100 * lost / N), rr, 'HP at F1 %.0f%% F2 %.0f%%' % (100 * out[-1]['php1'], 100 * out[-1]['php2']), flush=True)
json.dump(out, open(os.environ.get('OUT', 'missionX.json'), 'w'))
