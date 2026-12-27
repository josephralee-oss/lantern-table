import re, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); import tables as T
class Ed:
    def __init__(s, path): s.p = path; s.t = open(path).read()
    def rep(s, a, b, n=1):
        c = s.t.count(a); assert c == n, (a[:80], c); s.t = s.t.replace(a, b)
    def sub(s, pat, b, n=1, flags=re.S | re.M):
        s.t, c = re.subn(pat, b, s.t, flags=flags); assert c == n, (pat[:80], c)
    def section(s, start, end, new):          # replace from the line starting `start` up to (not incl.) `end`
        i = s.t.index(start); j = s.t.index(end, i + len(start)); s.t = s.t[:i] + new + s.t[j:]
    def fights_table(s, fid_heading, slug, level, fid):
        i = s.t.index(fid_heading); j = s.t.index('| Heroes | Easy | Normal | Hard |', i)
        k = s.t.index('\n\n', j); s.t = s.t[:j] + T.table(slug, level, fid) + s.t[k:]
    def save(s): open(s.p, 'w').write(s.t)
def opp(level_rows):
    L = ["| Level | Armour class | Hit points | To hit | Damage | Attacks a turn | Saves |", "|---|---|---|---|---|---|---|"]
    for r in level_rows: L.append("| " + " | ".join(str(x) for x in r) + " |")
    return "\n".join(L)
def example(slug, level, h, fid, R, name):
    text, r0, extra, per = T.at(slug, level, h, fid, R)
    rows = T.rows(slug, level, h, fid); row = [x for x in rows if x[0] == r0][0]
    return (f"Example: {h} heroes, rating played {R}, {fid}. On the {h} heroes page, the row at or below {R} is rated {r0}: "
            f"{row[1]}. Extra hit points = ({R} - {r0}) / {row[3]} = {round((R - r0) / row[3])}, added to {name}.")
