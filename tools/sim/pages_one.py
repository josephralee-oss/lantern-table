import json, sys
M = sys.argv[1]
from multiprocessing import Pool
import pages2 as PG2
if __name__ == '__main__':
    with Pool(2) as p:
        for mod, level, h, out in p.imap_unordered(PG2.curve, [(M, 1, 4), (M, 1, 3)]):
            cur = json.load(open('curves2.json')); cur.setdefault(PG2.key(mod, level), {})[str(h)] = out
            json.dump(cur, open('curves2.json', 'w')); print('curve', mod, level, h, flush=True)
