import json, sys, copy, random, statistics as ST, importlib, re
import mapsim as M
_orig = M.Board.__init__
def _init(s, tiles, faces, *a, **k):
    _orig(s, tiles, faces, *a, **k); s.tiles = list(tiles)
M.Board.__init__ = _init
_hh = M.Mission.hurt_hero
def _hurt(s, h, n, crit=False):
    s.st['gross'] = s.st.get('gross', 0) + n
    return _hh(s, h, n, crit)
M.Mission.hurt_hero = _hurt
import resize as RS, pages2 as PG2
cal = json.load(open('cal2.json')); cur = json.load(open('curves2.json'))
MODS = {'library':'Library','mapshop':'Map Shop','pantrymap':'Pantry','dragon':'Dragon','goblin':'Goblin','cake':'Cake','pirates':'Pirates','crowfoot':'Crowfoot','thornwick':'Thornwick','valley':'Valley','mine':'Mole'}
def mod_of(name):
    for k, v in MODS.items():
        if v.lower() in name.lower(): return k
import os
CHAINS = os.environ.get('CHAINS','C1,C2,C3,C4,C5,C6').split(',')
def load():
    F = []
    for c in CHAINS:
        maps = {}; bought = []; cnt = {}
        p = f'ctest/chain-{c}-data.jsonl' if c[0]=='C' else f'{__import__("os").environ.get("RESULTS", "/mnt/user-data/uploads/Lantern/test-results")}/{c}/chain-{c}-data.jsonl'
        recs = [json.loads(l) for l in open(p) if l.strip()]
        for r in recs:
            if r.get('type') == 'mission': maps[r['step']] = mod_of(str(r.get('map')))
        for r in recs:
            t = r.get('type'); st = r.get('step')
            if t == 'shop': bought.append(json.dumps(r.get('bought')).lower())
            if t != 'fight': continue
            k = cnt.setdefault(st, {'main':0,'all':0}); 
            if r['role'] == 'main': k['main'] += 1; fid = 'F%d' % k['main']
            else: fid = 'F3'
            k['all'] += 1
            F.append(dict(c=c, step=st, mod=maps.get(st), fid=fid, nth=k['all'], r=r, bought=' '.join(bought)))
    return F
OV = {('C2','1.3','F1'):49,('C2','1.3','F2'):12,('C6','1.2','F2'):34,('C6','2.1','F1'):49,('C6','2.1','F2'):34}
C4G = {('1.1','F1'):46,('1.2','F1'):22,('1.2','F2'):36,('1.3','F1'):45,('1.3','F2'):35}
def real_taken(r, f=None):
    names = {h['name'] for h in r['heroes']}; tot = 0
    for t in r.get('turns') or []:
        if not isinstance(t, dict): continue
        w = str(t.get('who','')); tg = str(t.get('target',''))
        if any(w.startswith(n) for n in names) or not any(n in tg for n in names): continue
        res = str(t.get('result','')).lower(); v = t.get('total')
        if isinstance(v, str) and v.strip().isdigit(): v = int(v)
        m = re.findall(r'hit\D{0,12}?(\d+)|(\d+) damage', res)
        if m and ('miss' in res or not isinstance(v, (int, float))): tot += sum(int(x or y) for x, y in m)
        elif isinstance(v, (int, float)) and 'miss' not in res: tot += v
    e = r.get('end', {})
    net = sum(num(h.get('hp')) for h in r['heroes']) - sum(num(v) for v in (e.get('hp') or {}).values())
    ex = num(e.get('party_hp_lost') or e.get('hp_lost'), 0)
    g = C4G.get((f['step'], f['fid'])) if f and f['c'] == 'C4' else (OV.get((f['c'], f['step'], f['fid'])) if f else None)
    return g if g is not None else max(tot, net, ex)
def num(x, d=0):
    if isinstance(x, (int, float)): return int(x)
    if isinstance(x, list): return len(x)
    try: return int(re.findall(r'\d+', str(x))[0])
    except Exception: return d
