import json, sys, copy, random, statistics, importlib, resize as RS, mapsim as M, pages2 as PG2
cal=json.load(open('cal2_before_activetraps.json')); cur=json.load(open('curves2_before_activetraps.json'))
# hero: (square, hp, ac, slots, pots); gear flags; marks; foes squares leader first; real damage taken
R=[
 ('B1 Dragon farm road','dragon','F1',1000,{'Hilda':('Lynx B5',12,18,0,1),'Pip':('Lynx D5',10,17,2,2),'Tamsin':('Lynx C5',12,14,2,1),'Sereth':('Lynx C4',10,15,1,1)},dict(holy=1),2,['Lynx C2','Lynx B2','Lynx D2'],5),
 ('B1 Dragon vault','dragon','F2',1000,{'Hilda':('Toad B2',9,18,0,1),'Pip':('Toad D2',10,17,0,2),'Tamsin':('Toad C2',12,14,2,1),'Sereth':('Toad A2',10,15,0,2)},dict(holy=1),0,['Newt A2','Newt B2','Newt B3','Newt B4'],32),
 ('B1 Goblin queen','goblin','F2',1120,{'Hilda':('Eel D5',12,18,0,0),'Pip':('Eel D3',10,17,0,0),'Tamsin':('Eel D2',12,15,2,0),'Sereth':('Eel C2',10,15,1,1)},dict(holy=1,barbed=1),1,['Eel C4','Eel B4','Eel D4','Eel C5'],3),
 ('B3 Cake market','cake','F1',1000,{'Hilda':('Wolf E2',13,18,0,1),'Pip':('Wolf E4',10,17,1,2),'Tamsin':('Wolf E3',12,14,2,1),'Sereth':('Wolf D3',10,15,1,1)},dict(barbed=1),1,['Wolf B2','Wolf B4','Wolf A2','Wolf B5'],10),
 ('B3 Cake chapel','cake','F2',1000,{'Hilda':('Swan C5',13,18,0,1),'Pip':('Swan C4',7,17,0,2),'Tamsin':('Swan B4',12,14,2,0),'Sereth':('Swan D4',10,15,0,2)},dict(barbed=1),1,['Swan C2','Swan B2','Swan D2'],6),
 ('B3 Pirates pond','pirates','F1',1158,{'Hilda':('Otter A1',15,18,0,1),'Pip':('Otter B1',10,17,2,2),'Tamsin':('Otter C1',12,15,2,0),'Sereth':('Otter D1',10,15,1,2)},dict(holy=1,barbed=1),2,['Otter C3','Otter B3','Otter C4','Otter D3'],4),
 ('B3 Pirates mill','pirates','F2',1158,{'Hilda':('Heron A2',15,18,0,2),'Pip':('Heron A3',7,17,0,1),'Tamsin':('Heron A4',8,15,2,0),'Sereth':('Heron B2',5,15,0,2)},dict(holy=1,barbed=1),0,['Heron E3','Heron D2','Heron D4','Heron E2'],20),
 ('B4 Pirates pond','pirates','F1',1000,{'Hilda':('Otter A1',15,18,0,1),'Pip':('Otter B1',10,17,2,2),'Tamsin':('Otter C1',12,14,2,1),'Sereth':('Otter D1',10,15,1,1)},dict(),2,['Otter C3','Otter B3','Otter C4','Otter D3'],6),
 ('B4 Pirates mill','pirates','F2',1000,{'Hilda':('Heron A2',9,18,0,1),'Pip':('Heron A3',10,17,0,2),'Tamsin':('Heron A4',7,14,2,2),'Sereth':('Heron B2',10,15,0,1)},dict(),0,['Heron E3','Heron D2','Heron D4'],29),
 ('B4 Cake market','cake','F1',1130,{'Hilda':('Wolf E2',15,18,0,1),'Pip':('Wolf E3',10,17,2,1),'Tamsin':('Wolf E4',12,15,2,2),'Sereth':('Wolf D3',10,15,1,1)},dict(holy=1),2,['Wolf B2','Wolf B4','Wolf A2','Wolf B5'],10),
 ('B4 Cake chapel','cake','F2',1130,{'Hilda':('Swan C5',14,18,0,1),'Pip':('Swan B4',4,17,1,1),'Tamsin':('Swan C4',12,15,2,2),'Sereth':('Swan D4',10,15,0,1)},dict(holy=1),1,['Swan C2','Swan B2','Swan D2','Swan B1'],0),
 ('B6 Thornwick mill','thornwick','F1',1000,{'Hilda':('Heron E2',15,18,0,1),'Pip':('Heron D2',10,17,2,2),'Tamsin':('Heron E3',12,14,2,1),'Sereth':('Heron D3',10,15,1,1)},dict(barbed=1),2,['Otter A2','Otter B2','Otter A1','Otter B1','Otter C2'],17),
 ('B6 Thornwick green','thornwick','F2',1000,{'Hilda':('Stag C3',15,18,0,1),'Pip':('Stag C2',10,17,0,2),'Tamsin':('Stag D3',8,15,2,1),'Sereth':('Stag C4',10,15,0,2)},dict(barbed=1),0,['Lynx B1','Lynx B2','Lynx D3','Lynx D4'],4),
 ('B6 Crowfoot yard','crowfoot','F1',1133,{'Hilda':('Ram C1',15,18,0,1),'Pip':('Ram B2',10,17,2,2),'Tamsin':('Ram C2',12,15,2,1),'Sereth':('Ram D2',10,15,1,3)},dict(holy=1,barbed=1),2,['Ram C4','Ram B4','Ram D4','Ram C5'],0),
 ('B6 Crowfoot vault','crowfoot','F2',1133,{'Hilda':('Adder A2',15,18,0,1),'Pip':('Adder B2',10,17,0,2),'Tamsin':('Adder C2',12,15,2,1),'Sereth':('Adder D2',10,15,0,3)},dict(holy=1,barbed=1),0,['Adder C4','Adder B4','Adder D4','Adder A4'],24),
]
FA={('dragon','F1'):{'Lynx':(1,1)},('dragon','F2'):{'Newt':(1,1)},('goblin','F1'):{'Stag':(1,1)},('goblin','F2'):{'Eel':(1,1)},
 ('cake','F1'):{'Wolf':(1,1)},('cake','F2'):{'Swan':(1,1)},('pirates','F1'):{'Otter':(1,1)},('pirates','F2'):{'Heron':(1,1)},
 ('crowfoot','F1'):{'Ram':(1,1)},('crowfoot','F2'):{'Raven':(1,1)},('thornwick','F1'):{'Heron':(1,1),'Otter':(6,1),'Fox':(11,1)},('thornwick','F2'):{'Stag':(1,1),'Lynx':(6,1)}}
