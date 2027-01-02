# One fight, real against the simulator, in the detail the test routine (v12/author/test-routine.md part D) asks for:
# by round, by hero, who the heroes hit (leader or the rest), who the foes went for, healing, falls.
# python3 fight_audit.py <records.jsonl> <step> <module> <fight> [n]      (records: one or more runs of the same fight; the first is the start used)
# env: PYTHONPATH=. CAL=cal2.json CUR=curves2.json   OPTS='{"switch":1}' to try a switch
import sys, os, json, random, collections, oldtab
V12 = os.path.join(os.path.dirname(os.path.abspath(oldtab.__file__)), '..', '..', 'v12', 'maps')
oldtab.page = lambda commit, slug, lv, h=4: (open(os.path.join(V12, f'{slug}-rating-{lv}-{h}.md')).read() if os.path.exists(os.path.join(V12, f'{slug}-rating-{lv}-{h}.md')) else None)
import replayE as R, mapsim as M, mirror as MI
M.OPT.update(json.loads(os.environ.get('OPTS', '{}')))
path, step, mod, fid = sys.argv[1:5]; N = int(sys.argv[5]) if len(sys.argv) > 5 else 800
H = ['Hilda', 'Pip', 'Tamsin', 'Sereth']; RMAX = 8
recs = [x for x in (json.loads(l) for l in open(path)) if x.get('fight') == fid]
C = collections.Counter
def blank(): return dict(dealt=C(), lead=C(), lost=C(), att=C(), atth=C(), heal=C(), falls=C(), rounds=0, stand=C())
# ---- real
def real_one(r):
    L = blank(); hp = {x['token']: x['hp'] for x in r['foes']}; lead = r['foes'][0]['token']; hh = {h['name']: h['hp'] for h in r['heroes']}
    L['rounds'] = (r.get('end') or {}).get('rounds') or max(int(t.get('round') or 1) for t in r['turns'])
    for t in r.get('turns') or []:
        k = min(max(int(t.get('round') or 1), 1), RMAX); w = t.get('who'); tg = t.get('target'); d = t.get('damage') or 0
        if w not in H and tg in H:
            n = 2 if (w == lead and 'two' in str(t.get('action')).lower()) else 1
            if t.get('hit') is not None or d: L['att'][k] += n; L['atth'][(tg, k)] += n
            b = hh[tg]; L['lost'][(tg, k)] += d if os.environ.get('GROSSLOST') else min(d, b); hh[tg] = max(0, b - d)      # 2 Jan 2027: the real side counted damage past 0 (overkill) while both engines stop at 0; now like for like (GROSSLOST=1: the old count)
            if b > 0 and hh[tg] == 0: L['falls'][k] += 1
        elif w in H and tg in hp:
            x = min(d, max(hp[tg], 0)); L['dealt'][(w, k)] += x; L['lead'][k] += x * (tg == lead); hp[tg] -= d
        elif tg in hp and d: hp[tg] -= d
        if (t.get('healing') or 0) > 0 and tg in hh: L['heal'][k] += t['healing']; hh[tg] += t['healing']
        L['stand'][k] = sum(1 for v in hp.values() if v > 0)
    return L
RL = [real_one(r) for r in recs]
# ---- simulator, from the first record's start
MI.PLAYED['Z'] = 'x'; r = recs[0]
f = {'c': 'ZA', 'step': step, 'mod': mod, 'fid': fid, 'nth': 1, 'r': r, 'bought': '', 'raise': 0}
S, why = R.setup(f); S = MI.fix_foes(f, S); hs = MI.hero_squares(f, S); fo = MI.real_order(f, S)
import importlib
CHAL = getattr(importlib.import_module(mod), 'MAP', {}).get(fid, {}).get('challenge')
LOG = None; CUR = [None]
_hh, _hf, _fa, _heal = M.Mission.hurt_hero, M.Mission.hurt_foe, M.Mission.foe_attack, M.Mission.heal
def hh(s, h, n, crit=False):
    b = h.hp; out = _hh(s, h, n, crit); k = min(s.st['rounds'], RMAX); LOG['lost'][(h.name, k)] += b - h.hp
    if b > 0 and h.hp <= 0: LOG['falls'][k] += 1
    return out
