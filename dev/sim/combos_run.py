import json,os,subprocess,sys,collections,concurrent.futures as cf
R='../tests/l2-records/'; FT='../tests/fight-tests/'
MAPS=[('Ridge','ridge','1.3',R+'ridge-f1-2jan-data.jsonl',R+'ridge-f1-new-2jan-data.jsonl',R+'ridge-f2-2jan-data.jsonl'),
      ('Mine','mine','2.1',FT+'mine-f1/data.jsonl',R+'mine-f1-new-1jan-data.jsonl',R+'mine-f2-2jan-data.jsonl'),
      ('Valley Road','valley','1.3',R+'valley-f1-2jan-data.jsonl',R+'valley-f1-new-2jan-data.jsonl',R+'valley-f2-2jan-data.jsonl'),
      ('Pantry','pantrymap','2.1',R+'pantry-f1-2jan-data.jsonl',R+'pantry-f1-new-2jan-data.jsonl',R+'pantry-f2-2jan-data.jsonl'),
      ('Circus','circus','2.1',R+'circus-f1-2jan-data.jsonl',R+'circus-f1-new-2jan-data.jsonl',R+'circus-f2-l2-2jan-data.jsonl')]
def one(m):
    env=dict(os.environ,PYTHONPATH='.',CAL='cal2.json',CUR='curves2.json',RMAP=m[1],RSTEP=m[2],N=os.environ.get('N','150'))
    p=subprocess.run([sys.executable,'combos.py',m[3],m[4],m[5]],env=env,capture_output=True,text=True,timeout=3000)
    try: return m[0],json.loads(p.stdout.strip().split('\n')[-1])
    except Exception: return m[0],p.stderr[-500:]
with cf.ThreadPoolExecutor(5) as ex: res=list(ex.map(one,MAPS))
out={}
for nm,d in res:
    if isinstance(d,str): print('FAIL',nm,d); continue
    out[nm]=d
json.dump(out,open('combos-2jan.json','w')); print('done',list(out))
