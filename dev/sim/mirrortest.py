# Mirror every fight of an AI-to-AI test from its real start (GUIDE section 7.4).
# python3 mirrortest.py TEST_ID COMMIT STEP MODULE [RAISE] [N]
#   TEST_ID  the results folder name (RESULTS=<folder holding it>, default the staged test-results folder)
#   COMMIT   the level1 commit the test read (its pages are the ones compared)
#   STEP     campaign step played; MODULE the map's simulator module; RAISE the step raise Lantern added (default 0)
# Prints, for each fight: printed foes, real foes, real drops, simulated drops, and the two chances. Both chances above
# about 5% means the fight was in range. Writes mirror_<TEST_ID>.json.
import json, os, re, random, sys, importlib, replayE as R, mapsim as M, mirror as MI
if os.environ.get('FOEBLOCK'): M.OPT['foeblock'] = True   # the old rule, foes blocked by each other
tid, commit, step, mod = sys.argv[1:5]; rs = float(sys.argv[5]) if len(sys.argv) > 5 else 0; N = int(sys.argv[6]) if len(sys.argv) > 6 else 1000
MI.PLAYED['Z'] = commit; MAP = importlib.import_module(mod).MAP
base = os.environ.get('RESULTS', '/mnt/user-data/uploads/Lantern/test-results')
F = [r for r in (json.loads(l) for l in open(f'{base}/{tid}/chain-{tid}-data.jsonl') if l.strip()) if r.get('type') == 'fight']
def fid_of(r):
    nm = (r.get('name', '') + ' ' + ' '.join(x.get('name', '') for x in r.get('foes', []))).lower()
    for k, v in MAP.items():
        words = [v.get('leader', '')] + list(v.get('minion', ()))
        if any(w and w.lower().split()[-1] in nm for w in words): return k
    return None
out = {}
for i, r in enumerate(F):
    if not isinstance(r.get('foes'), list) or not r.get('heroes'):   # a record split in two, or no start: say so and skip it
        print(f'    WARNING {tid} record {i + 1}: no foes or heroes in this fight record (split start and end, or not the fixed form): skipped'); continue
    fid = fid_of(r)
    if not fid: print(tid, i + 1, 'no matching fight in', mod, r.get('name')); continue
    f = {'c': 'Z' + tid, 'step': step, 'mod': mod, 'fid': fid, 'nth': i + 1, 'r': r, 'bought': '', 'raise': rs}
    S, why = R.setup(f)
    if not S: print(tid, fid, 'setup failed', why); continue
    S = MI.fix_foes(f, S); hs = MI.hero_squares(f, S); fo = MI.real_order(f, S)
    # 28 Dec: warn loudly when the record breaks the fixed form, instead of misreading it quietly
    warn = []
    rf = [x for x in r.get('foes') or [] if isinstance(x, dict)]
    if len(rf) != len(S['fs']): warn.append(f"{len(rf)} foes in the record, {len(S['fs'])} on the page")
    for x in rf:
        nm = str(x.get('name') or '')
        if not nm or nm.lower().startswith('see note'): warn.append(f"foe {x.get('token')} has no name")
        if re.search(r'\bx\s*\d|\d\s*x\b|-M\d', nm + ' ' + str(x.get('token'))): warn.append(f"foes grouped: {x.get('token')} {nm}")
    T = [t for t in r.get('turns') or [] if isinstance(t, dict)]
    if not any(re.sub(r'[^0-9.]', '', str(t.get('round'))) in ('1', '1.0') for t in T): warn.append('no round 1 turns')
    io = (r.get('initiative') or {}).get('order') if isinstance(r.get('initiative'), dict) else None
    if io and [k for k in fo if k in MI.HE] != [k for k in (next((h for h in MI.HE if str(w).startswith(h)), None) for w in io) if k]:
        warn.append(f'hero turn order {[k for k in fo if k in MI.HE]} differs from the initiative list {io}')
    if not isinstance(r.get('end'), dict): warn.append('no end block')
    for w in warn: print(f'    WARNING {tid} {fid}: {w}')
    random.seed(7); D = []
    for _ in range(N):
        m = M.Mission(r.get('mode') or 'Normal', S['lvl'], 4); MI.start(f, S, m); m.force_order = fo
        D.append(m.fight(S['b'], hs, S['fs'])['drops'])
    e = r.get('end') or {}; rd = e.get('drops'); rd = len(rd) if isinstance(rd, list) else (sum(rd.values()) if isinstance(rd, dict) else (rd or 0))
    sd = sum(D) / N; le = sum(1 for x in D if x <= rd) / N; ge = sum(1 for x in D if x >= rd) / N
    print(tid, fid, 'hero level', S['lvl'], '| printed:', [(s[0]['name'][:12], s[0]['hp']) for s in S['fs']][:2], 'x%d' % len(S['fs']))
    print('    real:', [(x.get('name', '')[:12], x.get('hp')) for x in r.get('foes', [])][:2], 'x%d' % len(r.get('foes', [])), '| drops real', rd, 'sim %.2f' % sd, '| P(sim<=real) %.2f  P(sim>=real) %.2f' % (le, ge))
    out[f'{fid}_{i + 1}'] = dict(real=rd, sim=sd, le=le, ge=ge)
json.dump(out, open(f'mirror_{tid}.json', 'w'), indent=1)
