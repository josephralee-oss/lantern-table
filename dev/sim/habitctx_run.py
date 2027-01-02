import json,os,subprocess,sys,collections
src=open('regress.py').read(); ns={}; exec(src[:src.index('def run(')],ns)
T=collections.Counter(); tup=lambda k: tuple(tup(x) if isinstance(x,list) else x for x in k)
for lab,lv,rec,step,mod,fid,me in ns['SETS']:
    if lv!=2 or not me: continue
    env=dict(os.environ,PYTHONPATH='.',CAL='cal2.json',CUR='curves2.json',K='20',**me)
    if fid: env['FIGHT']=fid
    p=subprocess.run([sys.executable,sys.argv[1],rec],env=env,capture_output=True,text=True,timeout=500)
    try: d=json.loads(p.stdout.strip().split('\n')[-1])
    except Exception: print('FAIL',lab,p.stderr[-400:]); continue
    for k,v in d: T[tup(k)]+=v
for nm in sorted({k[0] for k in T}):
    print('=====',nm)
    for cx in sorted({k[2] for k in T if k[0]==nm and k[1]=='turns'},key=str):
        n=T[nm,'turns',cx]
        print(f"-- {cx[1]}: {int(n)} turns | "+', '.join(f"{v} {T[nm,'real',cx,v]/n*100:.0f}/{T[nm,'eng',cx,v]/n*100:.0f}" for v in sorted({k[3] for k in T if k[0]==nm and k[1] in('real','eng') and k[2]==cx})))
print({k:v for k,v in T.items() if k[0]=='FAILED'})
