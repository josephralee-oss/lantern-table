import os, sys, json, collections, statistics as st
import fromround as FR
HW = FR.HW; B = HW.B; RP = HW.RP
C = collections.Counter(); _hf = B.State.hurt_foe; _tb = B.table; _do = HW._do
def hf(s, f, n, *a, **k):
    hp = max(f.hp, 0); r = _hf(s, f, n, *a, **k); u = s.unit(s.order[s.ti])
    if u.side == 'h': C[u.name, 'dmg'] += hp - max(f.hp, 0); C[u.name, 'dmg r%d' % min(s.round, 5)] += hp - max(f.hp, 0)
    return r
B.State.hurt_foe = hf
def do(s, h, opt):
    C[h.name, 'turns'] += 1; C[h.name, 'turns r%d' % min(s.round, 5)] += 1
    for l in opt[0]: C[h.name, 'move: ' + __import__('re').sub(r'[ @#]*\d+$', '', l.split(': ', 1)[-1])] += 1
    return _do(s, h, opt)
B.do = do
n = 0; R = collections.Counter(); nr = 0
for f in HW.ARGS:
    for l in open(f):
        e = json.loads(l)
        if e.get('type') != 'fight' or str(e.get('step')) != RP.RSTEP: continue
        su = RP.setup(e); e['_id'] = f; party = {h['name'] for h in e['heroes']}; nr += 1; hp = {x['token']: x['hp'] for x in e['foes']}
        for t in e['turns']:
            if t['who'] in party and t.get('target') in hp and (t.get('damage') or 0) > 0:
                dd = min(t['damage'], max(hp[t['target']], 0)); hp[t['target']] -= t['damage']; R[t['who'], 'dmg'] += dd; R[t['who'], 'dmg r%d' % min(int(t['round']), 5)] += dd
            elif t.get('target') in hp and (t.get('damage') or 0) > 0: hp[t['target']] -= t['damage']
            if t['who'] in party: R[t['who'], 'move: ' + RP.cat(str(t.get('action')))] += 1
        for (rd, who) in {(t['round'], t['who']) for t in e['turns'] if t.get('who') in party}: R[who, 'turns'] += 1; R[who, 'turns r%d' % min(int(rd), 5)] += 1
        for k in range(int(os.environ.get('K', 60))):
            s, _, _ = HW.walk(e, su, stop=1); HW.SEED[0] += 1; B.R.seed(HW.SEED[0]); s.over = False; s.round = 1; s.ti = 0
            if not s.check_over(): FR.play_on(s)
            n += 1
for nm in [h['name'] for h in e['heroes']]:
    print(f"{nm}: turns up real {R[nm, 'turns'] / nr:.1f}, engine {C[nm, 'turns'] / n:.1f}; hit points taken off foes a fight real {R[nm, 'dmg'] / nr:.1f}, engine {C[nm, 'dmg'] / n:.1f}; a turn up: real {R[nm, 'dmg'] / max(1, R[nm, 'turns']):.2f}, engine {C[nm, 'dmg'] / max(1, C[nm, 'turns']):.2f}; by round (real, engine a turn up): " + '  '.join(f"r{i} {R[nm, 'dmg r%d' % i] / max(1, R[nm, 'turns r%d' % i]):.1f}, {C[nm, 'dmg r%d' % i] / max(1, C[nm, 'turns r%d' % i]):.1f}" for i in range(1, 6)))
    print('     real moves: ' + ', '.join(f"{k[1][6:]} {v / nr:.2f}" for k, v in sorted(R.items(), key=lambda kv: -kv[1]) if k[0] == nm and k[1].startswith('move: '))[:3000])
    print('     engine moves: ' + ', '.join(f"{k[1][6:]} {v / n:.2f}" for k, v in sorted(C.items(), key=lambda kv: -kv[1]) if k[0] == nm and k[1].startswith('move: '))[:3000])
