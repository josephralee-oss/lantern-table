import os, sys, json, collections, re
import habitwalk as HW
B = HW.B; RP = HW.RP; K = HW.K
LAST = [None, 0]; _cat = HW.cat
def cat(a): LAST[0] = a.lower(); LAST[1] += 1; return _cat(a)
HW.cat = cat
T = collections.Counter(); seen = [None]
def labs(nm, a):
    o = []
    pot = 'potion' in a or 'card 14' in a or 'card 17' in a
    if nm == 'Pip':
        o.append('Sacred Flame' if 'sacred' in a else 'mace' if 'mace' in a else 'Bless' if 'bless' in a and 'save' not in a else 'Divine Spark only' if ('spark' in a or 'channel' in a) else 'other')
        if 'healing word' in a: o.append('+Healing Word')
        if ('spark' in a or 'channel' in a): o.append('+Divine Spark')
    elif nm == 'Brannoc':
        o.append('thrown or bow' if ('thrown' in a or 'throw' in a or 'bow' in a) else 'blade' if any(w in a for w in ('shortsword', 'stab', 'sneak', 'blade', 'dagger', 'rapier')) else 'no attack')
        if 'vanish' in a: o.append('+Vanish')
        if 'disengage' in a: o.append('+quick disengage')
    elif nm == 'Tamsin':
        o.append('longbow' if any(w in a for w in ('bow', 'shoot', 'shot', 'arrow')) else 'blades' if 'blade' in a else 'no attack')
        if 'hunter' in a or 'mark' in a: o.append('+Hunter mark')
        if 'goodberr' in a: o.append('+goodberry')
    elif nm == 'Hilda':
        o.append('hammer' if ('hammer' in a or 'axe' in a) else 'no attack')
        if 'shield bash' in a: o.append('+Shield bash')
        if 'action surge' in a: o.append('+Action Surge')
        if 'second wind' in a: o.append('+Second Wind')
        if 'cleave' in a: o.append('+Cleave')
    else: return []
    if pot: o.append('+potion (any)')
    return o
_tb = B.table
def table(c, ch):
    nm = ch.name
    if nm not in ('Pip', 'Brannoc', 'Tamsin', 'Hilda'): return _tb(c, ch)
    F = c.foes(); adj = any(c.awake(f) and c.adj(ch.pos, f.pos) for f in F)
    hpb = 'hp quarter or less' if ch.hp * 4 <= ch.max else 'hp half or less' if ch.hp * 2 <= ch.max else 'hp over half'
    fd = 'friend down' if any(x.down and not x.out for x in c.H) else 'nobody down'
    ctxs = [('adj', 'foe beside' if adj else 'no foe beside'), ('hp', hpb), ('down', fd), ('round', min(c.round, 4))]
    if nm == 'Pip': ctxs.append(('bless', ('bless up' if c.bless else 'no bless') + (', r1' if c.round == 1 else ', r2' if c.round == 2 else ', later')))
    new = seen[0] != LAST[1]
    if new:
        seen[0] = LAST[1]
        for cx in ctxs:
            T[nm, 'turns', cx] += 1
            for v in labs(nm, LAST[0]): T[nm, 'real', cx, v] += 1
    n0 = len(HW.LOG); r = _tb(c, ch)
    dd = [x for x in HW.LOG[n0:] if x[0] == 'do' and x[1] == nm]
    a = ' + '.join(dd[0][2] if dd else ['nothing']).lower().replace('shortsword and dagger', 'shortsword').replace('hammer and shield bash', 'hammer + shield bash')
    for cx in ctxs:
        for v in labs(nm, a): T[nm, 'eng', cx, v] += 1 / K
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
print(json.dumps([[k, v] for k, v in T.items()]))
