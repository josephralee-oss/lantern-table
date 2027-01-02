"""From round N (2 Jan 2027): where does a whole-fight gap come from? Each recorded fight is walked in step with the record up to the start of round N,
then the engine plays on from the table's own board (table play, K dice streams). The hit points the heroes lose from there are set against what the table lost from there.
If the engine agrees once it starts from the table's round 2 or 3 board, the gap is made in the rounds before; if not, it is in how the engine plays on.
    RMAP=ridge RSTEP=1.3 PYTHONPATH=. CAL=cal2.json CUR=curves2.json python3 fromround.py ../tests/l2-records/ridge-f1-new*data.jsonl"""
import os, sys, json, collections, statistics as st
import habitwalk as HW
B = HW.B; RP = HW.RP; K = int(os.environ.get('K', 200)); ONLY = os.environ.get('FIGHT')
def play_on(s):
    while not s.over:
        u = s.unit(s.order[s.ti])
        if u.side == 'f':
            if u.alive: s.foe_turn(u)
        elif u.down: s.death_save(u)
        else: u.dodge = False; u.shield = False; u.acdrop = 0; B.table(s, u)
        if not s.check_over(): s.advance()
rows = collections.defaultdict(list)
for f in HW.ARGS:
    for l in open(f):
        e = json.loads(l)
        if e.get('type') != 'fight' or (HW.RW.L2 and str(e.get('step')) != RP.RSTEP) or (ONLY and e.get('fight') != ONLY): continue
        su = RP.setup(e)
        if su is None: continue
        e['_id'] = f; party = {h['name'] for h in e['heroes']}; R = int(e['end']['rounds'])
        for N in (1, 2, 3, 4):
            if N > R: continue
            real_rest = sum((t.get('damage') or 0) for t in e['turns'] if t.get('target') in party and t.get('who') not in party and int(t.get('round') or 1) >= N)
            real_rounds = R - N + 1; outs = []; rds = []; foes_left = None
            for k in range(K):
                s, _, _ = HW.walk(e, su, stop=N); HW.SEED[0] += 1; B.R.seed(HW.SEED[0] * 2654435761 % 2147483647)
                if foes_left is None: foes_left = (sum(1 for g in s.F if g.alive), sum(max(g.hp, 0) for g in s.F if g.alive), sum(h.hp for h in s.H))
                s.over = False; s.round = N; s.ti = 0; hp0 = s.stats['hp']; r0 = s.round
                if not s.check_over():
                    try: play_on(s)
                    except Exception as x: continue
                outs.append(s.stats['hp'] - hp0); rds.append(s.round - r0 + 1)
            if outs: rows[N].append((real_rest, st.mean(outs), real_rounds, st.mean(rds), foes_left))
print('| Engine starts from the table\'s board at | Fights | Hit points lost from there: real | Engine | Engine as a share | Rounds from there: real | Engine |\n|---|---|---|---|---|---|---|')
for N in sorted(rows):
    v = rows[N]; a = st.mean(x[0] for x in v); b = st.mean(x[1] for x in v)
    print(f"| round {N} | {len(v)} | {a:.1f} | {b:.1f} | {100 * b / max(a, 1e-9):.0f}% | {st.mean(x[2] for x in v):.1f} | {st.mean(x[3] for x in v):.1f} |")
