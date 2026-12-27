import json, random, copy, replayE as R, mapsim as M, mirror as MI
L1=[json.loads(l) for l in open(__import__('os').environ.get('RESULTS', '/mnt/user-data/uploads/Lantern/test-results') + '/L1/chain-L1-data.jsonl') if l.strip()]
L1=[r for r in L1 if r.get('type')=='fight']
base=[f for f in R.load() if f['mod']=='mine' and f['fid']=='F2'][0]
for k,r in enumerate(L1):
    f=copy.deepcopy(base); f['r']=r; f['c']='L1run%d'%(k+1)
    S,_=R.setup(f)
    hs=MI.hero_squares(f,S); fo=MI.real_order(f,S)
    random.seed(9); T=[];D=[];RD=[]
    for _ in range(500):
        m=M.Mission('Normal',S['lvl'],4); MI.start(f,S,m); m.force_order=fo
        x=m.fight(S['b'],hs,S['fs']); T.append(x.get('gross',x['taken'])); D.append(x['drops']); RD.append(x.get('rounds',0))
    st=sum(h['hp'] for h in r['heroes']); en=sum((r['end']['hp'] or {}).values())
    print(f['c'],'lvl',S['lvl'],'order',fo,'| HP lost real',st-en,'sim %.1f'%(sum(T)/500),'| drops real',r['end']['drops'],'sim %.2f'%(sum(D)/500),'| rounds real',r['end']['rounds'],'sim %.1f'%(sum(RD)/500))
