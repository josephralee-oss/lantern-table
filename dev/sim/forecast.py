# Forecast of one fight from the row the rating PAGE prints (read from the page itself, not rebuilt), table play, heroes fresh, traps off. 2 Jan 2027.
# FMAP=valley FPAGE=valley-road-rating-2-4 FRATING=1126 FFIGHT=1 PARTY=Hilda,Pip,Tamsin,Sereth N=600 PYTHONPATH=. CAL=cal2.json CUR=curves2.json python3 forecast.py
import os, re, importlib
os.environ.setdefault('LEVEL', '2'); MAPN = os.environ.get('FMAP', 'valley'); os.environ['MAP'] = 'dragon'
import best as B, calib as C
fid = 'F' + os.environ.get('FFIGHT', '1'); rating = int(os.environ['FRATING']); n = int(os.environ.get('N', 600))
page = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../v12/maps', os.environ['FPAGE'] + '.md'), encoding='utf8').read()
sec = re.split(r'^## ', page, flags=re.M); sec = [s for s in sec if s.startswith(fid + '.')][0]
rows = [l.split('|')[1:-1] for l in sec.split('\n') if re.match(r'\|\s*\d+\s*\|', l)]
row = max((r for r in rows if int(r[0]) <= rating), key=lambda r: int(r[0]), default=rows[0])
extra = max(0, round((rating - int(row[0])) / float(row[3])))
def part(txt, kind):
    m = re.match(r'\s*(?:(\d+) )?(.+?): (\d+) hit points, armour class (\d+), \+(\d+) to hit, (\d+)d(\d+)(?:\+(\d+))?(, two attacks a turn)?', txt)
    c, nm, hp, ac, hit, a, b, z, two = m.groups(); return (kind, nm, int(c or 1), (int(ac), int(hp), int(hit), f'{a}d{b}', int(z or 0), 2 if two else 1))
bits = row[1].split(';'); parts = [part(bits[0], 'leader')] + [part(x, 'minion') for x in bits[1:]]
D = importlib.import_module(MAPN); F = D.MAP[fid]
B.load(step=1, rating=1000)
B.FIGHTS[:] = [(F['board'], F['heroes'][:4], C.foes_from(parts, extra, F['foes'], F['minion'][0] if F.get('minion') else None, F.get('leader_range', 1), F.get('minion_kind')))]
B.EXTRA[:] = [dict(traps=0, hazards=F.get('hazards', []) if os.environ.get('HAZ') else [], challenge=None if os.environ.get('NOCHAL') else F.get('challenge'), sleeps=False)]
r = B.run(os.environ.get('PARTY', 'Hilda,Pip,Tamsin,Sereth').split(','), {}, n, 'table', 8, 1)
print(MAPN, fid, os.environ.get('PARTY', 'old').replace('Hilda,Pip,', ''), '| row', row[0].strip(), row[1].strip()[:70], '+%d' % extra, '| hp lost %.1f falls %.2f rounds %.1f lost %.0f%% partial %.0f%%' % (r['hp'], r['drops'], r['rounds'] + 2, 100 * r['lost'], 100 * r['partial']))
