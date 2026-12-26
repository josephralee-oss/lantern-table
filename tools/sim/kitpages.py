# Rating pages for the expected party at a step (tools/GUIDE.md, section 3.4). The one input is the step's expected kit.
# python3 kitpages.py MOD LEVEL KIT [HEROES] [check]
#   e.g. python3 kitpages.py pantrymap 3 740     (step 2.3: 740 gold of expected kit)
#   KIT = 0 gives the plain pages (the simulator's own party). "check" simulates 600, 1000 and 1450 at the rows built.
# Inside: the simulator's party already carries BUILT_IN gold of kit at each level; the rest is added as rating,
# 43 for each 75 gold (kitstudy.py). Nobody needs to work this out by hand.
# off=N rebuilds a page made with a given rating shift (the 26 Dec pages: Pantry L3 262, L4 485; level 4 2.5 maps 415).
# Writes /tmp/newpages/<slug>-rating-<level>-<heroes>.md. Add the kit note to the page header by hand.
import sys
ARGV = list(sys.argv)   # plainmap.py rewrites sys.argv when imported
import json, os, pages2 as PG2, resize as RS, importlib
BUILT_IN = {1: 60, 2: 60, 3: 300, 4: 300}
a = [x for x in ARGV[1:] if x != 'check' and not x.startswith('off=')]
mod, lvl, kit = a[0], int(a[1]), float(a[2]); h = int(a[3]) if len(a) > 3 else 4
o = [x for x in ARGV if x.startswith('off=')]
off = float(o[0][4:]) if o else (0.0 if kit == 0 else max(0.0, (kit - BUILT_IN[lvl]) / 75 * 43))
print(f'rating shift {off:.0f}')
f = PG2.s_of(json.load(open('curves2.json'))[f'{mod}@{lvl}'][str(h)], h)
def g(r): return f(r + off)
g.slope = lambda r: f.slope(r + off)
os.makedirs('/tmp/newpages', exist_ok=True); slug = PG2.TITLE[mod][1]
p = f'/tmp/newpages/{slug}-rating-{lvl}-{h}.md'; open(p, 'w').write(PG2.page(mod, lvl, h, g)); print(p)
if 'check' in ARGV:
    MAP = importlib.import_module(mod).MAP; c = PG2.cal[PG2.key(mod, lvl)][str(h)]
    for r, m in ((600, 'Easy'), (1000, 'Normal'), (1450, 'Hard')):
        rows = RS.sim(MAP, c, lvl, h, g(r), m, 3000, 23)
        print(f'{m} {r}: drops {sum(x["capped"] for x in rows) / len(rows):.2f}' + (' (the simulator\'s own party at these rows: fewer than the target is right, the expected party brings it back)' if off else ''))
