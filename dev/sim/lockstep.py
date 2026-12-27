# Lockstep mirror: walk each real fight turn by turn. Before each real turn, ask the sim what it would do from the very same
# board (a copy), then play the real turn so both stay in step. Reports where the sim's choice differs from the real one.
import os, sys, re, json, copy, random, collections
import replayE as R, mapsim as M, mirror as MI
HE = MI.HE; COLS = 'ABCDE'
REC = {}
def rec(k, v): REC.setdefault(k, []).append(v)
_hf, _fa, _he, _tg = M.Mission.hurt_foe, M.Mission.foe_attack, M.Mission.heal, M.Mission.target
def hf(s, f, n): rec('hurt', f.num); return _hf(s, f, n)
def fa(s, f, h): rec('att', h.name); return _fa(s, f, h)
def he(s, h, n): rec('heal', h.name); return _he(s, h, n)
def tg(s, pool=None):
    r = _tg(s, pool); rec('target', r.num if r else None); return r
M.Mission.hurt_foe, M.Mission.foe_attack, M.Mission.heal, M.Mission.target = hf, fa, he, tg
def conv_fn(b):
    fa_ = {face: (x0, y0) for face, x0, y0 in b.tiles}
    inv = {v: k for k, v in fa_.items()}
    def to_sq(q):
        try:
            q = str(q).split('(')[0].split('/')[0].strip()
            if not q or q == 'None': return None
            parts = q.split()
            if len(parts) == 1 and len(fa_) == 1: parts = [list(fa_)[0], parts[0]]
            face, cell = parts[0], parts[1][:2]
            if face not in fa_ or cell[0] not in COLS or not cell[1].isdigit(): return None
            return b.name(fa_, f'{face} {cell}')
        except Exception: return None
    def name(p):
        if p is None or p not in b.owner: return None
        x0, y0 = b.owner[p]; return f'{inv[(x0, y0)]} {COLS[p[0] - x0]}{p[1] - y0 + 1}'
    return to_sq, name
def kind_real(a):
    a = a.lower()
    for k, ws in (('sleep', ['sleep']), ('heal', ['cure', 'healing word', 'potion', 'spark', 'healer', 'kit', 'goodberr', 'second wind']),
                  ('bless', ['bless']), ('mark', ["hunter's mark", 'hunters mark']), ('shield', ['shield']), ('move', ['dash', 'move only', 'moves'])):
        if any(w in a for w in ws): return k
    return 'attack'
