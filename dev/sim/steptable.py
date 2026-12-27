# Average raise per map, campaign step and difficulty, from every steptest result. python3 steptable.py
import json, glob, stepraise as A
MID = {'Easy': range(500, 801, 50), 'Normal': range(850, 1251, 50), 'Hard': range(1350, 1651, 50)}
rows = []
for fn in sorted(glob.glob('steptest/curve_*.json')):
    mod, tag = fn[15:-5].rsplit('_', 1); R = A.raises(json.load(open(fn)))
    av = {}
    for m, rr in MID.items():
        v = [R[(m, r)] for r in rr if (m, r) in R and R[(m, r)] is not None]; av[m] = round(sum(v) / len(v)) if v else None
    rows.append((tag, mod, av))
for tag, mod, av in sorted(rows): print(f"{tag:6} {mod:10} Easy {av['Easy']}  Normal {av['Normal']}  Hard {av['Hard']}")
