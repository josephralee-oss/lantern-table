# Turn by turn, board in step with the record: what the real Corin and Sereth did against what table play picks on the same board, by situation.
import os, sys, json, collections, re
import habitwalk as HW
B = HW.B; RP = HW.RP; K = HW.K
LAST = [None, 0]; _cat = HW.cat
def cat(a): LAST[0] = a.lower(); LAST[1] += 1; return _cat(a)
HW.cat = cat
T = collections.Counter(); seen = [None]
MOVES = {'Corin': [('faerie','Faerie Fire'),('whisper','Dissonant Whispers'),('rapier','rapier'),('mockery','Vicious Mockery'),('dagger','thrown dagger'),('healing word','(Healing Word only)'),('potion','(potion only)'),('card 1','(potion only)')],
         'Sereth': [('burning','Burning Hands scroll'),('sleep','Sleep'),('magic missile','Magic Missile'),('alchemist',"alchemist's fire"),('dagger','dagger'),('fire bolt','Fire Bolt'),('potion','(potion only)'),('card 1','(potion only)')]}
BON = {'Corin': [('healing word','+Healing Word'),('inspir','+Bardic Inspiration'),('rally','+Rally')], 'Sereth': []}
def lab(nm, a):
    out = [next((v for k, v in MOVES[nm] if k in a), 'other')] + [v for k, v in BON[nm] if k in a]
    return out
_tb = B.table
def table(c, ch):
    nm = ch.name
    if nm not in MOVES: return _tb(c, ch)
    F = c.foes(); adj = sum(1 for f in F if c.awake(f) and c.adj(ch.pos, f.pos)); sl = c.slots.get(nm, 0)
    hurt = any(x.down for x in c.H)
    ctx = ('foe beside' if adj else 'no foe beside', 'slots left' if sl else 'no slots')
    rnd = min(c.round, 4)
    if seen[0] != LAST[1]:
        seen[0] = LAST[1]; T[nm, 'turns', ctx] += 1; T[nm, 'turnsR', rnd] += 1
        for v in lab(nm, LAST[0]): T[nm, 'real', ctx, v] += 1; T[nm, 'realR', rnd, v] += 1
        if nm == 'Sereth' and c.round == 1: T[nm, 'r1 sleep block', min(len(c.sleep_block(ch)), 3)] += 1; T[nm, 'r1 real sleep', min(len(c.sleep_block(ch)), 3)] += 'sleep' in LAST[0]
    n0 = len(HW.LOG); r = _tb(c, ch)
    dd = [x for x in HW.LOG[n0:] if x[0] == 'do' and x[1] == nm]
    ls = dd[0][2] if dd else ['nothing']
    a = ' + '.join(ls).lower()
    for v in lab(nm, a): T[nm, 'eng', ctx, v] += 1 / K; T[nm, 'engR', rnd, v] += 1 / K
    return r
B.table = table
for f in HW.ARGS:
    for l in open(f):
        try: e = json.loads(l)
        except Exception: continue
        if not isinstance(e, dict) or e.get('type') != 'fight' or str(e.get('step')) != RP.RSTEP: continue
        if HW.ONLY and e.get('fight') != HW.ONLY: continue
        su = RP.setup(e); e['_id'] = f
        try: HW.walk(e, su)
        except Exception as x: T['FAILED', str(x)[:60]] += 1
print(json.dumps([[list(map(str, k)) if False else k, v] for k, v in T.items()]))
