"""The base picture, 2 Jan 2027 (Joe, 1 Jan: "the complete simulation picture, both Table play and Best play, from hero level 1").
Every map that has a rating page, at each hero level its page gives a row for and the simulator has built (1, 2, 3; hero level 4 is not built),
each fight at the size the page prints, nothing else switched on, all fifteen parties in turn, no picks and no kit.
MODE=table (N plays a cell, default 1500) or MODE=best (look-ahead, K rollouts an option; about 100 times slower, default N 150).
Resumable: run again to go on. SHARD=i/n splits the cells. BUDGET seconds a run. Output: dev/tests/variables/picture-<mode>-<i>of<n>.jsonl
  PYTHONPATH=. CAL=cal2.json CUR=curves2.json MODE=table SHARD=0/2 BUDGET=540 python3 picture.py"""
import os, sys, json, time, itertools, collections, statistics as st
import best as B
T0 = time.time(); MODE = os.environ.get('MODE', 'table'); BUDGET = float(os.environ.get('BUDGET', 540)); K = int(os.environ.get('K', 8))
N = int(os.environ.get('N', 1500 if MODE == 'table' else 150)); SH, NSH = [int(x) for x in os.environ.get('SHARD', '0/1').split('/')]
OUT = os.environ.get('OUT', os.path.join('..', 'tests', 'variables', f'picture-{MODE}-{SH}of{NSH}.jsonl'))
CELLS = [('dragon', 1), ('thornwick', 1), ('goblin', 1), ('cake', 1), ('pirates', 1), ('crowfoot', 1), ('ridge', 2), ('valley', 2), ('mine', 2), ('pantrymap', 2),
         ('mapshop', 3), ('library', 3), ('mine', 3), ('pantrymap', 3)]
RATINGS = (1000, 1450) if MODE == 'table' else (1000,)
ALL = ['Hilda', 'Brannoc', 'Pip', 'Sereth', 'Tamsin', 'Corin']; PARTIES = [list(p) for p in itertools.combinations(ALL, 4)]
def play(fi, n, pol):
    tot = collections.Counter(); hp = []; by = collections.defaultdict(list)
    for i in range(n):
        P = PARTIES[i % len(PARTIES)]; B.R.seed(17 * 100003 + i); s = B.State(P, {}); s.fi = fi - 1; s.start_fight(); s.play(pol, mission=False)
        hp.append(s.stats['hp']); by['+'.join(x[:3] for x in P)].append(s.stats['hp']); tot['falls'] += s.stats['drops']; tot['rounds'] += s.stats['rounds'] + 1; tot['lost'] += s.lost
        tot['late'] += s.stats['burnt'] > 0; tot['maxhp'] += sum(h.max for h in s.H); tot['out'] += s.stats['out']
    return dict(n=n, hp=round(st.mean(hp), 3), hp_sd=round(st.pstdev(hp), 3), falls=round(tot['falls'] / n, 4), rounds=round(tot['rounds'] / n, 3), lost=round(tot['lost'] / n, 4), out_cold=round(tot['out'] / n, 4),
                goal_missed=round(tot['late'] / n, 4), party_hp=round(tot['maxhp'] / n, 2), by_party={k: round(st.mean(v), 2) for k, v in by.items()})
if __name__ == '__main__':
    done = set()
    if os.path.exists(OUT):
        for l in open(OUT):
            r = json.loads(l); done.add((r['map'], r['hero_level'], r['rating'], r['fight']))
    out = open(OUT, 'a'); made = 0; pol = B.table if MODE == 'table' else B.make_best(K); ci = 0
    for m, lv in CELLS:
        for rating in RATINGS:
            B.MAPNAME = m; B.LEVEL = lv; info = B.load(step=lv, rating=rating, optional=True, traits=True, page=True)
            for fi in range(len(B.FIGHTS)):
                ci += 1
                if fi >= int(os.environ.get('FIGHTS', 3)): continue      # FIGHTS=2: main and climax only
                if ci % NSH != SH or (m, lv, rating, fi + 1) in done: continue
                if time.time() - T0 > BUDGET: print(f'budget reached after {made} cells; run again to go on'); sys.exit(0)
                try: r = play(fi, N, pol)
                except Exception as e: r = dict(skipped=repr(e)[:200])
                out.write(json.dumps(dict(map=m, hero_level=lv, rating=rating, fight=fi + 1, role=('main', 'climax', 'optional')[fi], mode=MODE, lineup=info[fi], foes=len(B.FIGHTS[fi][2]), **r)) + '\n'); out.flush(); made += 1
    print(f'ALL DONE for shard {SH}/{NSH} ({MODE}): {made} cells this run')
