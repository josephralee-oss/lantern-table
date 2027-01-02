# Each hero's attack rolls, hit rate and damage, real against the moves engine playing on from the table's round 1 board. 2 Jan 2027.
# RMAP=ridge RSTEP=1.3 FIGHT=F1 K=60 PYTHONPATH=. CAL=cal2.json CUR=curves2.json python3 heroclock.py <records>
import os, sys, json, collections
import fromround as FR
HW = FR.HW; B = HW.B; RP = HW.RP
C = collections.Counter(); R = collections.Counter(); _att = B.State.attack; _hf = B.State.hurt_foe
cur = [None]
def att(s, h, f, bonus, ranged=False, adv=0):
    r = _att(s, h, f, bonus, ranged, adv); g = 'r1' if s.round == 1 else 'r2+'
    C[h.name, g, 'rolls'] += 1; C[h.name, g, 'hits'] += r > 0; C[h.name, g, 'adv'] += s.lastadv > 0 if hasattr(s, 'lastadv') else 0; C[h.name, g, 'dis'] += getattr(s, 'lastadv', 0) < 0; C[h.name, g, 'need'] += max(2, min(20, f.ac - bonus)); return r
def hf(s, f, n, *a, **k):
    hp = max(f.hp, 0); r = _hf(s, f, n, *a, **k); u = s.unit(s.order[s.ti])
    if u.side == 'h': g = 'r1' if s.round == 1 else 'r2+'; C[u.name, g, 'dmg'] += hp - max(f.hp, 0); C[u.name, g, 'raw'] += n
    return r
B.State.attack = att; B.State.hurt_foe = hf
_do = B.do
def do(s, h, opt): C[h.name, 'r1' if s.round == 1 else 'r2+', 'turns'] += 1; return _do(s, h, opt)
B.do = do
n = nr = 0; names = []
for f in HW.ARGS:
    for l in open(f):
        e = json.loads(l)
        if e.get('type') != 'fight' or str(e.get('step')) != RP.RSTEP or (os.environ.get('FIGHT') and e.get('fight') != os.environ['FIGHT']): continue
        su = RP.setup(e); e['_id'] = f; names = [h['name'] for h in e['heroes']]; party = set(names); nr += 1; hp = {x['token']: x['hp'] for x in e['foes']}; seen = set()
        for t in e['turns']:
            g = 'r1' if int(t['round']) == 1 else 'r2+'; w = t.get('who')
            if w in party and t.get('kind') == 'turn':
                if (t['round'], w) not in seen: seen.add((t['round'], w)); R[w, g, 'turns'] += 1
                d20 = t.get('d20') or []
                if d20 and t.get('target') in hp:
                    two = len(d20) >= 2 and ('advantage' in str(t.get('action')).lower() + str(t.get('result')).lower())
                    R[w, g, 'rolls'] += 1 if two else len(d20); R[w, g, 'hits'] += bool(t.get('hit')) if (two or len(d20) == 1) else min(len(d20), 1 if t.get('hit') else 0); R[w, g, 'adv'] += two
            if t.get('target') in hp and (t.get('damage') or 0) > 0:
                dd = min(t['damage'], max(hp[t['target']], 0)); hp[t['target']] -= t['damage']
                if w in party: R[w, g, 'dmg'] += dd; R[w, g, 'raw'] += t['damage']
        for k in range(int(os.environ.get('K', 60))):
            s, _, _ = HW.walk(e, su, stop=1); HW.SEED[0] += 1; B.R.seed(HW.SEED[0]); s.over = False; s.round = 1; s.ti = 0
            if not s.check_over(): FR.play_on(s)
            n += 1
print('| Hero | Rounds | Turns a fight: real, engine | Attack rolls a turn | Hit rate | Damage a hit (rolled) | Foe hit points off a turn |'); print('|---|---|---|---|---|---|---|')
for nm in names:
    for g in ('r1', 'r2+'):
        r = lambda k: R[nm, g, k]; c = lambda k: C[nm, g, k]
        print(f"| {nm} | {g} | {r('turns') / nr:.1f}, {c('turns') / n:.1f} | {r('rolls') / max(1, r('turns')):.2f}, {c('rolls') / max(1, c('turns')):.2f} | {100 * r('hits') / max(1, r('rolls')):.0f}%, {100 * c('hits') / max(1, c('rolls')):.0f}% | {r('raw') / max(1, r('hits')):.1f}, {c('raw') / max(1, c('hits')):.1f} | {r('dmg') / max(1, r('turns')):.2f}, {c('dmg') / max(1, c('turns')):.2f} |")
tr = sum(R[nm, g, 'dmg'] for nm in names for g in ('r1', 'r2+')) / nr; tc = sum(C[nm, g, 'dmg'] for nm in names for g in ('r1', 'r2+')) / n
print(f"foe hit points taken off a fight: real {tr:.1f}, engine {tc:.1f}; engine rolls with advantage {sum(C[nm, g, 'adv'] for nm in names for g in ('r1','r2+')) / n:.1f}, at disadvantage {sum(C[nm, g, 'dis'] for nm in names for g in ('r1','r2+')) / n:.1f}; real rolls recorded with two dice {sum(R[nm, g, 'adv'] for nm in names for g in ('r1','r2+')) / nr:.1f}")
