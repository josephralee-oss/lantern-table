"""The gate (2 Jan 2027). Every recorded fight set, three columns: the table, the earlier engine (mapsim, through fight_audit.py) and the moves engine (best.py, through replay_l2.py or replay_best.py).
Run after ANY change to best.py and before any sweep, sizing or picture is run or reported. An engine is only to be used at a hero level where this table says it is inside the line.
    cd dev/sim; PYTHONPATH=. CAL=cal2.json CUR=curves2.json python3 regress.py            (about 15 minutes; N=200 for a quick look)"""
import os, re, subprocess, sys, json, glob
N = os.environ.get('N', '400'); ENV = dict(os.environ, PYTHONPATH='.', CAL=os.environ.get('CAL', 'cal2.json'), CUR=os.environ.get('CUR', 'curves2.json'))
T = '../tests/'
SETS = [  # label, hero level, records, step, module, fight, moves-engine environment (None: the earlier engine only; the moves engine is not built there)
    ('Ridge F1, old heroes', 2, T + 'l2-records/ridge-f1-2jan-data.jsonl', '1.3', 'ridge', 'F1', dict(RMAP='ridge', RSTEP='1.3')),
    ('Ridge F2, old heroes', 2, T + 'l2-records/ridge-f2-2jan-data.jsonl', '1.3', 'ridge', 'F2', dict(RMAP='ridge', RSTEP='1.3')),
    ('Mine F1, old heroes (30 Dec)', 2, T + 'fight-tests/mine-f1/data.jsonl', '2.1', 'mine', 'F1', dict(RMAP='mine', RSTEP='2.1')),
    ('Mine F2, old heroes', 2, T + 'l2-records/mine-f2-2jan-data.jsonl', '2.1', 'mine', 'F2', dict(RMAP='mine', RSTEP='2.1')),
    ('Map Shop F1, old heroes', 3, T + 'fight-tests/mapshop-f1/data.jsonl', '2.2', 'mapshop', 'F1', dict(RMAP='mapshop', RSTEP='2.2', RLEVEL='3')),
    ('Pantry F1, old heroes', 4, T + 'fight-tests/pantry-f1/data.jsonl', '2.3', 'pantrymap', 'F1', None),
    ('Circus F2, old heroes', 4, T + 'fight-tests/circus-f2/data.jsonl', '2.6', 'circus', 'F2', None),
    ('Valley Road F1, old heroes', 2, T + 'l2-records/valley-f1-2jan-data.jsonl', '1.3', 'valley', 'F1', dict(RMAP='valley', RSTEP='1.3')),
    ('Valley Road F1, new heroes', 2, T + 'l2-records/valley-f1-new-2jan-data.jsonl', None, None, None, dict(RMAP='valley', RSTEP='1.3')),
    ('Pantry F1, old heroes, hero level 2', 2, T + 'l2-records/pantry-f1-2jan-data.jsonl', '2.1', 'pantrymap', 'F1', dict(RMAP='pantrymap', RSTEP='2.1')),
    ('Pantry F1, new heroes', 2, T + 'l2-records/pantry-f1-new-2jan-data.jsonl', None, None, None, dict(RMAP='pantrymap', RSTEP='2.1')),
    ('Circus F1, old heroes, hero level 2', 2, T + 'l2-records/circus-f1-2jan-data.jsonl', '2.1', 'circus', 'F1', dict(RMAP='circus', RSTEP='2.1')),
    ('Circus F1, new heroes', 2, T + 'l2-records/circus-f1-new-2jan-data.jsonl', None, None, None, dict(RMAP='circus', RSTEP='2.1')),
    ('Valley Road F2, old heroes', 2, T + 'l2-records/valley-f2-2jan-data.jsonl', '1.3', 'valley', 'F2', dict(RMAP='valley', RSTEP='1.3')),
    ('Valley Road F2, new heroes', 2, T + 'l2-records/valley-f2-new-2jan-data.jsonl', None, None, None, dict(RMAP='valley', RSTEP='1.3')),
    ('Pantry F2, old heroes, hero level 2', 2, T + 'l2-records/pantry-f2-2jan-data.jsonl', '2.1', 'pantrymap', 'F2', dict(RMAP='pantrymap', RSTEP='2.1')),
    ('Pantry F2, new heroes', 2, T + 'l2-records/pantry-f2-new-2jan-data.jsonl', None, None, None, dict(RMAP='pantrymap', RSTEP='2.1')),
    ('Circus F2, old heroes, hero level 2', 2, T + 'l2-records/circus-f2-l2-2jan-data.jsonl', '2.1', 'circus', 'F2', dict(RMAP='circus', RSTEP='2.1')),
    ('Circus F2, new heroes, hero level 2', 2, T + 'l2-records/circus-f2-l2-new-2jan-data.jsonl', None, None, None, dict(RMAP='circus', RSTEP='2.1')),
    ('Ridge F1, new heroes', 2, T + 'l2-records/ridge-f1-new-2jan-data.jsonl', None, None, None, dict(RMAP='ridge', RSTEP='1.3')),
    ('Ridge F2, new heroes', 2, T + 'l2-records/ridge-f2-new-2jan-data.jsonl', None, None, None, dict(RMAP='ridge', RSTEP='1.3')),
    ('Mine F1, new heroes', 2, T + 'l2-records/mine-f1-new-1jan-data.jsonl', None, None, None, dict(RMAP='mine', RSTEP='2.1'))]
