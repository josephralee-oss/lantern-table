# Foes as the C and D tests really played them: the rating page row at the rating played, from the commit then in force.
import re, subprocess, json, functools, collections
REPO = __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', '..')
SLUG = dict(clockwork='clockwork-informant', mine='mole-kings-mine', valley='valley-road', library='library-lost-things', mapshop='talking-map-shop', pantrymap='giants-pantry',
            goblin='goblin-market', cake='runaway-wedding-cake', pirates='pirates-of-the-duck-pond', crowfoot='wake-at-crowfoot',
            thornwick='thornwick-mill', dragon='dragons-tax-bill', ridge='the-ridge')
COMMITS = subprocess.run(['git', '-C', REPO, 'log', '--format=%h', 'level1', '--', 'maps/'], capture_output=True, text=True).stdout.split()
@functools.lru_cache(None)
def page(commit, slug, lv, h=4):
    p = subprocess.run(['git', '-C', REPO, 'show', f'{commit}:maps/{slug}-rating-{lv}-{h}.md'], capture_output=True, text=True)
    return p.stdout if p.returncode == 0 else None
NUMW = dict(one=1, two=2, three=3, four=4, five=5, six=6, seven=7, eight=8)
def parse_foes(txt):
    out = []
    for seg in txt.split(';'):
        seg = seg.strip()
        m = re.match(r'(?:(\d+)\s+)?([^:]+):\s*(\d+) hit points, armour class (\d+), \+(\d+) to hit, (\d+)d(\d+)(?:\+(\d+))?(.*)', seg)
        if not m: continue
        n = int(m.group(1) or 1); name = m.group(2).strip(); rest = m.group(9).lower()
        att = 1
        mm = re.search(r'(one|two|three|four) attacks', rest)
        if mm: att = NUMW[mm.group(1)]
        out.append(dict(count=n, name=name, hp=int(m.group(3)), ac=int(m.group(4)), hit=int(m.group(5)),
                        dmg=(int(m.group(6)), int(m.group(7)), int(m.group(8) or 0)), attacks=att))
    return out
def row(text, fid, rating):
    # section for the fight
    secs = re.split(r'\n## ', text)
    sec = next((s for s in secs if s.startswith(fid + '.')), None)
    if sec is None: return None
    best = None
    for line in sec.splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) < 2 or not c[0].isdigit(): continue
        rt = int(c[0])
        if rt <= rating and (best is None or rt > best[0]): best = (rt, c)
    if best is None:
        lines = [l for l in sec.splitlines() if l.startswith('| ') and l.split('|')[1].strip().isdigit()]
        if not lines: return None
        c = [x.strip() for x in lines[0].strip().strip('|').split('|')]; best = (int(c[0]), c)
    rt, c = best; foes = parse_foes(c[1])
    extra_on = c[2] if len(c) > 2 else ''; per = float(c[3]) if len(c) > 3 and re.match(r'^[\d.]+$', c[3]) else 0
    if per and rating > rt:
        add = round((rating - rt) / per)
        for f in foes:
            if f['name'].lower() in extra_on.lower() or extra_on.lower().rstrip('s') in f['name'].lower(): f['hp'] += add; break
    return dict(row=rt, foes=foes)
def flat(spec):
    out = []
    for f in spec['foes']:
        for _ in range(f['count']):
            nm = f['name'] if f['count'] == 1 else f['name'].rstrip('s') if not f['name'].endswith('ss') else f['name']
            out.append(dict(name=nm, hp=f['hp'], ac=f['ac'], hit=f['hit'], dmg=f['dmg'], attacks=f['attacks']))
    return out
def candidates(mod, lv, fid, rating):
    seen = {}; res = []
    for c in COMMITS:
        t = page(c, SLUG[mod], lv)
        if t is None: continue
        r = row(t, fid, rating)
        if r is None: continue
        key = json.dumps(r['foes'])
        if key in seen: seen[key].append(c); continue
        seen[key] = [c]; res.append((c, r))
    return [(seen[json.dumps(r['foes'])], r) for c, r in res]
