import os, re, json, collections
import replayE as R, oldtab as O
def dmg_of(s):
    m = re.search(r'(\d*)d(\d+)\s*(?:\+\s*(\d+))?', str(s or ''))
    return (int(m.group(1) or 1), int(m.group(2)), int(m.group(3) or 0)) if m else None
def lvl(step): return 1 if step in ('1.1', '1.2') else (3 if step in ('2.2', '2.3') else 2)
def score(f, foes):
    real = [x for x in f['r'].get('foes') or [] if isinstance(x, dict)]
    s = 0; n = 0
    s += 3 if len(real) == len(foes) else -3 * abs(len(real) - len(foes))
    for i, x in enumerate(real[:len(foes)]):
        hp = x.get('hp'); dm = dmg_of(x.get('damage'))
        if isinstance(hp, (int, float)) or (isinstance(hp, str) and re.search(r'\d', hp)):
            v = R.num(hp); s += 2 if v == foes[i]['hp'] else (1 if abs(v - foes[i]['hp']) <= 2 else -1)
        if dm: s += 2 if dm == foes[i]['dmg'] else -1
    return s
if __name__ == '__main__':
    F = [f for f in R.load() if f['mod'] and f['c'][0] in 'CD']
    per = collections.defaultdict(collections.Counter); cnt = collections.Counter()
    for f in F:
        rt = f['r'].get('rating') or 1000
        if f['mod'] not in O.SLUG: continue
        cnt[f['c']] += 1
        for cs, r in O.candidates(f['mod'], lvl(f['step']), f['fid'], R.num(rt, 1000)):
            sc = score(f, O.flat(r))
            for c in cs: per[f['c']][c] += sc
    for ch in sorted(per):
        best = per[ch].most_common(4)
        print(ch, cnt[ch], 'fights |', ' '.join('%s:%d' % b for b in best))