def run(cmd, env):
    try: return subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=900).stdout
    except Exception as x: return ''
rows = []
for lab, lv, rec, step, mod, fid, me in SETS:
    if os.environ.get('ONLY') and os.environ['ONLY'] not in lab: continue
    real = old = new = None; n = sum(1 for e in (json.loads(l) for l in open(rec) if l.strip()) if isinstance(e, dict) and e.get('type') == 'fight' and (fid is None or e.get('fight') == fid))
    if step:
        o = run([sys.executable, 'fight_audit.py', rec, step, mod, fid, N], ENV)
        m = re.search(r"TOTAL real \{'dealt': [\d.]+, 'lead': [\d.]+, 'lost': ([\d.]+), 'att': [\d.]+, 'heal': [\d.]+, 'falls': ([\d.]+)", o); m2 = re.search(r"TOTAL sim \{'dealt': [\d.]+, 'lead': [\d.]+, 'lost': ([\d.]+), 'att': [\d.]+, 'heal': [\d.]+, 'falls': ([\d.]+)", o); m3 = re.search(r'rounds real ([\d.]+) sim ([\d.]+)', o)
        if m and m2: real = (float(m.group(1)), float(m.group(2)), float(m3.group(1)) if m3 else 0); old = (float(m2.group(1)), float(m2.group(2)), float(m3.group(2)) if m3 else 0)
    if me:
        o = run([sys.executable, 'replay_l2.py'], dict(ENV, N=N, RGLOB=rec, **me))
        m = re.search(r'\| ALL \| \| ([\d.]+) \| ([\d.]+) \| \d+% \| [\d.]+, [\d.]+ \| ([\d.]+), ([\d.]+) \| ([\d.]+), ([\d.]+) \|', o)
        if m: real = real or (float(m.group(1)), float(m.group(5)), float(m.group(3))); new = (float(m.group(2)), float(m.group(6)), float(m.group(4)))
    rows.append((lab, lv, n, real, old, new)); print('.', end='', flush=True)
f3 = lambda v: f'{v[0]:.1f}, {v[1]:.2f}, {v[2]:.1f}' if v else 'not built'; sh = lambda v, r: f'{100 * v[0] / r[0]:.0f}%' if v and r and r[0] else '-'
print('\n| Fight | Hero level | Real fights | Table: hit points lost, falls, rounds | Earlier engine | Moves engine | Earlier engine as a share of the table | Moves engine as a share |\n|---|---|---|---|---|---|---|---|')
for lab, lv, n, real, old, new in rows: print(f'| {lab} | {lv} | {n} | {f3(real) if real else "-"} | {f3(old) if old else "no Brannoc or Corin"} | {f3(new)} | {sh(old, real)} | {sh(new, real)} |')
for nm, i in (('Earlier engine', 4), ('Moves engine', 5)):
    v = [(r[3][0] * r[2], r[i][0] * r[2]) for r in rows if r[3] and r[i]]
    if v: print(f"{nm}: over {sum(1 for _ in v)} sets it has both, weighted by fights: {100 * sum(b for _, b in v) / sum(a for a, _ in v):.0f}% of the table's hit points lost")
