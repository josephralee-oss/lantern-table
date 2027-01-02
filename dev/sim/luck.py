# Dice luck for every recorded set in the gate (2 Jan 2027). Foes: attack rolls, hits made against hits due from each target's armour class.
# Heroes: average d20 on their own rolls. A fair d20 averages 10.5. PYTHONPATH=. python3 luck.py
import json, re, statistics as st, importlib.util, sys, os
src = open('regress.py').read(); T = re.search(r"^T = (.+)$", src, re.M)
ns = {}; exec(src[:src.index('def run(')], ns); SETS = ns['SETS']
HER = ('Hilda', 'Pip', 'Tamsin', 'Sereth', 'Brannoc', 'Corin')
print('| Set | Fights | Foes: attack rolls, average d20 | Hits made, due | Heroes: rolls, average d20 | Real hit points lost | With the foes\' due hits |'); print('|---|---|---|---|---|---|---|')
tot = [0, 0, 0.0, 0, 0, 0.0]
for lab, lv, rec, step, mod, fid, me in SETS:
    if lv != 2: continue
    fr = []; hits = 0; due = 0.0; hr = []; lost = []; dmg = 0
    for l in open(rec):
        if not l.strip(): continue
        e = json.loads(l)
        if not isinstance(e, dict) or e.get('type') != 'fight' or (fid and e.get('fight') != fid): continue
        ac = {h['name']: int(h.get('ac') or 15) for h in e['heroes']}; th = int((e['foes'][0].get('to_hit') or 4)); lost.append(e.get('hp_lost') or 0)
        for t in e['turns']:
            if t.get('kind') != 'turn': continue
            d20 = [x for x in (t.get('d20') or []) if isinstance(x, int)]
            if t['who'] in HER: hr += d20; continue
            tg = str(t.get('target')).split(',')[0].strip()
            if tg not in ac: continue
            dmg += t.get('damage') or 0
            for r in d20:
                fr.append(r); due += min(0.95, max(0.05, (21 - (ac[tg] - th)) / 20)); hits += r == 20 or (r != 1 and r + th >= ac[tg])
    if not fr: continue
    n = len(lost); real = st.mean(lost); adj = real * due / hits if hits else float('nan')
    tot[0] += len(fr); tot[1] += hits; tot[2] += due; tot[3] += sum(fr); tot[4] += len(hr); tot[5] += sum(hr)
    print(f"| {lab} | {n} | {len(fr)}, {st.mean(fr):.1f} | {hits}, {due:.1f} | {len(hr)}, {st.mean(hr):.1f} | {real:.1f} | {adj:.1f} |")
print(f"| All | | {tot[0]}, {tot[3] / tot[0]:.2f} | {tot[1]}, {tot[2]:.1f} | {tot[4]}, {tot[5] / tot[4]:.2f} | | |")
