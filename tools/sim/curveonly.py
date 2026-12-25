import json, sys, os, time
import pages2 as PG2
H = int(os.environ.get('H', 4))
mod, lv = sys.argv[1].split(':'); lv = int(lv); t = time.time()
PG2.cal = json.load(open('cal2.json'))
_, _, _, out = PG2.curve((mod, lv, H))
cur = json.load(open('curves2.json')); cur.setdefault(f'{mod}@{lv}', {})[str(H)] = out
json.dump(cur, open('curves2.json.tmp', 'w'), indent=0); os.replace('curves2.json.tmp', 'curves2.json')
print('curve', mod, lv, round(time.time() - t), 's')