def setup(row):
    name,mod,fid,rating,H,gear,marks,fsq,real=row
    MAP=importlib.import_module(mod).MAP; c=cal[mod+'@1']['4']; s=PG2.s_of(cur[mod+'@1']['4'],4)(rating)
    G=RS.G3(MAP,*c); b,hs,foes,tr=RS.build(MAP,G,1,4,s,(fid,))[0]
    fa=FA[(mod,fid)]; ok=True
    def sq(q,default):
        f=q.split()[0]
        if f not in fa: return default, False
        return b.name(fa,q), True
    fs=[]; 
    for i,(spec,dq) in enumerate(foes[:len(fsq)]):
        p,o=sq(fsq[i],dq); ok&=o; fs.append((spec,p))
    hsq=[]
    for i,nm in enumerate(M.ORDER):
        p,o=sq(H[nm][0],hs[i]); ok&=o; hsq.append(p)
    return b,hsq,fs,tr,ok,len(foes)
def run(row,N,opt):
    name,mod,fid,rating,H,gear,marks,fsq,real=row
    b,hsq,fs,tr,ok,nf=setup(row)
    if None in hsq: return None
    M.OPT.clear(); M.OPT.update(opt); random.seed(5); out=[]
    for _ in range(N):
        m=M.Mission('Normal',1,4); m.L=copy.deepcopy(M.LV[1])
        if gear.get('barbed'): w=list(m.L['Tamsin']['bow']); w[3]+=1; m.L['Tamsin']['bow']=tuple(w)
        if gear.get('holy'): w=list(m.L['Pip']['flame']); w[2]+=1; m.L['Pip']['flame']=tuple(w)
        for nm,(q,hp,ac,sl,po) in H.items():
            h=m.H[nm]; h.hp=hp; h.ac=ac; m.slots[nm]=sl; m.pots[nm]=po
        m.marks=marks; m.fightno=int(fid[1])-1
        m.chal=dict(tr['challenge']) if tr and tr.get('challenge') else None
        out.append(m.fight(b,hsq,fs)['taken'])
    return out,ok,nf
if __name__=='__main__':
    N=int(sys.argv[1]); tot={'off':[], 'on':[], 'tank':[], 'grp':[]}; realt=[]
    print('fight / real / now (pct) / focus (pct) / focus+tank (pct)')
    for row in R:
        res={}
        for k,opt in (('off',{}),('on',{'focus':True}),('tank',{'focus':True,'tank':True}),('grp',{'groupinit':True})):
            r=run(row,N,opt)
            if r is None: res=None; break
            out,ok,nf=r; res[k]=(statistics.mean(out),sum(x<=row[8] for x in out)/len(out),ok,nf)
        if res is None: print(row[0],'skipped (square off board)'); continue
        realt.append(row[8]); [tot[k].append(res[k][0]) for k in tot]
        print(f"{row[0]:22s} {row[8]:5d} | {res['off'][0]:6.1f} {res['off'][1]:4.0%} | {res['on'][0]:6.1f} {res['on'][1]:4.0%} | {res['tank'][0]:6.1f} {res['tank'][1]:4.0%} | {res['grp'][0]:6.1f}")
    print(f"{'TOTAL':22s} {sum(realt):5d} | {sum(tot['off']):6.1f}      | {sum(tot['on']):6.1f}      | {sum(tot['tank']):6.1f}      | {sum(tot['grp']):6.1f}")
