import json, random, copy, collections, replayE as R, mapsim as M, mirror as MI
L1=[r for r in (json.loads(l) for l in open(__import__('os').environ.get('RESULTS', '/mnt/user-data/uploads/Lantern/test-results') + '/L1/chain-L1-data.jsonl') if l.strip()) if r.get('type')=='fight']
base=[f for f in R.load() if f['mod']=='mine' and f['fid']=='F2'][0]
C=collections.Counter(); ctx={'in':0}
oa=M.Mission.foe_attack
def fa(s,f,h):
    ctx['in']=1; C['att']+=1; C['att_'+('C' if f.num==1 else 'd')]+=1; t=s.st['taken']; oa(s,f,h); ctx['in']=0
    if s.st['taken']>t: C['hit']+=1
M.Mission.foe_attack=fa
oft=M.Mission.foe_turn
def ft(s,f):
    if f.alive: C['fturn']+=1; C['held']+= (f.incap or f.asleep)
    oft(s,f)
M.Mission.foe_turn=ft
def setup(r):
    f=copy.deepcopy(base); f['r']=r; f['c']='K4X'; f['step']='2.1'
    S,_=R.setup(f); S=MI.fix_foes(f,S); return f,S
if __name__=='__main__':
  for k,r in enumerate(L1):
    f,S=setup(r); hs=MI.hero_squares(f,S); fo=MI.real_order(f,S)
    random.seed(9); C.clear(); N=600; RD=0
    for _ in range(N):
        m=M.Mission('Normal',S['lvl'],4); MI.start(f,S,m); m.force_order=fo
        x=m.fight(S['b'],hs,S['fs']); RD+=x.get('rounds',0)
    print('run',k+1,'rounds %.1f'%(RD/N),{a:round(v/N,1) for a,v in sorted(C.items())})
    print('   hero squares',hs,'foes',[(s[0]['name'][:6],s[1]) for s in S['fs']], 'hp/ac', {h['name']:(h['hp'],h['ac']) for h in r['heroes']})
