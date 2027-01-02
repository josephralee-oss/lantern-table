import json,collections,itertools
D=json.load(open('combos-2jan.json')); ALL=['Hilda','Brannoc','Pip','Corin','Tamsin','Sereth']
P=collections.defaultdict(collections.Counter)   # party -> sums over 10 fights of per-fight means
H=collections.defaultdict(collections.Counter); nf=0; byfight=collections.defaultdict(dict)
for mp,rows in D.items():
    C={}
    for k,v in rows: C[tuple(k)]=v
    keys={k[0] for k in C}
    for key in keys:
        fid,party=key.split(' ',1); n=C[key,'n']; nf+=1
        for m in ('hp','falls','rounds','lost'): P[party][m]+=C.get((key,m),0)/n
        P[party]['fights']+=1; byfight[mp+' '+fid][party]=C[key,'hp']/n
        for h in party.split('+'):
            for m in ('dealt','taken','fell'): H[h][m]+=C.get((key,m+' '+h),0)/n; P[party][m+' '+h]+=C.get((key,m+' '+h),0)/n
            H[h]['n']+=1
print('PARTIES (mean a fight over 10 fights): hp lost, falls, rounds, lost%')
for party,c in sorted(P.items(),key=lambda x:x[1]['hp']):
    f=c['fights']; print(f"{party:28s} {c['hp']/f:5.1f} {c['falls']/f:5.2f} {c['rounds']/f:5.2f} {100*c['lost']/f:4.0f}%")
print('\nHERO IN/OUT: mean party hp lost and falls with the hero (10 parties) and without (5)')
for h in ALL:
    i=[c for p,c in P.items() if h in p.split('+')]; o=[c for p,c in P.items() if h not in p.split('+')]
    m=lambda L,k: sum(c[k]/c['fights'] for c in L)/len(L)
    print(f"{h:8s} with {m(i,'hp'):5.1f} hp {m(i,'falls'):.2f} falls {m(i,'rounds'):.2f} rds {100*m(i,'lost'):.0f}% lost | without {m(o,'hp'):5.1f} hp {m(o,'falls'):.2f} falls {m(o,'rounds'):.2f} rds {100*m(o,'lost'):.0f}% lost | own: dealt {H[h]['dealt']/H[h]['n']:.1f} taken {H[h]['taken']/H[h]['n']:.1f} fell {H[h]['fell']/H[h]['n']:.2f}")
print('\nSWAPS: replacing A by B with the other three fixed (mean change in hp lost, falls)')
for a,b in itertools.permutations(ALL,2):
    if ALL.index(a)>ALL.index(b): continue
    dh=[];df=[]
    for rest in itertools.combinations([x for x in ALL if x not in (a,b)],3):
        pa='+'.join(x for x in ALL if x in rest+(a,)); pb='+'.join(x for x in ALL if x in rest+(b,))
        dh.append(P[pb]['hp']/P[pb]['fights']-P[pa]['hp']/P[pa]['fights']); df.append(P[pb]['falls']/P[pb]['fights']-P[pa]['falls']/P[pa]['fights'])
    print(f"{a}->{b}: hp {sum(dh)/len(dh):+.1f} falls {sum(df)/len(df):+.2f}")
print('\nBY FIGHT: old party vs new party vs best vs worst')
for f,d in sorted(byfight.items()):
    b=min(d,key=d.get); w=max(d,key=d.get); print(f"{f:16s} old {d['Hilda+Pip+Tamsin+Sereth']:5.1f} new {d['Hilda+Brannoc+Pip+Corin']:5.1f} best {b} {d[b]:.1f} worst {w} {d[w]:.1f}")
