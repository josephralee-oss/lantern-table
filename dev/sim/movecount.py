# Every move the table used against the moves engine's use of it, a fight, per hero (2 Jan 2027). python3 movecount.py ' F1' | ' F2'; writes /tmp/moves-<which>.json
import json,re,os,subprocess,sys,collections
src=open('regress.py').read(); ns={}; exec(src[:src.index('def run(')],ns)
which=sys.argv[1]; R=collections.Counter(); E=collections.Counter(); N=collections.Counter()
for lab,lv,rec,step,mod,fid,me in ns['SETS']:
    if lv!=2 or not me or which not in lab: continue
    g='new' if 'new' in lab else 'old'
    nf=sum(1 for l in open(rec) if l.strip() and json.loads(l).get('type')=='fight' and (not fid or json.loads(l).get('fight')==fid))
    env=dict(os.environ,PYTHONPATH='.',CAL='cal2.json',CUR='curves2.json',K=os.environ.get('K','30'),**me)
    if fid: env['FIGHT']=fid
    o=subprocess.run([sys.executable,'perhero.py',rec],env=env,capture_output=True,text=True,timeout=400).stdout
    hero=None
    for l in o.split('\n'):
        m=re.match(r'^(Hilda|Pip|Tamsin|Sereth|Brannoc|Corin): turns up real ([\d.]+), engine ([\d.]+)',l)
        if m: hero=m.group(1); N[g,hero]+=nf; R[g,hero,'(turns up)']+=float(m.group(2))*nf; E[g,hero,'(turns up)']+=float(m.group(3))*nf; continue
        for side,C in (('real moves: ',R),('engine moves: ',E)):
            if side in l and hero:
                for part in l.split(side,1)[1].split(', '):
                    mm=re.match(r'(.+) ([\d.]+)$',part.strip())
                    if mm: C[g,hero,mm.group(1)]+=float(mm.group(2))*nf
json.dump(dict(R={'|'.join(k):v for k,v in R.items()},E={'|'.join(k):v for k,v in E.items()},N={'|'.join(k):v for k,v in N.items()}),open('/tmp/moves-%s.json'%which.strip(),'w'))
print('done',which,dict(N))
