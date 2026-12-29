#!/usr/bin/env python3
"""Part A link check for v12. Run from the v12 folder: python3 test/linkcheck.py"""
import os, re, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SKIP_DIRS = ('test/', 'build/', 'maps-route/')
SKIP_FILES = {'PROGRESS.md', 'CLASHES.md', 'DESIGN.md', 'FILEMAP.md', 'MOVED.md', 'REPORT.md'}
pages = [p for p in sorted(glob.glob('**/*.md', recursive=True))
         if not p.startswith(SKIP_DIRS) and p not in SKIP_FILES]
allmd = {p for p in glob.glob('**/*.md', recursive=True)}
base = {}
for p in allmd:
    base.setdefault(os.path.basename(p), []).append(p)

def norm(s):
    s = re.sub(r'^\s*(\d+[a-z]?\.|[A-Z]\d+\.|Step \d+[.:]?)\s*', '', s.strip())
    return re.sub(r'[^a-z0-9 ]', '', s.lower()).strip()

def headings(path):
    hs, raw = set(), []
    for line in open(path, encoding='utf-8'):
        m = re.match(r'^#{1,6}\s+(.*)', line)
        if m:
            raw.append(m.group(1).strip())
        for b in re.findall(r'\*\*([^*]+?)[.:]?\*\*', line):
            raw.append(b)
    for r in raw:
        hs.add(norm(r)); hs.add(re.sub(r'[^a-z0-9 ]', '', r.lower()).strip())
    return hs

def resolve(name, frm):
    if '<' in name or '[' in name or '*' in name or name.startswith('http'):
        return 'pattern'
    for cand in (name, os.path.join(os.path.dirname(frm), name)):
        if os.path.normpath(cand) in allmd:
            return os.path.normpath(cand)
    if '/' not in name and name in base:
        return base[name][0]
    return None

fails, npoint, nnames = [], 0, 0
LEFT = [r'\bA21\b', r'\bC6\b', r'DM file', r'Online files', r'Appendix [A-Z]\b', r'\bA\d{1,2}[a-z]?\b(?= (says|keeps?|tips?|above|below))',
        r'\bsection \d+[a-z]\b', r'\(section \d+[a-z]\)', r'\b[A-D]\d{1,2}\b(?= of the rules| in the rules)',
        r'lantern-table/main/', r'\bPart [A-D]\d', r'\b[ABC]\d{1,2} (says|keeps|above|below)', r'tips in [A-Z]\d+']
for p in pages:
    hcache = {}
    lines = open(p, encoding='utf-8').read().split('\n')
    for i, line in enumerate(lines, 1):
        for m in re.finditer(r'`([^`\s]+\.md)`', line):
            nnames += 1
            r = resolve(m.group(1), p)
            if r is None:
                fails.append((p, i, f'names `{m.group(1)}`, which does not exist')); continue
            if r == 'pattern':
                continue
            tail = line[m.end():]
            pm = re.match(r",\s+((?:[A-Z0-9][^.;:()|`]*))", tail)
            if pm:
                cand = pm.group(1).strip()
                words = cand.split()
                hs = hcache.setdefault(r, headings(r))
                ok = None
                if cand.split(')')[0].strip() in ('Young family', 'All ages', 'Grown-up'):
                    continue
                for n in range(min(len(words), 12), 0, -1):
                    c = ' '.join(words[:n])
                    if norm(c) in hs or re.sub(r'[^a-z0-9 ]', '', c.lower()).strip() in hs:
                        ok = c; break
                npoint += 1
                if not ok:
                    # shortened-name match?
                    raw = [l.strip() for l in open(r, encoding='utf-8') if l.startswith('#') or l.startswith('**')]
                    short = [l[:60] for l in raw if norm(words[0]) in norm(l).split()[:3] or (len(words) > 1 and words[0] == 'Step' and ('Step ' + words[1].rstrip('.:')) in l)]
                    kind = 'resolves only as a shortened name' if short else 'matches no heading'
                    fails.append((p, i, f'pointer "`{m.group(1)}`, {cand[:50]}" {kind} in {r}' + (f' (heading: {short[0]})' if short else '')))
        for pat in LEFT:
            for m in re.finditer(pat, line):
                fails.append((p, i, f'possible leftover: "{line[max(0,m.start()-25):m.end()+25].strip()}"'))
# maps
PARTS = ['PART 1', 'PART 2', 'PART 3', 'PART 4']
nmaps = 0
for p in pages:
    if not p.startswith('maps/') or '-rating-' in p:
        continue
    nmaps += 1
    txt = open(p, encoding='utf-8').read()
    found = [(m.start(), m.group(1)) for m in re.finditer(r'^# (PART \d)', txt, re.M)]
    if [f[1] for f in found] != PARTS:
        fails.append((p, 0, f'PART headings are {[f[1] for f in found]}'))
    rps = set(re.findall(r'`((?:maps/)?[a-z0-9-]+-rating-\d-\d\.md)`', txt))
    if not rps:
        fails.append((p, 0, 'names no rating page'))
    for rp in rps:
        if not (os.path.exists(rp) or os.path.exists('maps/' + rp)):
            fails.append((p, 0, f'rating page {rp} does not exist'))
# campaign map names
for p in ['campaign.md', 'campaign-easy.md', 'campaign-normal.md', 'campaign-hard.md']:
    for i, line in enumerate(open(p, encoding='utf-8'), 1):
        for m in re.finditer(r'`(maps/[^`]+\.md)`', line):
            if '<' not in m.group(1) and not os.path.exists(m.group(1)):
                fails.append((p, i, f'map {m.group(1)} missing'))
print(f'pages checked: {len(pages)}; file names: {nnames}; heading pointers: {npoint}; maps: {nmaps}')
for f in fails:
    print(f'{f[0]}:{f[1]}: {f[2]}')
print('failures:', len(fails))
