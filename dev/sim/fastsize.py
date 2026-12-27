# 4-hero re-size for the listed maps: warm-started search, then the curve, two maps at a time.
import json, sys, time, os
from multiprocessing import Pool
import resize as RS, pages2 as PG2
H = int(os.environ.get('H', 4))
def job(ml):
    mod, lv, w = ml; t = time.time()
    _, _, _, c = RS.solve((mod, lv, H, w))
    return mod, lv, c, time.time() - t
def cjob(ml):
    mod, lv, calall = ml; t = time.time(); PG2.cal = calall
    _, _, _, out = PG2.curve((mod, lv, H)); return mod, lv, out, time.time() - t
if __name__ == '__main__':
    maps = [(a.split(':')[0], int(a.split(':')[1])) for a in sys.argv[1:]]
    def save(path, obj):
        json.dump(obj, open(path + '.tmp', 'w'), indent=0); os.replace(path + '.tmp', path)
    cal = json.load(open('cal2.json'))
    with Pool(2) as p:
        for mod, lv, c, dt in p.imap_unordered(job, [(m, l, (lambda w: [w[0], w[1], None] if os.environ.get('NOWARM3') else w)(list(cal.get(f'{m}@{l}', {}).get(str(H), [None, None, None])))) for m, l in maps]):
            cal.setdefault(f'{mod}@{lv}', {})[str(H)] = c; save('cal2.json', cal)
            print(f'size h{H} {mod} {lv} {[round(x, 3) if x else x for x in c]} {dt:.0f}s', flush=True)
        cur = json.load(open('curves2.json'))
        for mod, lv, out, dt in p.imap_unordered(cjob, [(m, l, cal) for m, l in maps]):
            cur.setdefault(f'{mod}@{lv}', {})[str(H)] = out; save('curves2.json', cur)
            print(f'curve h{H} {mod} {lv} {dt:.0f}s', flush=True)
    print('DONE', flush=True)
