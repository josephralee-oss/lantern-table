import re, shutil, glob, os, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import tables as T
from edit import opp, example
from dragon_edit import COMBAT
R = __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', '..', 'maps') + '/'
# 1. copy the new rating pages in
for f in glob.glob('/tmp/newpages/*.md'):
    if 'mixed' not in f: shutil.copy(f, R + os.path.basename(f))
SIZED = {'dragons-tax-bill': [1], 'thornwick-mill': [1], 'giants-pantry': [2, 3], 'mole-kings-mine': [2],
         'library-lost-things': [3], 'talking-map-shop': [3], 'valley-road': [2]}
F3TXT = "sized by the simulator to cost about as much as F1, whenever the party chooses to fight it"
def tables(t, slug, levels):
    for fid in ('F1', 'F2', 'F3'):
        m = re.search(rf"^### {fid}\. .*$", t, re.M)
        if not m: continue
        end = t.find('\n### ', m.end()); end = len(t) if end < 0 else end
        nxt = t.find('\n## ', m.end()); end = min(end, nxt) if nxt > 0 else end
        sec = t[m.start():end]
        for lv in levels:
            if f"**Level {lv}**" in sec: j = sec.index(f"**Level {lv}**"); j = sec.index('| Heroes | Easy | Normal | Hard |', j)
            else: j = sec.index('| Heroes | Easy | Normal | Hard |')
            k = sec.find('\n\n', j); k = len(sec) if k < 0 else k
            sec = sec[:j] + T.table(slug, lv, fid) + sec[k:]
        t = t[:m.start()] + sec + t[end:]
    return t
def examples(t, slug):
    def rep(m):
        h, lvl, R_, fid, name = int(m.group(1)), m.group(2), int(m.group(3)), m.group(4), m.group(5)
        level = int(lvl) if lvl else SIZED[slug][0]
        new = example(slug, level, h, fid, R_, name)
        if lvl: new = new.replace(f"Example: {h} heroes,", f"Example: {h} heroes at level {level},").replace(f"On the {h} heroes page", f"On the level {level}, {h} heroes page")
        return new
    t2, n = re.subn(r"^Example: (\d) heroes(?: at level (\d))?, rating played (\d+), (F\d)\. .*? added to (.+?)\.$", rep, t, flags=re.M)
    assert n == 1, (slug, n); return t2
def text_edits(t, slug):
    t, n = re.subn(r"F3, (.+?), is optional: [^.]*?simulated[^.]*?\.", lambda m: f"F3, {m.group(1)}, is optional: three times a follower's hit points and two attacks, {F3TXT}.", t)
    t = t.replace("standing over fallen heroes and for cover).**", "standing over fallen heroes and for cover, and on 18 December for the DM 10.40 rules: Sleep, high ground).**")
    t = t.replace("foes always going for the nearest hero.", "foes always going for the nearest hero and free to stand over a fallen one (DM file section 4i).")
    t = t.replace("(17 December 2026, re-sized for foes standing over fallen heroes).** Every foe", "(17 December 2026, re-sized for foes standing over fallen heroes and for cover).** Every foe").replace("(17 December 2026).** Every foe", "(17 December 2026, re-sized for foes standing over fallen heroes and for cover).** Every foe")
    if slug == 'giants-pantry':
        t = t.replace("with the agreed level 2 party,", "with the agreed level 2 and level 3 parties,")
        a = "**Levels 3 and 4** still use the lab build of 16 December (the map guide's sums with measured count multipliers); they will be re-sized when the level 3 and 4 parties are agreed."
        t = t.replace(a, "**Level 4** still uses the lab build of 16 December (the map guide's sums with measured count multipliers); it will be re-sized when the level 4 party is agreed.")
    return t
for slug, levels in SIZED.items():
    p = R + slug + '.md'; t = open(p).read()
    t = text_edits(tables(t, slug, levels), slug); t = examples(t, slug); open(p, 'w').write(t); print('updated', slug)
for slug in SIZED:
    p = R + slug + '.md'; t = open(p).read(); t = re.sub(r"(\|)\n(#{2,3} |\*\*Level )", r"\1\n\n\2", t); open(p, 'w').write(t)
