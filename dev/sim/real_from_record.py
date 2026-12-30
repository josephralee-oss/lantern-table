import json,sys
HEROES={'Hilda','Pip','Tamsin','Sereth'}
def real(r):
    foes={x['token']:x['hp'] for x in r['foes']}; lead=r['foes'][0]['token']; R=r['end']['rounds']
    dmg=[0]*R; fd=[0]*R; alive=[0]*R; by={h:0 for h in HEROES}; leadr=None; heal=0; fa=0; fh=0; ha=0; hh=0
    hp=dict(foes)
    for t in r.get('turns') or []:
        k=min(max(int(t.get('round') or 1),1),R)-1; d=t.get('damage') or 0; tg=t.get('target'); who=t.get('who')
        heal+=t.get('healing') or 0
        if who in HEROES and t.get('hit') is not None and tg in hp: ha+=1; hh+=bool(t.get('hit'))
        if who not in HEROES and t.get('hit') is not None and tg in HEROES: fa+=1; fh+=bool(t.get('hit'))
        if tg in HEROES and who not in HEROES: dmg[k]+=d; by[tg]+=d
        elif tg in hp:
            fd[k]+=min(d,max(hp[tg],0)); hp[tg]-=d
            if tg==lead and hp[tg]<=0 and leadr is None: leadr=k+1
        for j in range(k,R): alive[j]=sum(1 for v in hp.values() if v>0)
    return dict(rounds=R,hp_lost=sum(dmg),drops=r['end']['drops'],lead=leadr,by=by,dmg=dmg,fdmg=fd,alive=alive), dict(heal=heal,foe_att=fa,foe_hit=fh,hero_att=ha,hero_hit=hh,rec_hp_lost=r.get('hp_lost'))
if __name__=='__main__':
    tid,fid=sys.argv[1:3]
    r=next(json.loads(l) for l in open(f'/tmp/mir/{tid}/chain-{tid}-data.jsonl') if json.loads(l)['fight']==fid)
    a,b=real(r); print(json.dumps(a)); print(json.dumps(b),file=sys.stderr)
