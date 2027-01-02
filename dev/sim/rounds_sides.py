import os, sys, json, collections
import fromround as FR
HW = FR.HW; B = HW.B; RP = HW.RP
C = collections.Counter(); R = collections.Counter(); _hf = B.State.hurt_foe; _hh = B.State.hurt_hero; _fh = B.State.foe_hit; _att = B.State.attack
def hf(s, f, n, *a, **k):
    hp = max(f.hp, 0); r = _hf(s, f, n, *a, **k); u = s.unit(s.order[s.ti]); rd = min(s.round, 7)
    if u.side == 'h': C[rd, 'hero dmg'] += hp - max(f.hp, 0); C[rd, 'dmg ' + u.name] += hp - max(f.hp, 0)
    return r
def hh(s, h, n, *a, **k):
    hp = max(h.hp, 0); r = _hh(s, h, n, *a, **k); C[min(s.round, 7), 'foe dmg'] += hp - max(h.hp, 0); C[min(s.round, 7), 'foe dmg on ' + h.name] += hp - max(h.hp, 0); return r
def fh(s, f, h, *a, **k): C[min(s.round, 7), 'foe attacks'] += 1; return _fh(s, f, h, *a, **k)
def att(s, h, f, *a, **k):
    r = _att(s, h, f, *a, **k); C[min(s.round, 7), 'hero attack rolls'] += 1; C[min(s.round, 7), 'hero hits'] += bool(r); return r
B.State.hurt_foe = hf; B.State.hurt_hero = hh; B.State.foe_hit = fh; B.State.attack = att
n = nr = 0
for f in HW.ARGS:
    for l in open(f):
        e = json.loads(l)
        if e.get('type') != 'fight' or str(e.get('step')) != RP.RSTEP: continue
        su = RP.setup(e); e['_id'] = f; party = {h['name'] for h in e['heroes']}; nr += 1; hp = {x['token']: x['hp'] for x in e['foes']}; hh_ = {h['name']: h['hp'] for h in e['heroes']}
        alive_at = collections.Counter()
        for t in e['turns']:
            rd = min(int(t['round']), 7); w = t['who']
            if w in party:
                if t.get('target') in hp and (t.get('damage') or 0) > 0: dd = min(t['damage'], max(hp[t['target']], 0)); hp[t['target']] -= t['damage']; R[rd, 'hero dmg'] += dd; R[rd, 'dmg ' + w] += dd
                if t.get('hit') is not None and t.get('target') in hp and t.get('d20') and 'save' not in str(t.get('result')).lower(): R[rd, 'hero attack rolls'] += 1; R[rd, 'hero hits'] += bool(t['hit'])
            elif t.get('target') in party:
                R[rd, 'foe dmg'] += t.get('damage') or 0; R[rd, 'foe attacks'] += t.get('hit') is not None; R[rd, 'foe dmg on ' + t['target']] += t.get('damage') or 0
        for k in range(int(os.environ.get('K', 100))):
            s, _, _ = HW.walk(e, su, stop=1); HW.SEED[0] += 1; B.R.seed(HW.SEED[0]); s.over = False; s.round = 1; s.ti = 0
            if not s.check_over(): FR.play_on(s)
            n += 1
ks = sorted({k[1] for k in list(R) + list(C)})
print('round | ' + ' | '.join(ks))
for rd in range(1, 8): print(rd, '|', ' | '.join(f"{R[rd, k] / nr:.1f}/{C[rd, k] / n:.1f}" for k in ks))
print('all |', ' | '.join(f"{sum(R[r, k] for r in range(1, 8)) / nr:.1f}/{sum(C[r, k] for r in range(1, 8)) / n:.1f}" for k in ks))