def run(f, show=False):
    S, _ = R.setup(f)
    if S is None or S.get('default') or not hasattr(S['b'], 'tiles'): return None
    hs = MI.hero_squares(f, S)
    if None in hs: return None
    to_sq, name = conv_fn(S['b'])
    keep = dict(M.OPT); random.seed(1); m = M.Mission('Normal', S['lvl'], 4); MI.start(f, S, m); m.force_order = MI.real_order(f, S); m.prestrike = False
    m.fight(S['b'], hs, S['fs'], cap=0)
    for u in m.F: u.alive = True
    for nm, q in zip([x for x in M.ORDER if x in m.H], hs): m.H[nm].pos = q
    m.st = dict(taken=0, drops=0, wipes=0, rounds=1, contact=None)
    tok = {}
    for i, x in enumerate([x for x in f['r']['foes'] if isinstance(x, dict)]):
        if i < len(m.F): tok[str(x.get('token'))] = m.F[i]; tok.setdefault(str(x.get('name', '')).lower(), m.F[i])
    def foe_of(text):
        t = str(text or '')
        mm = re.search(r'\b([MB]\d+)\b', t)
        if mm and mm.group(1) in tok: return tok[mm.group(1)]
        for k, u in tok.items():
            if len(k) > 3 and k in t.lower() and not k.startswith('m'): return u
        return None
    rows = []
    for t in [t for t in (f['r'].get('turns') or []) if isinstance(t, dict)]:
        w = str(t.get('who', '')); rd = R.num(t.get('round'), 1); m.st['rounds'] = rd
        hero = next((h for h in HE if w.startswith(h)), None)
        unit = m.H.get(hero) if hero else (foe_of(w) or None)
        if unit is None:
            if not hero:   # foe named only by kind: pick the live foe standing on 'from'
                fq = to_sq(t.get('from')); unit = next((u for u in m.F if u.alive and u.pos == fq), None)
            if unit is None: continue
        fq = to_sq(t.get('from'))
        if fq and fq in S['b'].sq: unit.pos = fq
        # ---- ask the sim, on a copy
        REC.clear()
        if (hero and not unit.down) or (not hero and unit.alive and not unit.asleep):
            c = copy.deepcopy(m, {id(m.B): m.B}); cu = c.H[hero] if hero else c.F[m.F.index(unit)]
            sl0 = sum(c.slots.values()); us0 = set(c.used); c.actor = cu
            try:
                if hero: getattr(c, 'act_' + hero)(cu)
                else: c.foe_turn(cu)
            except Exception as e: REC['err'] = [str(e)]
            simto = name(cu.pos); simt = REC.get('att', [None])[0] if not hero else (REC.get('hurt') or REC.get('target') or [None])[0]
            simk = 'heal' if REC.get('heal') else ('sleep' if any(x.startswith('sleep') for x in set(c.used) - us0) else ('spell' if sum(c.slots.values()) < sl0 else 'attack'))
        else:
            simto = simt = simk = None
        # ---- the real turn
        rto = to_sq(t.get('to')) or unit.pos
        res = str(t.get('result', '')).lower(); act = str(t.get('action', ''))
        rt_hero = next((h for h in HE if h in str(t.get('target', ''))), None)
        rt_foe = foe_of(t.get('target')) if hero else None
        row = dict(c=f['c'], step=f['step'], fid=f['fid'], mod=f['mod'], rd=rd, who=hero or ('leader' if unit.num == 1 else 'follower'),
                   side='hero' if hero else 'foe', real_to=name(rto), sim_to=simto, real_from=name(unit.pos),
                   real_t=(rt_foe.num if rt_foe else None) if hero else rt_hero, sim_t=simt, real_k=kind_real(act) if hero else ('attack' if rt_hero else 'move'), sim_k=simk if hero else ('attack' if simt else 'move'))
        if not hero:
            dd, _ = S['b'].paths(unit.pos, {f2.pos for f2 in m.F if f2.alive and f2 is not unit})
            def reach(h):
                return min([dd[p] for p in dd if S['b'].adjacent(p, h.pos)] + [0 if S['b'].adjacent(unit.pos, h.pos) else 99])
            row['near'] = {h.name: [M.cheb(unit.pos, h.pos), reach(h)] for h in m.H.values() if not h.down}
        rows.append(row)
        if show: print(row)
        # apply the real result
        if rto in S['b'].sq: unit.pos = rto
        v = t.get('total'); v = R.num(v) if v is not None and R.num(v) > 0 else None
        if hero and rt_foe is not None and 'miss' not in res and v and row['real_k'] == 'attack':
            rt_foe.hp -= v
        if hero and rt_foe is not None and re.search(r'kill|dead|beaten|defeated|destroyed|drops|down\b', res): rt_foe.alive = False
        if hero and rt_foe is not None and rt_foe.hp <= 0: rt_foe.alive = False
        if hero and row['real_k'] == 'sleep':
            for k in re.findall(r'\b(M\d+)\b[^,;]*?asleep', str(t.get('result', ''))):
                if k in tok: tok[k].asleep = True
        if not hero and rt_hero and 'miss' not in res and v:
            h = m.H[rt_hero]; h.hp -= v
            if h.hp <= 0: h.hp = 0; h.down = True
        if hero and row['real_k'] == 'heal' and v:
            th = next((h for h in HE if h in str(t.get('target', ''))), hero); m.H[th].hp = min(m.H[th].max, m.H[th].hp + v); m.H[th].down = False
    return rows
if __name__ == '__main__':
    M.OPT.update({k: True for k in os.environ.get('SIMOPT', '').split(',') if k})
    F = [f for f in R.load() if f['mod']]
    out = []
    for f in F:
        r = run(f)
        if r: out += r
    json.dump(out, open(os.environ.get('OUT', 'lockstep.json'), 'w'))
    print('turns', len(out), 'fights', len({(x['c'], x['step'], x['fid']) for x in out}))
