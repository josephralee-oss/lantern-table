# Moves engine only, hero level 2 sets, with the foes' luck out. Runs the sets four at a time.
import json,re,os,subprocess,sys,concurrent.futures as cf
src=open('regress.py').read(); ns={}; exec(src[:src.index('def run(')],ns)
SETS=[x for x in ns['SETS'] if x[1]==2 and x[6]]
lk=subprocess.run([sys.executable,'luck.py'],env=dict(os.environ,PYTHONPATH='.'),capture_output=True,text=True).stdout
L={}
for l in lk.split('\n'):
    c=[x.strip() for x in l.split('|')]
    if len(c)>7 and c[2].isdigit(): L[c[1]]=(float(c[6].split()[0].replace(',','')), float(c[7].split()[0].replace(',','')))
def one(x):
    lab,lv,rec,step,mod,fid,me=x
    env=dict(os.environ,PYTHONPATH='.',CAL='cal2.json',CUR='curves2.json',N=os.environ.get('N','300'),RGLOB=rec,**me)
    if fid: env['FIGHT']=fid
    o=subprocess.run([sys.executable,'replay_l2.py'],env=env,capture_output=True,text=True,timeout=900).stdout
    m=re.search(r'\| ALL \| \| ([\d.]+) \| ([\d.]+) \| \d+% \| [\d.]+, [\d.]+ \| ([\d.]+), ([\d.]+) \| ([\d.]+), ([\d.]+) \|',o)
    n=sum(1 for l in open(rec) if l.strip() and json.loads(l).get('type')=='fight' and (fid is None or json.loads(l).get('fight')==fid))
    return lab,n,(float(m.group(1)),float(m.group(2)),float(m.group(5)),float(m.group(6))) if m else None
with cf.ThreadPoolExecutor(4) as ex: rows=list(ex.map(one,SETS))
tr=ta=te=0; maps={}
for lab,n,v in rows:
    if not v: print(lab,'FAILED'); continue
    real,eng,rf,ef=v; adj=L.get(lab,(real,real))[1] if lab in L else real
    print(f"{lab:28s} n={n} real {real:5.1f} luck-out {adj:5.1f} engine {eng:5.1f}  raw {100*eng/real:4.0f}%  luck-out {100*eng/adj:4.0f}%  falls {rf:.2f}/{ef:.2f}")
    tr+=real*n; ta+=adj*n; te+=eng*n; k=lab.split(' F')[0]; a=maps.setdefault(k,[0,0,0]); a[0]+=real*n; a[1]+=adj*n; a[2]+=eng*n
for k,a in maps.items(): print(f"MAP {k}: raw {100*a[2]/a[0]:.0f}%  luck-out {100*a[2]/a[1]:.0f}%")
print(f"ALL: raw {100*te/tr:.0f}%  luck-out {100*te/ta:.0f}%"); print('luck keys',list(L)[:3])
