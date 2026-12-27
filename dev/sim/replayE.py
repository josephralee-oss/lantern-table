import json, sys, copy, random, statistics as ST, importlib, re, os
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
cal = json.load(open(os.environ.get('CAL', 'cal2_before_ds1.json'))); cur = json.load(open(os.environ.get('CUR', 'curves2_before_ds1.json')))
MODS = {'library':'Library','mapshop':'Map Shop','pantrymap':'Pantry','dragon':'Dragon','goblin':'Goblin','cake':'Cake','pirates':'Pirates','crowfoot':'Crowfoot','thornwick':'Thornwick','valley':'Valley','mine':'Mole'}
def mod_of(name):
    n=name.lower().replace('-',' ')
    for k,v in {'map shop':'mapshop','pantry':'pantrymap','valley':'valley','mole':'mine','library':'library'}.items():
        if k in n: return v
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
            if str(r.get('role','')).startswith('main') or 'toll' in str(r.get('role','')): k['main'] += 1; fid = 'F%d' % k['main']
            else: fid = 'F3'
            k['all'] += 1
            F.append(dict(c=c, step=st, mod=maps.get(st), fid=fid, nth=k['all'], r=r, bought=' '.join(bought)))
    return F
EOV = {('E1', '1.3', 'F1'): 27, ('E1', '1.3', 'F3'): 8, ('E1', '1.3', 'F2'): 45, ('E1', '2.1', 'F1'): 28, ('E1', '2.1', 'F3'): 30, ('E1', '2.1', 'F2'): 7, ('E2', '1.3', 'F1'): 54, ('E2', '1.3', 'F2'): 0, ('E2', '2.1', 'F1'): 43, ('E2', '2.1', 'F2'): 50, ('E3', '1.3', 'F1'): 64, ('E3', '1.3', 'F3'): 48, ('E3', '1.3', 'F2'): 0, ('E3', '2.1', 'F1'): 47, ('E3', '2.1', 'F3'): 22, ('E3', '2.1', 'F2'): 21, ('E4', '1.3', 'F1'): 75, ('E4', '1.3', 'F2'): 49, ('E4', '2.1', 'F1'): 48, ('E4', '2.1', 'F2'): 29, ('E5', '2.2', 'F3'): 21, ('E5', '2.2', 'F1'): 123, ('E5', '2.2', 'F2'): 45, ('E5', '2.3', 'F1'): 72, ('E5', '2.3', 'F3'): 44, ('E5', '2.3', 'F2'): 96, ('E6', '2.2', 'F1'): 85, ('E6', '2.2', 'F2'): 60, ('E6', '2.3', 'F1'): 153, ('E6', '2.3', 'F2'): 26, ('E7', '2.2', 'F3'): 18, ('E7', '2.2', 'F1'): 118, ('E7', '2.2', 'F2'): 35, ('E7', '2.3', 'F1'): 70, ('E7', '2.3', 'F3'): 0, ('E7', '2.3', 'F2'): 9, ('E8', '2.2', 'F1'): 81, ('E8', '2.2', 'F2'): 77, ('E8', '2.3', 'F1'): 56, ('E8', '2.3', 'F2'): 14, ('E9', '2.2', 'F3'): 21, ('E9', '2.2', 'F1'): 9, ('E9', '2.2', 'F2'): 58, ('E10', '2.2', 'F1'): 48, ('E10', '2.2', 'F2'): 27, ('E10', '2.3', 'F1'): 30, ('E10', '2.3', 'F2'): 103, ('E11', '2.2', 'F3'): 0, ('E11', '2.2', 'F1'): 61, ('E11', '2.2', 'F2'): 71, ('E11', '2.3', 'F1'): 50, ('E11', '2.3', 'F3'): 15, ('E11', '2.3', 'F2'): 26, ('E12', '2.2', 'F1'): 72, ('E12', '2.2', 'F2'): 14, ('E12', '2.3', 'F1'): 56, ('E12', '2.3', 'F2'): 70}
OV = {('C2','1.3','F1'):49,('C2','1.3','F2'):12,('C6','1.2','F2'):34,('C6','2.1','F1'):49,('C6','2.1','F2'):34}
C4G = {('1.1','F1'):46,('1.2','F1'):22,('1.2','F2'):36,('1.3','F1'):45,('1.3','F2'):35}
def real_taken(r, f=None):
    if f and (f['c'], f['step'], f['fid']) in EOV: return EOV[(f['c'], f['step'], f['fid'])]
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
    e = r.get('end') if isinstance(r.get('end'), dict) else {}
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
    r = f['r']; lvl = 1 if f['step'] in ('1.1','1.2') else 3 if f['step'] in ('2.2','2.3') else 4 if f['step'] in ('2.4','2.4b','2.5','2.6') else 2   # hero level by campaign step (campaign-normal.md)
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
    return dict(b=b, H=list(hs), fs=list(foes), tr=tr, lvl=lvl, nsim=len(foes), nreal=len(fsqs), foesq_ok=0, default=True), None
