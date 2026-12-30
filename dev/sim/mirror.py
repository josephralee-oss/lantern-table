# Mirror replays: each real fight restarted in the sim with the exact start (hero squares by name, HP, slots, potions,
# spent abilities, weapon upgrades, Hunter's Mark) and the real turn order; the sim then plays its own moves.
import os, sys, json, re, copy, random, collections
import replayE as R, mapsim as M
HE = ('Hilda', 'Tamsin', 'Pip', 'Sereth')
def real_order(f, S):
    T = [t for t in (f['r'].get('turns') or []) if isinstance(t, dict)]
    lead = str(S['fs'][0][0].get('name', '')).lower() if S['fs'] else ''
    rf = [x for x in (f['r'].get('foes') or []) if isinstance(x, dict)]
    ltok = str(rf[0].get('token')) if rf and len(rf) > 1 and rf[0].get('name') != rf[1].get('name') else None
    out = []
    for t in T:
        if re.sub(r'[^0-9.]', '', str(t.get('round'))) not in ('1', '1.0'): continue   # 'R1' as well as 1
        w = str(t.get('who', ''))
        if re.search(r'reaction|free swing|concentration|death save', w.lower()): continue   # not a turn in the order
        if t.get('kind') not in (None, 'turn'): continue   # the fixed record form marks reactions, free swings and saves
        k = next((h for h in HE if w.startswith(h)), None)
        if k is None and w.strip(' ,') in ('H','P','T','S'): k = {'H':'Hilda','P':'Pip','T':'Tamsin','S':'Sereth'}[w.strip(' ,')]
        if k is None:
            tk = re.search(r'\bM\d+\b', w)   # a foe token in the row decides it: only the leader's token is the leader
            if tk and ltok: k = 'leader' if tk.group(0) == ltok else 'followers'
            else: k = 'leader' if lead and (lead.split()[-1] in w.lower() or (ltok and re.search(r'\b%s\b' % ltok, w))) else 'followers'
        if k not in out: out.append(k)
    io = (f['r'].get('initiative') or {}).get('order') if isinstance(f['r'].get('initiative'), dict) else None
    if (len([k for k in out if k in HE]) < 4) and io:
        o2 = []
        for w in io:
            w = str(w); k = next((h for h in HE if w.startswith(h)), None)
            if k is None:   # by token (M1) or by the leader's name; a plural name ('imps', 'swarms') is the followers
                lw = lead.split()[-1] if lead else ''
                k = 'leader' if (ltok and re.search(r'\b%s\b' % ltok, w)) or (lw and lw in w.lower() and not w.lower().endswith(lw + 's')) else 'followers'
            if k not in o2: o2.append(k)
        if len([k for k in o2 if k in HE]) == 4: out = o2
    return out
def gear_of(f, nm):
    return ' '.join(json.dumps(h) for h in f['r']['heroes'] if isinstance(h, dict) and h.get('name') == nm).lower() + ' ' + (f['bought'] if nm == 'any' else '')
def start(f, S, m):
    r = f['r']; m.L = copy.deepcopy(m.L)
    up = lambda g: bool(re.search(r'masterwork|\+1 (to )?hit|plus 1 to hit|\+1/\+1', g))
    for nm in HE:
        if nm not in m.H: continue
        g = gear_of(f, nm)
        if nm == 'Tamsin':
            b = list(m.L['Tamsin']['bow'])
            if up(g): b[0] += 1
            if 'barbed' in g or 'barbed' in f['bought']: b[3] += 1
            m.L['Tamsin']['bow'] = tuple(b)
        if nm == 'Hilda' and up(g) and 'w' in m.L['Hilda']: w = list(m.L['Hilda']['w']); w[0] += 1; m.L['Hilda']['w'] = tuple(w)
        if nm == 'Sereth' and re.search(r'fire bolt (\+|plus )1|focusing wand', g):
            b = list(m.L['Sereth']['bolt']); b[-1] += 1; m.L['Sereth']['bolt'] = tuple(b)
        if nm == 'Pip' and re.search(r'sacred flame (\+|plus )1|holy symbol', g):
            n_, sd, fl = m.L['Pip']['flame']; m.L['Pip']['flame'] = (n_, sd, fl + 1); m.L['Pip']['frange'] = 18
    for h in r['heroes']:
        if not isinstance(h, dict) or h.get('name') not in m.H: continue
        u = m.H[h['name']]; u.max = R.num(h.get('max'), u.max); u.hp = max(1, R.num(h.get('hp'), u.max)); u.ac = R.num(h.get('ac'), u.ac)
        for a in ('succ', 'fail'): setattr(u, a, 0)
        sl = h.get('slots') or {}; m.slots[h['name']] = sum(R.num(v) for v in sl.values()) if isinstance(sl, dict) else R.num(sl)
        pv = h.get('potions')
        if isinstance(pv, list): m.pots[h['name']] = sum((int(re.search(r'x\s*(\d+)', str(x)).group(1)) if re.search(r'x\s*(\d+)', str(x)) else 1) for x in pv if re.search(r'(?i)heal|^\s*14\b', str(x)))
        else: m.pots[h['name']] = R.num(pv, 0)
    unl = ' '.join(json.dumps(h.get('abilities_unused') or h.get('unused') or h.get('unused_abilities') or '') for h in r['heroes'] if isinstance(h, dict)).lower()
    if len(unl.replace('"', '').strip()) > 4:
        if 'channel' not in unl and 'spark' not in unl: m.used.add('spark')
        if 'second wind' not in unl: m.used.add('wind')
        if 'surge' not in unl: m.used.add('surge')
        if 'healer' not in unl: m.healer.update(m.H)
    m.warding = bool(re.search(r'warding(?! flare)', unl))      # 30 Dec: the Warding pick, when the real Sereth has it unused: one Shield with no slot
    # 30 Dec: Burning Hands is a pick (upgrade pool 4 or level-up 5), not a spell every Sereth has. In a replay he casts it only if his sheet shows it: the spell card (S7), or a scroll (once, no slot).
    _ser = ' '.join(json.dumps(h) for h in r['heroes'] if isinstance(h, dict) and h.get('name') == 'Sereth').lower()
    m.burn = 'known' if re.search(r'\bs7\b|annotated spellbook|burning hands(?! scroll)(?<!scroll of burning hands)', _ser) and not re.search(r'scroll of burning hands', _ser) else ('scroll' if 'scroll of burning hands' in _ser else None)
    m.hm_keep = any(isinstance(h, dict) and h.get('name') == 'Tamsin' and 'mark' in json.dumps(h.get('effects') or '').lower() for h in r['heroes'])
    m.marks = max(0, m.marks - (f['nth'] - 1)); m.fightno = f['nth'] - 1
    m.prestrike = bool(r.get('first_strike')) and str(r.get('first_strike')) in HE
    m.chal = None; m.wallpick = 'shield wall' in json.dumps(r['heroes']).lower()
