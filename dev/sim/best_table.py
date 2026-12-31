"""Add up best.py result files: for every move, how often best play used it against how often it was on offer, and its worth."""
import json, sys, collections
log = collections.Counter(); av = collections.Counter(); rg = collections.Counter(); n = collections.Counter(); N = 0; falls = []
for p in sys.argv[1:]:
    for l in open(p):
        r = json.loads(l); N += r['n']; falls.append((r['drops'], '+'.join(x[:3] for x in r['party'])))
        for k, v in r['log'].items(): log[k] += v; 
        for k, v in r['avail'].items(): av[k] += v
        for k, v in r['regret'].items(): rg[k] += v
        for h in r['party']: n[h] += r['n']
print(f"{N} missions. Falls a mission: best party {min(falls)}, worst {max(falls)}, average {sum(f for f, _ in falls) / len(falls):.2f}")
print(f"{'move':36s} {'on offer':>9s} {'chosen':>7s} {'share':>6s} {'worth':>7s}   (per mission the hero is in)")
for k in sorted(av, key=lambda k: (k.split(':')[0], -log[k] / max(av[k], 1))):
    m = n[k.split(':')[0]]
    print(f"{k:36s} {av[k] / m:9.2f} {log[k] / m:7.2f} {log[k] / max(av[k], 1):6.0%} {rg[k] / m:+7.3f}")
