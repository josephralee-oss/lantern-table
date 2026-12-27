# The raise needed at each rating, from a stepcurve.py result. python3 stepraise.py MOD STEP
import json, sys, pages as PG
def mono(pts):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    # pool-adjacent-violators for a non-decreasing fit
    blocks = [[y, 1] for y in ys]; out = []
    for b in blocks:
        out.append(b)
        while len(out) > 1 and out[-2][0] / out[-2][1] > out[-1][0] / out[-1][1]:
            a = out.pop(); out[-1][0] += a[0]; out[-1][1] += a[1]
    fit = []
    for s, n in out: fit += [s / n] * n
    return xs, fit
def inv(xs, fit, d):
    for i in range(1, len(xs)):
        if fit[i] >= d:
            if fit[i] == fit[i - 1]: return xs[i]
            return xs[i - 1] + (d - fit[i - 1]) / (fit[i] - fit[i - 1]) * (xs[i] - xs[i - 1])
    return None
RANGE = {'Easy': range(500, 801, 50), 'Normal': range(800, 1301, 50), 'Hard': range(1300, 1701, 50)}
def raises(cur):
    res = {}
    for m, pts in cur.items():
        xs, fit = mono(pts)
        for r in RANGE[m]:
            x = inv(xs, fit, PG.D(r, 4)); res[(m, r)] = None if x is None else round(x - r)
    return res
if __name__ == '__main__':
    mod, tag = sys.argv[1], sys.argv[2]; cur = json.load(open(f'steptest/curve_{mod}_{tag}.json')); R = raises(cur)
    for (m, r), v in sorted(R.items(), key=lambda t: t[0][1]): print(m, r, v)
