"""Summarise best-play result files: for each move, how often it was on offer and how often chosen, pooled over parties."""
import json, sys, collections
rows = [json.loads(l) for f in sys.argv[1:] for l in open(f)]
use = collections.Counter(); av = collections.Counter(); n = collections.Counter()
for r in rows:
    for k, v in r['log'].items(): use[k] += v
    for k, v in r['avail'].items(): av[k] += v
print(f"{len(rows)} party runs, {sum(r['n'] for r in rows)} missions")
print(f"{'party':18s} falls  lost  partial  out cold  kit")
for r in rows: print(f"{'+'.join(x[:3] for x in r['party']):18s} {r['drops']:.2f}  {r['lost']:.0%}   {r['partial']:.0%}     {r['out']:.2f}     {r['kit']:.1f}")
print(f"\n{'move':38s} chosen / on offer")
for k in sorted(av, key=lambda k: -(use[k] / max(1, av[k]))):
    print(f"{k:38s} {use[k]:5d} / {av[k]:5d} = {use[k] / max(1, av[k]):.0%}")
for k in sorted(use):
    if (k.startswith('between') or k not in av) and not k.startswith('instead'): print(f"{k:38s} {use[k]:5d}")
print('\nchosen instead of the table habit (times per 100 missions of a party that holds the hero):')
M = sum(r['n'] for r in rows)
for k in sorted([k for k in use if k.startswith('instead')], key=lambda k: -use[k])[:45]: print(f"  {use[k]:5d}  {k[9:]}")
