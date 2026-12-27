import re
ROOT = __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', '..', 'maps') + '/'
def rows(slug, level, h, fid):
    t = open(f"{ROOT}{slug}-rating-{level}-{h}.md").read()
    sec = t.split(f"## {fid}.")[1].split("\n## ")[0]
    out = []
    for m in re.finditer(r"^\| (\d+) \| (.+?) \| (.+?) \| ([\d.]+) \|$", sec, re.M):
        out.append((int(m.group(1)), m.group(2), m.group(3), float(m.group(4))))
    return out
def at(slug, level, h, fid, R):
    rr = rows(slug, level, h, fid); below = [r for r in rr if r[0] <= R] or rr[:1]
    r0, text, who, per = below[-1]; extra = max(0, round((R - r0) / per))
    if extra:
        # add the extra hit points to the named foe's entry (the first part naming it)
        parts = text.split('; ')
        for i, p in enumerate(parts):
            if who in p:
                parts[i] = re.sub(r"(\d+) hit points", lambda m: f"{int(m.group(1)) + extra} hit points", p, count=1); break
        text = '; '.join(parts)
    return text, r0, extra, per
def table(slug, level, fid):
    L = ["| Heroes | Easy | Normal | Hard |", "|---|---|---|---|"]
    for h in (3, 4):
        L.append(f"| {h} | " + " | ".join(at(slug, level, h, fid, R)[0] for R in (600, 1000, 1450)) + " |")
    return "\n".join(L)
