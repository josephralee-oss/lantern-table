import sys, copy, random, statistics, replay as RP, mapsim as M
# real d20s in order (from the files)
D={'B4 Cake chapel':dict(order=['Tamsin','Hilda','f*','Sereth','Pip','f1'],foe=[4,11,3,12,13,10,7,1], Tamsin=[6,17,11], Hilda=[7,17], Sereth=[18,14]),
   'B3 Pirates pond':dict(order=['Tamsin','Hilda','Sereth','f*','Pip','f1'],foe=[10,11,1,10,4,4,7,6], Tamsin=[10,1,5,9], Hilda=[4,10,8], Sereth=[16,12])}
USE_ORDER=len(sys.argv)>4
row=[r for r in RP.R if r[0]==sys.argv[1]][0]; N=int(sys.argv[2]); show=int(sys.argv[3])
Q={}; LOG=[]
orig_randint=random.Random.randint
def make_inject():
    fa=M.Mission.foe_attack
    def foe_attack(s,f,h):
        q=Q['foe']; hp=h.hp
        if q:
            v=q.pop(0); calls=[0]
            old=M.R.randint
            def ri(a,b):
                if (a,b)==(1,20) and calls[0]==0: calls[0]+=1; return v
                return old(a,b)
            M.R.randint=ri
            try: r=fa(s,f,h)
            finally: M.R.randint=old
        else: v='rnd'; r=fa(s,f,h)
        LOG.append(f"  R{s.st['rounds']} {f.name[:14]:14s} at {f.pos} attacks {h.name} (AC {h.ac}) d20 {v}: {'HIT '+str(hp-h.hp) if h.hp<hp else 'miss'}")
        return r
    M.Mission.foe_attack=foe_attack
    ro=M.Mission.roll
    def roll(s,*a,**k):
        nm=getattr(getattr(s,'actor',None),'name','?'); q=Q.get(nm,[])
        if q:
            v=q.pop(0); calls=[0]; old=M.R.randint
            def ri(x,y):
                if (x,y)==(1,20) and calls[0]==0: calls[0]+=1; return v
                return old(x,y)
            M.R.randint=ri
            try: r=ro(s,*a,**k)
            finally: M.R.randint=old
        else: v='rnd'; r=ro(s,*a,**k)
        LOG.append(f"  R{s.st['rounds']} {nm:14s} attack roll d20 {v}: {'hit' if r else 'miss'}")
        return r
    M.Mission.roll=roll
    hf=M.Mission.hurt_foe
    def hurt(s,f,n):
        a=f.alive; r=hf(s,f,n); LOG.append(f"     -> {f.name[:14]} takes {n}{' DOWN' if a and not f.alive else ''}"); return r
    M.Mission.hurt_foe=hurt
    wk=M.Mission.walk
    def walk(s,u,dest,prev,en):
        p=u.pos; r=wk(s,u,dest,prev,en); LOG.append(f"  R{s.st['rounds']} {u.name[:14]:14s} moves {p} -> {u.pos}"); return r
    M.Mission.walk=walk
make_inject()
if len(sys.argv)>5: M.OPT.update({k:True for k in sys.argv[5].split(',')})
if len(sys.argv)>5: M.OPT.update({k:True for k in sys.argv[5].split(',')})
name,mod,fid,rating,H,gear,marks,fsq,real=row
b,hsq,fs,tr,ok,nf=RP.setup(row)
print('foes:',[(sp['name'],sp['hp'],sp.get('attacks',1),sp['dmg'],q) for sp,q in fs]); print('heroes:',list(zip(M.ORDER,hsq)))
taken=[]; random.seed(3)
for i in range(N):
    for k,v in D[name].items():
        if k!='order': Q[k]=list(v)
    if USE_ORDER:
        od=D[name]['order']; rank=lambda key: 1000-100*od.index(key)
        fs2=[]
        for j,(sp,q) in enumerate(fs):
            sp=dict(sp); sp['init']=rank('f1' if j==0 else 'f*'); fs2.append((sp,q))
    else: fs2=fs
    LOG.clear()
    m=M.Mission('Normal',1,4); m.L=copy.deepcopy(M.LV[1])
    if gear.get('barbed'): w=list(m.L['Tamsin']['bow']); w[3]+=1; m.L['Tamsin']['bow']=tuple(w)
    if gear.get('holy'): w=list(m.L['Pip']['flame']); w[2]+=1; m.L['Pip']['flame']=tuple(w)
    for nm,(q,hp,ac,sl,po) in H.items(): h=m.H[nm]; h.hp=hp; h.ac=ac; m.slots[nm]=sl; m.pots[nm]=po
    m.marks=marks; m.fightno=int(fid[1])-1; m.chal=None
    if USE_ORDER:
        for nm in m.H: m.H[nm].init=rank(nm)
    st=m.fight(b,hsq,fs2); taken.append(st['taken'])
    if i<show: print(f"--- run {i+1}: taken {st['taken']}, rounds {st['rounds']}"); print('\n'.join(LOG))
print(f"{name}: real {real} | sim with real d20s: mean {statistics.mean(taken):.1f}, share at or below real {sum(t<=real for t in taken)/N:.0%}")
