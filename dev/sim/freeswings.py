import os, sys, json, collections
import fromround as FR
HW = FR.HW; B = HW.B; RP = HW.RP
C = collections.Counter(); _fs = B.State.free_swings; _hf = B.State.hurt_foe; IN = [0]
def fs(s, mover, frm, to):
    if mover.side == 'f':
        IN[0] += 1; hp = max(mover.hp, 0); n0 = C['_strikes']
        r = _fs(s, mover, frm, to); IN[0] -= 1
        C['foe leaves a hero'] += any(x for x in s.up() if s.adj(x.pos, frm) and not s.adj(x.pos, to)); C['free swing dmg'] += hp - max(mover.hp, 0); C['foe moves checked'] += 1
        return r
    return _fs(s, mover, frm, to)
B.State.free_swings = fs
n = nr = 0; R = collections.Counter()
for f in HW.ARGS:
    for l in open(f):
        e = json.loads(l)
        if e.get('type') != 'fight' or str(e.get('step')) != RP.RSTEP: continue
        if HW.ONLY and e.get('fight') != HW.ONLY: continue
        su = RP.setup(e); e['_id'] = f; nr += 1; party = {h['name'] for h in e['heroes']}
        for t in e['turns']:
            if t.get('kind') == 'free_swing':
                side = 'hero' if t['who'] in party else 'foe'; R[side + ' free swings'] += 1; R[side + ' free swing dmg'] += t.get('damage') or 0
        for k in range(int(os.environ.get('K', 60))):
            s, _, _ = HW.walk(e, su, stop=1); HW.SEED[0] += 1; B.R.seed(HW.SEED[0]); s.over = False; s.round = 1; s.ti = 0
            if not s.check_over(): FR.play_on(s)
            n += 1
print(json.dumps(dict(nr=nr, n=n, R=dict(R), C=dict(C))))