def sim(f, S, N=600, seed=5):
    r = f['r']; random.seed(seed); M.OPT.clear(); M.OPT.update({k: True for k in os.environ.get('SIMOPT','').split(',') if k}); out = []
    gear = f['bought'] + ' ' + json.dumps(r['heroes']).lower()
    for _ in range(N):
        m = M.Mission('Normal', S['lvl'], 4)
        if S['lvl'] == 1:
            m.L = copy.deepcopy(M.LV[1])
            if 'barbed' in gear: w = list(m.L['Tamsin']['bow']); w[3] += 1; m.L['Tamsin']['bow'] = tuple(w)
            if 'holy symbol' in gear: w = list(m.L['Pip']['flame']); w[2] += 1; m.L['Pip']['flame'] = tuple(w); m.L['Pip']['frange'] = 18
        if os.environ.get('WEAP'):
            m.L = copy.deepcopy(m.L); gt = lambda n: ' '.join(json.dumps(h) for h in r['heroes'] if isinstance(h, dict) and h.get('name') == n).lower()
            up = lambda g: bool(re.search(r'masterwork|\+1 (to )?hit|plus 1 to hit|\+1/\+1', g))
            k = int(os.environ['WEAP'])
            if S['lvl'] == 2 and up(gt('Tamsin')): w = list(m.L['Tamsin']['bow']); w[0] += k; m.L['Tamsin']['bow'] = tuple(w)
            if up(gt('Hilda')) and S['lvl'] == 2: w = list(m.L['Hilda']['w']); w[0] += k; m.L['Hilda']['w'] = tuple(w)
            if S['lvl'] == 3 and 'wand of magic missiles' in gt('Sereth'): m.L['Sereth'] = dict(m.L['Sereth']); m.L['Sereth']['bolt'] = (m.L['Sereth']['bolt'][0], 1, 10, m.L['Sereth']['bolt'][3] + 2)
        for h in r['heroes']:
            nm = h['name']
            if nm not in m.H: continue
            u = m.H[nm]; u.max = num(h.get('max'), u.max); u.hp = num(h.get('hp'), u.max); u.ac = num(h.get('ac'), u.ac)
            if u.hp <= 0: u.hp = 1
            for a in ('succ','fail'):
                if not hasattr(u, a): setattr(u, a, 0)
            sl = h.get('slots') or {}
            m.slots[nm] = sum(num(v) for v in sl.values()) if isinstance(sl, dict) else num(sl)
            m.pots[nm] = num(h.get('potions'), 0)
        unl = ' '.join(json.dumps(h.get('abilities_unused') or h.get('unused') or h.get('unused_abilities') or '') for h in r['heroes'] if isinstance(h, dict)).lower()
        if len(unl.replace('"', '').strip()) > 4:     # carry spent once-a-mission abilities from the real start
            if 'channel' not in unl and 'spark' not in unl: m.used.add('spark')
            if 'second wind' not in unl: m.used.add('wind')
            if 'surge' not in unl: m.used.add('surge')
            if 'healer' not in unl: m.healer.update(m.H)
        m.hm_keep = any(isinstance(h, dict) and h.get('name') == 'Tamsin' and 'mark' in json.dumps(h.get('effects') or '').lower() for h in r['heroes'])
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
        rt = real_taken(r, f); rd = num((r.get('end') if isinstance(r.get('end'), dict) else {}).get('drops'))
        if S is None:
            print(f"{f['c']} {f['step']} {f['fid']} {r['name'][:30]:30s} SKIP {why}"); continue
        out = sim(f, S, N)
        st = sum(x for x, _ in out) / len(out); sd = sum(y for _, y in out) / len(out)
        pct = sum(1 for x, _ in out if x <= rt) / len(out)
        rows.append((f, rt, rd, st, sd, pct, S)); S.setdefault('default', False)
        print(f"{f['c']} {f['step']} {f['fid']} {r['role'][:3]} {r['name'][:28]:28s} foes real/sim {S['nreal']}/{S['nsim']} | taken real {rt:3d} sim {st:5.1f} (real at {pct:4.0%}) | drops real {rd} sim {sd:.2f}{' (default squares)' if S.get('default') else ''}", flush=True)
    json.dump([dict(c=f['c'], step=f['step'], fid=f['fid'], role=f['r']['role'], mod=f['mod'], rt=rt, rd=rd, st=st, sd=sd, pct=pct, dflt=S.get('default',False), nreal=S['nreal'], nsim=S['nsim']) for f, rt, rd, st, sd, pct, S in rows], open(os.environ.get('OUT','replay2_out.json'), 'w'), indent=0)