def hf(s, fo_, n):
    b = fo_.hp; out = _hf(s, fo_, n); k = min(s.st['rounds'], RMAX); x = b - max(fo_.hp, 0); LOG['dealt'][(CUR[0], k)] += x; LOG['lead'][k] += x * (fo_.num == 1)
    return out
def fa(s, f_, h_):
    k = min(s.st['rounds'], RMAX); LOG['att'][k] += 1; LOG['atth'][(h_.name, k)] += 1; return _fa(s, f_, h_)
def hl(s, h, n):
    b = max(h.hp, 0); out = _heal(s, h, n); LOG['heal'][min(s.st['rounds'], RMAX)] += max(h.hp, 0) - b; return out
M.Mission.hurt_hero, M.Mission.hurt_foe, M.Mission.foe_attack, M.Mission.heal = hh, hf, fa, hl
for nm in H:
    def wrap(orig, nm=nm):
        def w(s, h):
            CUR[0] = nm; out = orig(s, h); CUR[0] = None; return out
        return w
    setattr(M.Mission, 'act_' + nm, wrap(getattr(M.Mission, 'act_' + nm)))
random.seed(11); SL = []
for _ in range(N):
    LOG = blank(); m = M.Mission(r.get('mode') or 'Normal', S['lvl'], 4); MI.start(f, S, m); m.force_order = fo
    if CHAL and not M.OPT.get('nochal'): m.chal = dict(CHAL)       # the fight's own objective (a lever to reach, a foe to beat first): the mirror's start leaves it out
    st = m.fight(S['b'], hs, S['fs']); LOG['rounds'] = st['rounds']
    for k, v in enumerate(st.get('alive', []), 1): LOG['stand'][min(k, RMAX)] = v
    SL.append(LOG)
def avg(Ls, key, k): return sum(L[key][k] for L in Ls) / len(Ls)
def row(Ls, k):
    dealt = {h: avg(Ls, 'dealt', (h, k)) for h in H + [None]}; tot = sum(dealt.values())
    return dict(dealt=tot, by={h: dealt[h] for h in H}, lead=avg(Ls, 'lead', k), lost=sum(avg(Ls, 'lost', (h, k)) for h in H), att=avg(Ls, 'att', k), at={h: avg(Ls, 'atth', (h, k)) for h in H}, heal=avg(Ls, 'heal', k), falls=avg(Ls, 'falls', k))
out = {'fight': fid, 'name': r.get('name'), 'runs': len(recs), 'rounds': {'real': sum(L['rounds'] for L in RL) / len(RL), 'sim': sum(L['rounds'] for L in SL) / N}, 'real': {}, 'sim': {}}
print(f"{fid} {str(r.get('name'))[:60]} | real runs {len(recs)} | rounds real {out['rounds']['real']:.1f} sim {out['rounds']['sim']:.1f} | foes {[(s[0]['name'][:12], s[0]['hp']) for s in S['fs']][:2]} x{len(S['fs'])}")
print(' rnd | heroes dealt (H/P/T/S)                 at leader | heroes lost | foe attacks at H/P/T/S          | healed | falls      [real // sim]')
T = {'real': collections.Counter(), 'sim': collections.Counter()}
for k in range(1, RMAX + 1):
    a, b = row(RL, k), row(SL, k); out['real'][k] = a; out['sim'][k] = b
    fm = lambda x: f"{x['dealt']:5.1f} ({'/'.join('%.0f' % x['by'][h] for h in H):>11}) ld {x['lead']:4.1f} | {x['lost']:5.1f} | {x['att']:4.1f} ({'/'.join('%.1f' % x['at'][h] for h in H)}) | {x['heal']:5.1f} | {x['falls']:.2f}"
    if a['dealt'] + b['dealt'] + a['lost'] + b['lost'] > 0.2: print(f"  {k}  R {fm(a)}\n     S {fm(b)}")
    for nm, x in (('real', a), ('sim', b)):
        for q in ('dealt', 'lead', 'lost', 'att', 'heal', 'falls'): T[nm][q] += x[q]
        for h in H: T[nm]['at_' + h] += x['at'][h]; T[nm]['by_' + h] += x['by'][h]
for nm in ('real', 'sim'): print(' TOTAL', nm, {q: round(v, 2 if q == 'falls' else 1) for q, v in T[nm].items()})
out['total'] = {nm: dict(T[nm]) for nm in T}
if os.environ.get('OUT'): open(os.environ['OUT'], 'a').write(json.dumps(out, default=str) + '\n')