def setup(f):
    r = f['r']; lvl = 1 if f['step'] in ('1.1','1.2') else (3 if f['step'] in ('2.2','2.3') else 2)
    MAP = importlib.import_module(f['mod']).MAP
    if f['fid'] not in MAP or 'board' not in MAP[f['fid']]: return None, 'no such fight in sim'
    key = f"{f['mod']}@{lvl}"; c = [x if x is not None else 1 for x in cal[key]['4']]
    G = RS.G3(MAP, *c); rt0 = r.get('rating') or 1000; nreal = len(r['foes']); best = None
    for d in [0,10,-10,20,-20,30,-30,40,-40,60,-60,80,-80,100,-100,130,-130,160,-160,200,-200]:
        s = PG2.s_of(cur[key]['4'], 4)(rt0 + d)
        bld = RS.build(MAP, G, lvl, 4, s, (f['fid'],))[0]
        if best is None: best = bld
        if len(bld[2]) == nreal: best = bld; break
    b, hs, foes, tr = best
    boards = [(b, hs, foes)] + [(vb, vh, vf) for (w, vb, vh, vf, vc) in (tr.get('variants') or [])]
    hsqs = [h.get('square') for h in r['heroes']]; fsqs = [x.get('square') for x in r['foes']]
    for bb, hh, ff in boards:
        fa = {face: (x0, y0) for face, x0, y0 in bb.tiles}
        def conv(q):
            try:
                q = str(q).split('(')[0].split('/')[0].strip()
                if len(q.split()) == 1 and len(fa) == 1: q = list(fa)[0] + ' ' + q
                face, cell = q.split()[:2]
                return bb.name(fa, f'{face} {cell[:2]}') if face in fa else None
            except Exception: return None
        H = [conv(q) for q in hsqs]
        if None in H: continue
        Fq = [conv(q) for q in fsqs]
        fs = []
        for i, (spec, dq) in enumerate(ff):
            if i < len(Fq): fs.append((spec, Fq[i] if Fq[i] and Fq[i] not in H else dq))
        return dict(b=bb, H=H, fs=fs, tr=tr, lvl=lvl, nsim=len(ff), nreal=len(fsqs), foesq_ok=sum(1 for q in Fq if q)), None
    return None, 'hero squares not on the sim board'
def sim(f, S, N=600, seed=5):
    r = f['r']; random.seed(seed); M.OPT.clear(); out = []
    gear = f['bought'] + ' ' + json.dumps(r['heroes']).lower()
    for _ in range(N):
        m = M.Mission('Normal', S['lvl'], 4)
        if S['lvl'] == 1:
            m.L = copy.deepcopy(M.LV[1])
            if 'barbed' in gear: w = list(m.L['Tamsin']['bow']); w[3] += 1; m.L['Tamsin']['bow'] = tuple(w)
            if 'holy symbol' in gear: w = list(m.L['Pip']['flame']); w[2] += 1; m.L['Pip']['flame'] = tuple(w); m.L['Pip']['frange'] = 18
        for h in r['heroes']:
            nm = h['name']
            if nm not in m.H: continue
            u = m.H[nm]; u.max = num(h.get('max'), u.max); u.hp = num(h.get('hp'), u.max); u.ac = num(h.get('ac'), u.ac)
            sl = h.get('slots') or {}
            m.slots[nm] = sum(num(v) for v in sl.values()) if isinstance(sl, dict) else num(sl)
            m.pots[nm] = num(h.get('potions'), 0)
        m.marks = max(0, 2 - (f['nth'] - 1)); m.fightno = f['nth'] - 1
        m.prestrike = bool(r.get('first_strike')) and str(r.get('first_strike')) in ('Tamsin','Sereth','Hilda','Pip')
        m.chal = None
        m.wallpick = 'shield wall' in json.dumps(r['heroes']).lower()
        res = m.fight(S['b'], S['H'], S['fs']); out.append((res.get('gross', res['taken']), res['drops']))
    return out
if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    rows = []
    for f in load():
        r = f['r']; S, why = setup(f) if f['mod'] else (None, 'map unknown')
        rt = real_taken(r, f); rd = num(r.get('end', {}).get('drops'))
        if S is None:
            print(f"{f['c']} {f['step']} {f['fid']} {r['name'][:30]:30s} SKIP {why}"); continue
        out = sim(f, S, N)
        st = sum(x for x, _ in out) / len(out); sd = sum(y for _, y in out) / len(out)
        pct = sum(1 for x, _ in out if x <= rt) / len(out)
        rows.append((f, rt, rd, st, sd, pct, S))
        print(f"{f['c']} {f['step']} {f['fid']} {r['role'][:3]} {r['name'][:28]:28s} foes real/sim {S['nreal']}/{S['nsim']} | taken real {rt:3d} sim {st:5.1f} (real at {pct:4.0%}) | drops real {rd} sim {sd:.2f}", flush=True)
    json.dump([dict(c=f['c'], step=f['step'], fid=f['fid'], role=f['r']['role'], mod=f['mod'], rt=rt, rd=rd, st=st, sd=sd, pct=pct, nreal=S['nreal'], nsim=S['nsim']) for f, rt, rd, st, sd, pct, S in rows], open(os.environ.get('OUT','replay2_out.json'), 'w'), indent=0)
