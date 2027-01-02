"""Every four-hero party from the six, on the recorded hero level 2 fights (2 Jan 2027, Joe: "run simulator with different combinations of the 6 heroes").
Each map's two fights are started from a recorded fight's own foes, squares and board; the heroes are swapped for the chosen four, fresh (full hit points,
slots and abilities, the sheet and kit each hero carried in the records). Table play, N plays a fight. One map a run:
    RMAP=ridge RSTEP=1.3 PYTHONPATH=. CAL=cal2.json CUR=curves2.json N=200 python3 combos.py OLD_F1.jsonl NEW_F1.jsonl OLD_F2.jsonl   -> one JSON line"""
import os, sys, json, copy, itertools, collections
import habitwalk as HW
B = HW.B; RP = HW.RP; RW = HW.RW
def play_on(s):
    while not s.over:
        u = s.unit(s.order[s.ti])
        if u.side == 'f':
            if u.alive: s.foe_turn(u)
        elif u.down: s.death_save(u)
        else: u.dodge = False; u.shield = False; u.acdrop = 0; u.tpos = u.pos; u.steady = False; B.table(s, u)
        if not s.check_over(): s.advance()
N = int(os.environ.get('N', 200)); ALL = ['Hilda', 'Brannoc', 'Pip', 'Corin', 'Tamsin', 'Sereth']      # front to back: who takes the squares nearest the foes
def fights(p, fid=None):
    return [e for e in (json.loads(l) for l in open(p) if l.strip()) if isinstance(e, dict) and e.get('type') == 'fight' and str(e.get('step')) == RP.RSTEP and (fid is None or e.get('fight') == fid)]
oldf1, newf1, oldf2 = HW.ARGS[:3]
TPL = {}
for p in (oldf1, newf1):
    for e in fights(p, 'F1') or fights(p):
        for h in e['heroes']:
            if h['name'] not in TPL and h.get('hp') == h.get('max'): TPL[h['name']] = copy.deepcopy(h)
assert len(TPL) == 6, sorted(TPL)
CUR = [None]; C = collections.Counter(); _hf = B.State.hurt_foe; _hh = B.State.hurt_hero
def hf(s, f, n, *a, **k):
    hp = max(f.hp, 0); r = _hf(s, f, n, *a, **k); u = s.unit(s.order[s.ti])
    if u.side == 'h': C[CUR[0], 'dealt ' + u.name] += hp - max(f.hp, 0)
    return r
def hh(s, h, n, *a, **k):
    hp = max(h.hp, 0); r = _hh(s, h, n, *a, **k); C[CUR[0], 'taken ' + h.name] += hp - max(h.hp, 0); return r
B.State.hurt_foe = hf; B.State.hurt_hero = hh
out = {}
for fid, src in (('F1', oldf1), ('F2', oldf2)):
    e0 = (fights(src, fid) or fights(src))[0]; fi = 0 if fid == 'F1' else 1; nf = RP.NAMEFN[fi]
    fsq = [nf(f['square']) for f in e0['foes'] if f.get('square')]; hsq = [h['square'] for h in e0['heroes']]
    hsq.sort(key=lambda q: min(B.cheb(nf(q), p) for p in fsq))
    for party in itertools.combinations(ALL, 4):
        e = copy.deepcopy(e0); e['heroes'] = []; e['turns'] = []; e['initiative'] = {}
        for nm, q in zip(party, hsq): h = copy.deepcopy(TPL[nm]); h['square'] = q; e['heroes'].append(h)
        su = RP.setup(e); key = fid + ' ' + '+'.join(party); CUR[0] = key
        for k in range(N):
            if not hasattr(RP, '_start_fn'): RW.start(e, su)
            s = RP._start_fn(e, su, 7919 * (k + 1))      # its own dice stream, initiative included
            if not s.check_over(): play_on(s)
            C[key, 'hp'] += s.stats['hp']; C[key, 'falls'] += s.stats['drops']; C[key, 'rounds'] += s.round; C[key, 'lost'] += bool(s.lost); C[key, 'n'] += 1
            for kk, v in s.stats.items():
                if kk.startswith('down '): C[key, 'fell ' + kk[5:]] += v
print(json.dumps([[list(k), v] for k, v in C.items()]))
