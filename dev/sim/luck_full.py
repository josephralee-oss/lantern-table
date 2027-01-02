import json,os,subprocess,sys,collections,concurrent.futures as cf
src=open('regress.py').read(); ns={}; exec(src[:src.index('def run(')],ns)
def one(x):
    lab,lv,rec,step,mod,fid,me=x
    env=dict(os.environ,PYTHONPATH='.',CAL='cal2.json',CUR='curves2.json',**me)
    if fid: env['FIGHT']=fid
    p=subprocess.run([sys.executable,'rulewalk2.py',rec],env=env,capture_output=True,text=True,timeout=500)
    l=[y for y in p.stdout.split('\n') if y.startswith('LUCK2 ')]
    return lab,(json.loads(l[0][6:]) if l else p.stderr[-300:]+p.stdout[-200:])
with cf.ThreadPoolExecutor(4) as ex: res=list(ex.map(one,[x for x in ns['SETS'] if x[1]==2 and x[6]]))
T=collections.defaultdict(lambda:[0,0,0,0]); out={}
for lab,d in res:
    if isinstance(d,str): print('FAIL',lab,d); continue
    out[lab]=d
    for k,v in d.items():
        for g in ('ALL','new' if 'new' in lab else 'old'):
            for i in range(4): T[g,k][i]+=v[i]
    f=d.get('foes: damage (hit, critical and damage dice)',[0,1,1]); h=d.get('heroes: weapon',[0,1,1]); sp=d.get('heroes: spell attack',[0,0,0])
    print(f"{lab:36s} foes dmg made/due {f[2]/f[1]:.2f} ({f[0]} rolls)   heroes hits made/due {(h[2]+sp[2])/(h[1]+sp[1]):.2f} ({h[0]+sp[0]} rolls)")
for (g,k),v in sorted(T.items()): print(f"{g:4s} {k:48s} n={v[0]} due {v[1]:.1f} made {v[2]:.1f} ratio {v[2]/v[1]:.3f}" + (f" sd {v[3]**.5:.1f}" if v[3] else ''))
json.dump(out,open('/tmp/luck2.json','w'))
