import json, copy, importlib, sys, mapsim as M, resize as RS, pages2 as PG2, pages as PG
cal=json.load(open('cal2.json')); cur=json.load(open('curves2.json'))
mod=sys.argv[1] if len(sys.argv)>1 else 'pantrymap'; LVL=int(sys.argv[2]) if len(sys.argv)>2 else 3
MAP=importlib.import_module(mod).MAP; c=cal[f'{mod}@{LVL}']['4']; f=PG2.s_of(cur[f'{mod}@{LVL}']['4'],4)
base=copy.deepcopy(M.LV[LVL])
def apply(v):
    L=copy.deepcopy(base)
    if 'hp' in v: L['Hilda']['hp']+=6; L['Pip']['hp']-=4; L['Tamsin']['hp']+=1; L['Sereth']['hp']+=10
    if 'off' in v:
        w=list(L['Hilda']['w']); w[0]+=1; L['Hilda']['w']=tuple(w)
        b=list(L['Tamsin']['bow']); b[0]+=1; L['Tamsin']['bow']=tuple(b)
        b=list(L['Sereth']['bolt']); b[-1]+=1; L['Sereth']['bolt']=tuple(b)
        fl=list(L['Pip']['flame']); fl[-1]+=1; L['Pip']['flame']=tuple(fl)
    if 'ac' in v: L['Hilda']['ac']+=1
    if 'pots' in v: L['Pip']['pots']=3
    if 'more' in v:
        w=list(L['Hilda']['w']); w[3]+=1; L['Hilda']['w']=tuple(w)
        b=list(L['Tamsin']['bow']); b[3]+=1; L['Tamsin']['bow']=tuple(b)
        L['Hilda']['ac']+=1; L['Tamsin']['ac']+=1
    M.LV[LVL]=L
def drops(rt,v,n=1200):
    apply(v); rows=RS.sim(MAP,c,LVL,4,f(rt),'Normal',n,11); M.LV[LVL]=copy.deepcopy(base)
    return sum(r['capped'] for r in rows)/len(rows)
if __name__=='__main__':
    for v in [(),('hp',),('off',),('ac',),('pots',),('off','ac','pots'),('hp','off','ac','pots')]:
        print('%-22s'%('+'.join(v) or 'baseline'),'drops at 1000: %.2f'%drops(1000,v),' target %.2f'%PG.D(1000,4))
