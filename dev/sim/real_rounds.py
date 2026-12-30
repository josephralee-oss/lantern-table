import json,sys
H=['Hilda','Pip','Tamsin','Sereth']
rs=[json.loads(l) for l in open(sys.argv[1]) if json.loads(l).get('type')=='fight' or json.loads(l).get('heroes')]
agg={k:dict(n=0,lost=0,foes_lost=0,standing=0,attacks=0,at_hilda=0,healed=0,falls=0,hits=0) for k in range(1,13)}
per=[]
for r in rs:
    hp={x['token']:x['hp'] for x in r['foes']}; R=r['end']['rounds']; lead=r['foes'][0]['token']
    hh={h['name']:h['hp'] for h in r['heroes']}; row={k:dict(lost=0,foes_lost=0,attacks=0,at_hilda=0,healed=0,falls=0,hits=0,who=[]) for k in range(1,13)}
    for t in r.get('turns') or []:
        k=min(max(int(t.get('round') or 1),1),12); w=t.get('who'); tg=t.get('target'); d=t.get('damage') or 0
        if w not in H and tg in H:
            n=2 if (w==lead and 'two' in str(t.get('action')).lower()) else 1
            if t.get('hit') is not None or d: row[k]['attacks']+=n; row[k]['at_hilda']+=n*(tg=='Hilda'); row[k]['hits']+= 1 if d else 0
            row[k]['lost']+=d; before=hh[tg]; hh[tg]=max(0,hh[tg]-d)
            if before>0 and hh[tg]==0: row[k]['falls']+=1; row[k]['who'].append(tg)
        elif tg in hp and w in H: row[k]['foes_lost']+=min(d,max(hp[tg],0)); hp[tg]-=d
        elif tg in hp and d: hp[tg]-=d   # fire and the like
        if (t.get('healing') or 0)>0 and tg in hh: row[k]['healed']+=t['healing']; hh[tg]=hh[tg]+t['healing']
        row[k]['standing']=sum(1 for v in hp.values() if v>0)
    last=len(r["foes"])
    for k in range(1,13):
        if k>R: row[k]['standing']=0
        elif 'standing' not in row[k]: row[k]['standing']=last
        last=row[k]['standing']
        for f in ('lost','foes_lost','standing','attacks','at_hilda','healed','falls','hits'): agg[k][f]+=row[k][f]
        agg[k]['n']+= R>=k
    per.append({k:(row[k]['lost'],row[k]['falls'],row[k]['who']) for k in range(1,R+1)})
n=len(rs)
print(json.dumps({k:{f:round(v/n,2) for f,v in a.items() if f!='n'}|{'still':round(100*a['n']/n)} for k,a in agg.items()}))
for i,p in enumerate(per): print('run',i+1,{k:v for k,v in p.items()},file=sys.stderr)
