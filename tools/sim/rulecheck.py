# Real choices, sim dice: replay every real foe attack exactly as chosen (who, at whom, when), but roll it with the sim's
# numbers. Heals and hero turns are kept as played. If drops still differ, it is the numbers or dice, not choices.
import os, re, random, collections, json
import replayE as R, mirror as MI
HE = MI.HE
F = [f for f in R.load() if f['mod']]
out = []
for f in F:
    e = f['r'].get('end')
    if not isinstance(e, dict) or e.get('drops') is None: continue
    S, _ = R.setup(f)
    if S is None: continue
    foes = [x for x in f['r']['foes'] if isinstance(x, dict)]
    tok = {str(x.get('token')): S['fs'][i][0] for i, x in enumerate(foes) if i < len(S['fs'])}
    lead = S['fs'][0][0] if S['fs'] else None
    hp0 = {h['name']: R.num(h.get('hp')) for h in f['r']['heroes'] if isinstance(h, dict)}
    mx = {h['name']: R.num(h.get('max')) for h in f['r']['heroes'] if isinstance(h, dict)}
    ac = {h['name']: R.num(h.get('ac'), 15) or 15 for h in f['r']['heroes'] if isinstance(h, dict)}
    ev = []; real_hits = 0
    for t in [t for t in (f['r'].get('turns') or []) if isinstance(t, dict)]:
        w = str(t.get('who', '')); res = str(t.get('result', '')).lower(); tg = str(t.get('target', '')); a = str(t.get('action', '')).lower()
        hero = next((h for h in HE if w.startswith(h)), None)
        th = next((h for h in HE if h in tg), None)
        if hero:
            if re.search(r'heal|cure|word|potion|spark|kit|goodberr|second wind', a):
                v = t.get('total'); v = R.num(v) if v is not None and R.num(v) > 0 else None
                mm = re.search(r'(\d+)\s*(?:->|to)\s*(\d+)', str(t.get('result', '')))
                if v is None and mm: v = int(mm.group(2)) - int(mm.group(1))
                if v: ev.append(('heal', th or hero, v))
            continue
        if not th: continue
        mm = re.search(r'\b([MB]\d+)\b', w); spec = tok.get(mm.group(1)) if mm else None
        if spec is None: spec = lead if lead and lead['name'].split()[-1].lower() in w.lower() else (S['fs'][-1][0] if S['fs'] else None)
        if spec is None: continue
        ev.append(('att', th, spec))
    if not ev: continue
    random.seed(3); N = 400; D = 0; T = 0
    for _ in range(N):
        hp = dict(hp0); down = {h: hp[h] <= 0 for h in hp}
        for e_ in ev:
            if e_[0] == 'heal':
                h = e_[1]
                if h in hp: hp[h] = min(mx[h], max(hp[h], 0) + e_[2]); down[h] = False
                continue
            h, spec = e_[1], e_[2]
            if h not in hp or down[h]: continue
            r = random.randint(1, 20)
            if r == 1 or (r != 20 and r + spec.get('hit', 4) < ac[h]): continue
            n, sd, fl = spec['dmg']; dmg = sum(random.randint(1, sd) for _ in range(n * (2 if r == 20 else 1))) + fl
            T += min(dmg, hp[h]); hp[h] -= dmg
            if hp[h] <= 0: hp[h] = 0; down[h] = True; D += 1
    out.append(dict(c=f['c'], fid=f['fid'], mod=f['mod'], rd=MI.real_drops(f), sd=D / N, rt=R.real_taken(f['r'], f), st=T / N, att=sum(1 for x in ev if x[0] == 'att')))
g = collections.defaultdict(list)
for x in out: g['ALL'].append(x); g[x['mod']].append(x)
for k, v in sorted(g.items(), key=lambda kv: -len(kv[1])):
    n = len(v)
    if n < 4: continue
    print('%-9s fights %3d | drops real %.2f, real choices + sim dice %.2f | HP real %5.1f sim dice %5.1f' % (k, n, sum(x['rd'] for x in v) / n, sum(x['sd'] for x in v) / n, sum(x['rt'] for x in v) / n, sum(x['st'] for x in v) / n))
