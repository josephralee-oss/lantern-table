"""Hero level 2, round by round: real play beside the engine, for each party's recorded Mine chamber fights (routine D5). PYTHONPATH=. python3 l2_rounds.py"""
import json, glob, collections
import replay_l2 as RL
B = RL.B; K = int(__import__('os').environ.get('K', 200))
cur = {}
of = B.State.foe_hit
def foe_hit(s, f, h, ranged=False):
    b = s.stats['hp']; of(s, f, h, ranged); c = cur['c'][s.round]; c['foe attacks'] += 1; c['foe hits'] += s.stats['hp'] > b; c['foe dmg'] += s.stats['hp'] - b
B.State.foe_hit = foe_hit
oh = B.State.hurt_foe
def hurt_foe(s, f, n, fire=False, by=None):
    if f.alive and n > 0: cur['c'][s.round]['hero dmg'] += min(n, max(f.hp, 0))
    oh(s, f, n, fire, by)
B.State.hurt_foe = hurt_foe
oft = B.State.foe_turn
def foe_turn(s, f):
    c = cur['c'][s.round]; c['foe turns'] += 1; c['foes asleep or held'] += bool(f.asleep or f.incap); oft(s, f)
B.State.foe_turn = foe_turn
sets = collections.defaultdict(list)
for f in sorted(glob.glob('../tests/fight-tests/mine-f1/*.jsonl') + glob.glob('../tests/campaign-29dec/**/*.jsonl', recursive=True) + glob.glob('../tests/l2-records/*data.jsonl')) if not RL.RGLOB else sorted(glob.glob(RL.RGLOB)):
    for l in open(f):
        try: e = json.loads(l)
        except Exception: continue
        if isinstance(e, dict) and e.get('type') == 'fight' and str(e.get('step')) == RL.RSTEP and e.get('fight') == __import__('os').environ.get('RFIGHT', 'F1'): sets[e.get('fight') + ' ' + '+'.join(h['name'][:3] for h in e['heroes'])].append(e)
for party, es in sets.items():
    R = collections.defaultdict(collections.Counter); E = collections.defaultdict(collections.Counter); n = len(es); reach = collections.Counter(); ereach = collections.Counter()
    for e in es:
        names = {h['name'] for h in e['heroes']}; hp = {f.get('token') or i: int(f['hp']) for i, f in enumerate(e['foes'])}; last = 0
        for t in e.get('turns') or []:
            if not isinstance(t, dict): continue
            r = int(t.get('round') or 0); last = max(last, r)
            if t.get('who') in names:
                if t.get('target') not in names: R[r]['hero dmg'] += int(t.get('damage') or 0)
                R[r]['healing'] += int(t.get('healing') or 0)
            elif t.get('kind', 'turn') == 'turn':
                R[r]['foe turns'] += 1; R[r]['foe attacks'] += len(t.get('d20') or []); R[r]['foe hits'] += bool(t.get('hit')); R[r]['foe dmg'] += int(t.get('damage') or 0) if t.get('target') in names else 0
                R[r]['foe no attack'] += not (t.get('d20'))
        for r in range(1, last + 1): reach[r] += 1
        su = RL.setup(e)
        for k in range(K):
            cur['c'] = collections.defaultdict(collections.Counter); s, by = RL.one(e, su, 31 * 1000 + k + 977 * len(E))
            for r, c in cur['c'].items():
                E[r].update(c); ereach[r] += 1
    print(f"\n{party}: {n} recorded fights, {K} engine plays of each. Per fight still going in that round.")
    print('| Round | Fights in it: real, engine | Hero damage: real, engine | Foe turns: real, engine | Foe turns with no attack: real | Foe attack dice: real, engine | Foe damage: real, engine |'); print('|---|---|---|---|---|---|---|')
    for r in range(1, 9):
        if not reach[r]: break
        a = reach[r]; b = max(1, ereach[r])
        print(f"| {r} | {a / n:.0%}, {ereach[r] / (n * K):.0%} | {R[r]['hero dmg'] / a:.1f}, {E[r]['hero dmg'] / b:.1f} | {R[r]['foe turns'] / a:.1f}, {E[r]['foe turns'] / b:.1f} | {R[r]['foe no attack'] / a:.1f} | {R[r]['foe attacks'] / a:.1f}, {E[r]['foe attacks'] / b:.1f} | {R[r]['foe dmg'] / a:.1f}, {E[r]['foe dmg'] / b:.1f} |")
