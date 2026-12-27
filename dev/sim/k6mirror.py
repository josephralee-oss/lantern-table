import json, random, replayE as R, mapsim as M, mirror as MI
MI.PLAYED['Z']='0305a8d'
T=['K6S','K6M','K6W']; out={}
for t in T:
    F=[r for r in (json.loads(l) for l in open(f'{__import__("os").environ.get("RESULTS", "/mnt/user-data/uploads/Lantern/test-results")}/{t}/chain-{t}-data.jsonl') if l.strip()) if r.get('type')=='fight']
    for i,r in enumerate(F):
        nm=r.get('name','').lower(); fid='F1' if 'rat' in nm else ('F2' if 'gloam' in nm or 'hooded' in nm else 'F3')
        f={'c':'Z'+t[2:],'step':'2.3','mod':'pantrymap','fid':fid,'nth':i+1,'r':r,'bought':''}
        S,why=R.setup(f)
        if not S: print(t,fid,'setup failed',why); continue
        S=MI.fix_foes(f,S); hs=MI.hero_squares(f,S); fo=MI.real_order(f,S)
        random.seed(7); D=[];N=1000
        for _ in range(N):
            m=M.Mission('Normal',S['lvl'],4); MI.start(f,S,m); m.force_order=fo
            D.append(m.fight(S['b'],hs,S['fs'])['drops'])
        e=r.get('end') or {}; rd=e.get('drops'); rd=len(rd) if isinstance(rd,list) else (sum(rd.values()) if isinstance(rd,dict) else (rd or 0))
        sd=sum(D)/N; le=sum(1 for x in D if x<=rd)/N; ge=sum(1 for x in D if x>=rd)/N
        print(t,fid,'lvl',S['lvl'],'| printed:',[(s[0]['name'][:12],s[0]['hp'],s[0].get('dmg')) for s in S['fs']][:2],'x%d'%len(S['fs']))
        print('    real foes:',[(x.get('name','')[:12],x.get('hp')) for x in r.get('foes',[])][:2],'x%d'%len(r.get('foes',[])),'| drops real',rd,'sim %.2f'%sd,'| P(sim<=real) %.2f  P(sim>=real) %.2f'%(le,ge))
        out[(t,fid)]=(rd,sd)
json.dump({f'{a}_{b}':v for (a,b),v in out.items()},open('k6mirror.json','w'))