def hero_squares(f, S):
    by = {h.get('name'): q for h, q in zip([h for h in f['r']['heroes'] if isinstance(h, dict)], S['H'])}
    return [by.get(n) for n in M.ORDER if n in by]
def real_drops(f):
    e = f['r'].get('end') if isinstance(f['r'].get('end'), dict) else {}
    return R.num(e.get('drops'), 0)
def mirror(f, N=400, order=True, byname=True):
    S, _ = R.setup(f)
    if S is None or S.get('default'): return None
    hs = hero_squares(f, S) if byname else S['H']
    if None in hs: return None
    fo = real_order(f, S) if order else None
    random.seed(9); T = []; D = []
    for _ in range(N):
        m = M.Mission('Normal', S['lvl'], 4); start(f, S, m); m.force_order = fo
        res = m.fight(S['b'], hs, S['fs']); T.append(res.get('gross', res['taken'])); D.append(res['drops'])
    rt = R.real_taken(f['r'], f); rd = real_drops(f)
    pct = (sum(1 for x in T if x < rt) + 0.5 * sum(1 for x in T if x == rt)) / N
    return dict(c=f['c'], step=f['step'], fid=f['fid'], mod=f['mod'], rt=rt, st=sum(T) / N, rd=rd, sd=sum(D) / N,
                pct=pct, pd=sum(1 for x in D if x <= rd) / N, order=fo, swapped=(hs != S['H']))
if __name__ == '__main__':
    M.OPT.update({k: True for k in os.environ.get('SIMOPT', '').split(',') if k})
    F = [f for f in R.load() if f['mod']]
    out = []
    for f in F:
        x = mirror(f, int(os.environ.get('N', 400)), order=not os.environ.get('NOORDER'), byname=not os.environ.get('OLDSQ'))
        if x: out.append(x)
    json.dump(out, open(os.environ.get('OUT', 'mirror.json'), 'w'))
    n = len(out)
    print('fights', n, '| HP taken real %.1f sim %.1f | drops real %.2f sim %.2f' % (sum(x['rt'] for x in out) / n, sum(x['st'] for x in out) / n, sum(x['rd'] for x in out) / n, sum(x['sd'] for x in out) / n))
    print('real result inside the sim middle 80%%: %.0f%% (should be about 80%%) | real below sim 10th: %.0f%% | above 90th: %.0f%% | mean percentile %.2f' % (
        100 * sum(1 for x in out if .1 <= x['pct'] <= .9) / n, 100 * sum(1 for x in out if x['pct'] < .1) / n, 100 * sum(1 for x in out if x['pct'] > .9) / n, sum(x['pct'] for x in out) / n))

# 25 Dec: the C and D batches played the tables of commit c1d2004 (scored against what the records say); replay those, not the E tables.
import oldtab as _O, importlib as _il
PLAYED = {'C': 'c1d2004', 'D': 'c1d2004', 'H': 'e3df8ae', 'J': '66546cc', 'K': 'd4ffd90'}
def fix_foes(f, S):
    if S is None or f['c'][0] not in PLAYED or f['mod'] not in _O.SLUG: return S
    lv = 1 if f['step'] in ('1.1', '1.2') else 2 if f['step'] in ('1.3', '2.1') else 3 if f['step'] in ('2.2', '2.3') else 4
    t = _O.page(PLAYED[f['c'][0]], _O.SLUG[f['mod']], lv)
    if t is None: return S
    r = _O.row(t, f['fid'], R.num(f['r'].get('rating') or 1000, 1000) + f.get('raise', 0))   # the row Lantern read: party rating + step raise
    if r is None: return S
    new = _O.flat(r)
    if not new: return S
    old = list(S['fs']); MAP = _il.import_module(f['mod']).MAP; dflt = MAP[f['fid']].get('foes') or []
    out = []
    for i, spec in enumerate(new):
        base = dict(old[min(i, len(old) - 1)][0]) if old else {}
        if i > 0 and len(old) > 1 and i >= len(old): base = dict(old[-1][0])
        base.update(spec)
        if i < len(old): sq = old[i][1]
        else:
            used = {q for _, q in out} | set(S['H'])
            sq = next((q for q in dflt if q not in used), None)
            if sq is None: continue
        out.append((base, sq))
    S = dict(S); S['fs'] = out; S['nsim'] = len(out); return S
_setup0 = R.setup
def _setup(f):
    S, why = _setup0(f)
    return fix_foes(f, S), why
R.setup = _setup
