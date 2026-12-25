# Rules check: for every real foe attack and hero attack, what the sim's numbers say should happen vs what happened.
import os, re, collections
import replayE as R, mirror as MI
HE = MI.HE
F = [f for f in R.load() if f['mod']]
G = collections.defaultdict(lambda: collections.Counter())
for f in F:
    S, _ = R.setup(f)
    if S is None: continue
    foes = [x for x in f['r']['foes'] if isinstance(x, dict)]
    tok = {}
    for i, x in enumerate(foes):
        if i < len(S['fs']): tok[str(x.get('token'))] = S['fs'][i][0]
    ac = {h['name']: R.num(h.get('ac'), 15) for h in f['r']['heroes'] if isinstance(h, dict)}
    lead = S['fs'][0][0] if S['fs'] else None
    for t in [t for t in (f['r'].get('turns') or []) if isinstance(t, dict)]:
        w = str(t.get('who', '')); res = str(t.get('result', '')).lower(); tg = str(t.get('target', ''))
        if any(w.startswith(h) for h in HE): continue
        h = next((h for h in HE if h in tg), None)
        if not h: continue
        mm = re.search(r'\b([MB]\d+)\b', w); spec = tok.get(mm.group(1)) if mm else None
        if spec is None: spec = lead if lead and lead['name'].split()[-1].lower() in w.lower() else (S['fs'][-1][0] if S['fs'] else None)
        if spec is None: continue
        need = ac[h] - spec.get('hit', 4); p = max(0.05, min(0.95, (21 - need) / 20))
        hit = ('miss' not in res and re.search(r'hit|crit|damage|down|drops', res) is not None)
        if 'miss' not in res and not hit and t.get('total') and R.num(t.get('total')) > 0: hit = True
        n, sd, fl = spec['dmg']; ev = n * (sd + 1) / 2 + fl
        k = f['mod']; G[k]['att'] += 1; G[k]['exp_hits'] += p; G[k]['hits'] += hit
        v = t.get('total')
        if hit and v is not None and R.num(v) > 0: G[k]['dmg'] += R.num(v); G[k]['dmg_n'] += 1; G[k]['exp_dmg'] += ev
        d20 = t.get('d20')
        if isinstance(d20, list) and d20 and isinstance(d20[0], (int, float)): G[k]['d20'] += d20[0]; G[k]['d20n'] += 1
        G['ALL'].update({kk: vv for kk, vv in G[k].items() if False})
for k in list(G):
    if k == 'ALL': continue
    for kk, vv in list(G[k].items()): G['ALL'][kk] += vv
for k, c in sorted(G.items(), key=lambda kv: -kv[1]['att']):
    if c['att'] < 20: continue
    print('%-9s foe attacks %4d | hit real %3.0f%% expected %3.0f%% | damage per hit real %.1f expected %.1f | mean foe d20 %.1f (n=%d)' % (
        k, c['att'], 100 * c['hits'] / c['att'], 100 * c['exp_hits'] / c['att'], c['dmg'] / max(c['dmg_n'], 1), c['exp_dmg'] / max(c['dmg_n'], 1), c['d20'] / max(c['d20n'], 1), c['d20n']))

# damage dice: are the foe damage dice Lantern rolled fair, and does the total match dice + flat?
C = collections.Counter(); faces = collections.defaultdict(list)
for f in F:
    S, _ = R.setup(f)
    if S is None: continue
    foes = [x for x in f['r']['foes'] if isinstance(x, dict)]
    tok = {str(x.get('token')): S['fs'][i][0] for i, x in enumerate(foes) if i < len(S['fs'])}
    for t in [t for t in (f['r'].get('turns') or []) if isinstance(t, dict)]:
        w = str(t.get('who', '')); res = str(t.get('result', '')).lower()
        if any(w.startswith(h) for h in HE) or 'miss' in res: continue
        if not any(h in str(t.get('target', '')) for h in HE): continue
        dd = [x for x in (t.get('dice') or []) if isinstance(x, (int, float))]
        mm = re.search(r'\b([MB]\d+)\b', w); spec = tok.get(mm.group(1)) if mm else (S['fs'][-1][0] if S['fs'] else None)
        if not dd or spec is None: continue
        n, sd, fl = spec['dmg']; crit = 'crit' in res or (isinstance(t.get('d20'), list) and t['d20'] and t['d20'][0] == 20)
        nn = n * (2 if crit else 1)
        C['lines'] += 1; C['dice match count'] += len(dd) == nn
        if len(dd) == nn:
            for x in dd: faces[sd].append(x)
            v = t.get('total')
            if v is not None and R.num(v) > 0:
                C['with total'] += 1; C['total = dice + flat'] += R.num(v) == sum(dd) + fl; C['total - (dice+flat)'] += R.num(v) - (sum(dd) + fl)
print({k: (round(v, 1) if isinstance(v, float) else v) for k, v in C.items()})
for sd, xs in sorted(faces.items()): print('d%d rolled %d times, mean %.2f (fair %.2f), share of top face %.0f%% (fair %.0f%%)' % (sd, len(xs), sum(xs) / len(xs), (sd + 1) / 2, 100 * xs.count(sd) / len(xs), 100 / sd))
