# Round by round: each hero's HP at the end of each round, real (rebuilt from the record) vs sim (mirror, same start).
import os, re, random, collections, json, sys
import replayE as R, mapsim as M, mirror as MI
HE = MI.HE; MAXR = 7
def real_track(f):
    hp = {h['name']: R.num(h.get('hp')) for h in f['r']['heroes'] if isinstance(h, dict)}
    mx = {h['name']: R.num(h.get('max')) for h in f['r']['heroes'] if isinstance(h, dict)}
    per = {}; drops = collections.Counter(); last = 1
    T = [t for t in (f['r'].get('turns') or []) if isinstance(t, dict)]
    for t in T:
        rd = R.num(t.get('round'), last)
        while last < rd: per[last] = dict(hp); last += 1
        w = str(t.get('who', '')); res = str(t.get('result', '')).lower(); a = str(t.get('action', '')).lower(); tg = str(t.get('target', ''))
        hero = next((h for h in HE if w.startswith(h)), None); th = next((h for h in HE if h in tg), None)
        v = t.get('total'); v = R.num(v) if v is not None and R.num(v) > 0 else None
        if hero:
            if re.search(r'heal|cure|word|potion|spark|kit|goodberr|second wind', a):
                mm = re.search(r'(\d+)\s*(?:->|to)\s*(\d+)', str(t.get('result', '')))
                if v is None and mm: v = int(mm.group(2)) - int(mm.group(1))
                h = th or hero
                if v and h in hp: hp[h] = min(mx[h], max(hp[h], 0) + v)
            continue
        if th and th in hp and 'miss' not in res:
            if v is None:
                mm = re.search(r'hit\D{0,6}(\d+)', res); v = int(mm.group(1)) if mm else None
            if v:
                before = hp[th]; hp[th] = max(0, hp[th] - v)
                if before > 0 and hp[th] == 0: drops[(last, th)] += 1
    per[last] = dict(hp)
    for r in range(last + 1, MAXR + 1): per[r] = dict(hp)
    return per, drops
def sim_track(f, S, N=300):
    hs = MI.hero_squares(f, S); fo = MI.real_order(f, S)
    acc = collections.defaultdict(float); dacc = collections.Counter()
    snap = {}
    def note(s):
        snap[s.st['rounds']] = {n: (0 if u.down else max(u.hp, 0)) for n, u in s.H.items()}
    ofa = M.Mission.foe_attack
    def fa(s, x, h):
        dn = h.down; r = ofa(s, x, h); note(s)
        if not dn and h.down: dacc[(s.st['rounds'], h.name)] += 1 / N
        return r
    oh = M.Mission.heal
    def he(s, h, n): r = oh(s, h, n); note(s); return r
    M.Mission.foe_attack = fa; M.Mission.heal = he
    random.seed(9)
    for _ in range(N):
        snap.clear(); m = M.Mission('Normal', S['lvl'], 4); MI.start(f, S, m); m.force_order = fo
        st0 = {n: u.hp for n, u in m.H.items()}
        m.fight(S['b'], hs, S['fs'])
        cur = dict(st0)
        for r in range(1, MAXR + 1):
            if r in snap: cur = snap[r]
            for n, v in cur.items(): acc[(r, n)] += v / N
    M.Mission.foe_attack = ofa; M.Mission.heal = oh
    return acc, dacc
if __name__ == '__main__':
    mod = os.environ.get('MOD', 'mine'); fids = os.environ.get('FIDS', 'F1,F2').split(',')
    F = [f for f in R.load() if f['mod'] == mod and f['fid'] in fids]
    RA = collections.defaultdict(float); SA = collections.defaultdict(float); RD = collections.Counter(); SD = collections.Counter(); n = collections.Counter(); chk = [0, 0]
    for f in F:
        e = f['r'].get('end')
        if not isinstance(e, dict) or e.get('drops') is None: continue
        S, _ = R.setup(f)
        if S is None or S.get('default'): continue
        per, dr = real_track(f); acc, dacc = sim_track(f, S)
        en = e.get('hp') if isinstance(e.get('hp'), dict) else {}
        for h in en:
            if h in per[MAXR]: chk[0] += 1; chk[1] += abs(per[MAXR][h] - R.num(en[h])) <= 3
        k = f['fid']; n[k] += 1
        for r in range(1, MAXR + 1):
            for h in HE:
                if h in per[r]: RA[(k, r, h)] += per[r][h]; SA[(k, r, h)] += acc[(r, h)]
        for (r, h), c in dr.items(): RD[(k, r, h)] += c
        for (r, h), c in dacc.items(): SD[(k, r, h)] += c
    print('rebuild check: real end HP within 3 of the record for %d of %d heroes' % (chk[1], chk[0]))
    for k in fids:
        print('\n%s %s (%d fights): average HP at the end of each round, real / sim' % (mod, k, n[k]))
        print('round   ' + '  '.join('%-11s' % h for h in HE) + '  drops this round real/sim')
        for r in range(1, MAXR + 1):
            print('  %d     ' % r + '  '.join('%4.1f / %4.1f' % (RA[(k, r, h)] / max(n[k], 1), SA[(k, r, h)] / max(n[k], 1)) for h in HE) +
                  '   %s' % ' '.join('%s %d/%.1f' % (h[:2], RD[(k, r, h)], SD[(k, r, h)]) for h in HE if RD[(k, r, h)] or SD[(k, r, h)] >= 0.3))
