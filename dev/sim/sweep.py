"""The sweep (Joe, 1 Jan 2027): every fight the simulator has (15 maps, main, climax and optional), at hero level 1 numbers with the map's own foe kinds,
each effect alone against the fight as printed. Fight by fight, fresh party, table habits, all fifteen parties of four in turn.
Resumable: one line per cell in the OUT file, cells already there are skipped; stops cleanly after BUDGET seconds.
Run from dev/sim:  PYTHONPATH=. CAL=cal2.json CUR=curves2.json SHARD=0/2 BUDGET=480 N=1200 python3 sweep.py"""
import os, sys, json, time, itertools, statistics as st, collections
import best as B, mapsim as M
T0 = time.time(); BUDGET = float(os.environ.get('BUDGET', 480)); N = int(os.environ.get('N', 1200))
SH, NSH = [int(x) for x in os.environ.get('SHARD', '0/1').split('/')]
PAGE = bool(os.environ.get('PAGE'))      # PAGE=1: the fights at the size their rating pages print (the six hero level 1 maps have a page at hero level 1)
TAG = os.environ.get('TAG', '')      # TAG=v2- : a second sweep after the fixes of the evening of 1 Jan (heroes hit a foe they can reach; a mark goes on the foe shot)
OUT = os.environ.get('OUT', os.path.join('..', 'tests', 'variables', f"sweep-{TAG}{'page-' if PAGE else ''}{SH}of{NSH}.jsonl"))
MAPS = ['dragon', 'thornwick', 'goblin', 'cake', 'pirates', 'crowfoot', 'ridge', 'valley', 'mine', 'pantrymap', 'circus', 'mapshop', 'library', 'clockwork', 'stargazer']
if PAGE: MAPS = ['dragon', 'thornwick', 'goblin', 'cake', 'pirates', 'crowfoot']
ALL = ['Hilda', 'Pip', 'Tamsin', 'Sereth', 'Brannoc', 'Corin']; PARTIES = [list(p) for p in itertools.combinations(ALL, 4)]
RATINGS = (1000, 1450)
def cases(fi, nf, own_goal, sleeps, has_kind):
    C = [('as printed', {}), ('no traps', dict(notraps=1)), ('tile flat: no slow ground, height or cover', dict(flat='all')), ('no slow ground', dict(flat='slow')), ('no height', dict(flat='height')), ('no cover', dict(flat='cover')),
         ('first spell', dict(btf=dict(first_spell=1))), ('first strike', dict(btf=dict(first_strike=1))), ('ambush by the foes', dict(btf=dict(ambush=1))),
         ('goal one move away, by round 3', dict(add=dict(goal=3, goal_turns=1)))]
    if own_goal: C.append(("the fight's own goal removed", dict(nobox=1)))
    if has_kind: C.append(('all foes hand to hand', dict(add=dict(plain=1))))
    if nf == 1:
        C += [('foe asleep', dict(btf=dict(asleep=1))), ('foe asleep, first spell and first strike', dict(btf=dict(asleep=1, first_spell=1, first_strike=1)))]
    else:
        more = max(0, 6 - nf)
        C += [('followers come in round 2', dict(add=dict(late=[[2, nf - 1]]))), ('two more foes in round 3', dict(add=dict(more=[[3, 2]]))),
              ('six foes', dict(add=dict(more=[[1, more]]))), ('six foes, three at a time', dict(add=dict(more=[[1, more]], cap=3))), ('six foes, two at a time', dict(add=dict(more=[[1, more]], cap=2))),
              ('six foes, tile flat', dict(add=dict(more=[[1, more]]), flat='all')), ('six foes, all hand to hand', dict(add=dict(more=[[1, more]], plain=1))), ('six foes, all hand to hand, tile flat', dict(add=dict(more=[[1, more]], plain=1), flat='all')),
              ('six foes, every second follower shoots (range 8)', dict(add=dict(more=[[1, more]], plain=1, ranged=3, range=8))), ('six foes, every second follower shoots, tile flat', dict(add=dict(more=[[1, more]], plain=1, ranged=3, range=8), flat='all')),
              ('six foes, all followers shoot (range 8)', dict(add=dict(more=[[1, more]], plain=1, ranged=5, allshoot=1, range=8))), ('six foes, all followers shoot, tile flat', dict(add=dict(more=[[1, more]], plain=1, ranged=5, allshoot=1, range=8), flat='all'))]
    return C
def play(fi, n, btf=None, add=None, flat=None, notraps=0, nobox=0):
    b = B.FIGHTS[fi][0]; keep = dict(b.sq); X = dict(B.EXTRA[fi]); tot = collections.Counter(); hp = []; by = collections.defaultdict(list); kinds = None
    for k in ('NOCOVER', 'NOHEIGHT'): os.environ.pop(k, None)
    if flat in ('all', 'slow'):
        for q, c in keep.items():
            if c in M.DIFF: b.sq[q] = '.'
    if flat in ('all', 'height'):
        os.environ['NOHEIGHT'] = '1'
        for q, c in keep.items():
            if c in M.CLIMB or c in M.RAISED: b.sq[q] = '.'
    if flat in ('all', 'cover'): os.environ['NOCOVER'] = '1'
    if notraps: B.EXTRA[fi] = dict(X, traps=0, hazards=[], board_traps=[])
    if nobox: B.EXTRA[fi] = dict(B.EXTRA[fi], challenge=None)
    B.BTF.clear(); B.ADD.clear()
    if btf: B.BTF[str(fi)] = btf
    if add: B.ADD[str(fi)] = add
    try:
        for i in range(n):
            P = PARTIES[i % len(PARTIES)]; B.R.seed(11 * 100003 + i); s = B.State(P, {}); s.fi = fi - 1; s.start_fight()
            if kinds is None: kinds = [('shoot' if f.rng else 'pack' if f.pack else 'hand') for f in s.F if f.alive or s.arr]
            s.play(B.table, mission=False); hp.append(s.stats['hp']); by['+'.join(x[:3] for x in P)].append(s.stats['hp'])
            tot['falls'] += s.stats['drops']; tot['rounds'] += s.stats['rounds'] + 1; tot['lost'] += s.lost; tot['late'] += s.stats['burnt'] > 0; tot['maxhp'] += sum(h.max for h in s.H)
            for k in ('fatt', 'fturn', 'peak', 'peakn', 'trap'): tot[k] += s.stats[k]
    finally:
        b.sq.clear(); b.sq.update(keep); B.EXTRA[fi] = X; B.BTF.clear(); B.ADD.clear()
        for k in ('NOCOVER', 'NOHEIGHT'): os.environ.pop(k, None)
    return dict(n=n, hp=round(st.mean(hp), 3), hp_sd=round(st.pstdev(hp), 3), falls=round(tot['falls'] / n, 4), rounds=round(tot['rounds'] / n, 3), lost=round(tot['lost'] / n, 4), goal_missed=round(tot['late'] / n, 4),
                party_hp=round(tot['maxhp'] / n, 2), trap_hp=round(tot['trap'] / n, 3), foe_attacks_made=round(tot['fatt'] / max(1, tot['fturn']), 3), most_foes_on_one_hero=round(tot['peak'] / max(1, tot['peakn']), 3),
                kinds=kinds, by_party={k: round(st.mean(v), 2) for k, v in by.items()})
if __name__ == '__main__':
    done = set()
    if os.path.exists(OUT):
        for l in open(OUT):
            r = json.loads(l); done.add((r['map'], r['rating'], r['fight'], r['case']))
    out = open(OUT, 'a'); made = 0
    for mi, m in enumerate(MAPS):
        if mi % NSH != SH: continue
        B.MAPNAME = m
        for rating in RATINGS:
            info = B.load(rating=rating, optional=True, traits=True, page=PAGE)
            for fi in range(len(B.FIGHTS)):
                b, hsq, foes = B.FIGHTS[fi]; c = collections.Counter(b.sq.values()); X = B.EXTRA[fi]
                shape = dict(squares=len(b.sq), slow=sum(c[x] for x in M.DIFF), raised_or_climb=sum(c[x] for x in M.CLIMB | M.RAISED), blocked=sum(c[x] for x in M.BLOCK),
                             nearest_foe=min(M.cheb(h, f[1]) for h in hsq for f in foes), foes=len(foes), lineup=info[fi], role=('main', 'climax', 'optional')[fi], own_goal=bool(X.get('challenge')), sleeps=bool(X.get('sleeps')))
                has_kind = any(sp.get('range', 1) > 2 or sp.get('pack') for sp, _ in foes)
                for nm, kw in cases(fi, len(foes), shape['own_goal'], shape['sleeps'], has_kind):
                    key = (m, rating, fi + 1, nm)
                    if key in done: continue
                    if time.time() - T0 > BUDGET: print(f'budget reached after {made} cells; run again to go on'); sys.exit(0)
                    try: r = play(fi, N, **kw)
                    except ValueError as e: r = dict(skipped=str(e))
                    out.write(json.dumps(dict(map=m, rating=rating, fight=fi + 1, case=nm, **shape, **r)) + '\n'); out.flush(); made += 1
    print(f'ALL DONE for shard {SH}/{NSH}: {made} cells this run')
