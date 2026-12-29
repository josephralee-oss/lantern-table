# One-off for the second pass: rebuilds the six hero pages from the pages as they stood (/tmp/heroes), so that every
# level-up pick is written in full on the page of every hero who can draw it, in pool order. No entry is retyped by hand.
import re
def rd(f): return open(f,encoding='utf8').read()
H=['hilda','brannoc','pip','sereth','tamsin','corin']
ent=re.compile(r'^- \*\*(.+?)\.?\*\*(?: \((?:level|hero level) 4 on\))?\.? ?(?:\([A-Z][a-z]+\)\. )?Box: ([^.]+)\. Does: (.*?)(?: Card line: (.*))?$')
picks={}   # name -> (box, does, card) ; level-up picks, by owner page
own={}
start={}
for h in H:
    s=rd('/tmp/heroes/%s.md'%h); p1,p2=s.split('# PART 2: LEVEL-UP PICKS')
    for l in p2.split('\n'):
        m=ent.match(l)
        if m:
            n=m.group(1).strip('.'); v=(m.group(2),m.group(3).strip(),(m.group(4) or '').strip())
            key=(n if n!='Undead bane' else 'Undead bane')
            picks.setdefault((h,n),v); own.setdefault(n,[]).append(h)
    start[h]=[ent.match(l).groups() for l in p1.split('\n') if ent.match(l)]
# creation picks used in level-up pools
sh=rd('v12/stage-heroes.md')
cre={}
for l in sh.split('\n'):
    c=[x.strip() for x in l.split('|')]
    if len(c)>=6 and c[2] in('Traits','Abilities','Spell card'): cre[c[1]]=(c[2],c[3],c[4])
# pools from stage-levelup
lv=rd('v12/stage-levelup.md'); t=lv[lv.index('| Entry | Hilda'):]; rows=[[x.strip() for x in l.split('|')[1:-1]] for l in t.split('\n')[2:17]]
cols=['hilda','brannoc','pip','sereth','tamsin','corin']
pool={h:[r[i+1] for r in rows] for i,h in enumerate(cols)}
def find(h,n):
    if (h,n) in picks: return picks[(h,n)]
    for o in own.get(n,[]):
        if n=='Undead bane': continue
        return picks[(o,n)]
    if n in cre: return cre[n]
    raise SystemExit('no entry for %s %s'%(h,n))
def cell(x): return x.replace('|','/')
out={}
for h in H:
    s=rd('/tmp/heroes/%s.md'%h); N=h.capitalize()
    p1=s.split('# PART 2: LEVEL-UP PICKS')[0]
    body=[l for l in p1.split('\n')]
    i=[k for k,l in enumerate(body) if l.startswith('## %s at level 1'%N)][0]
    j=[k for k,l in enumerate(body) if l.startswith("## %s's pools"%N)][0]
    para=[l for l in body[i+1:j] if l.strip()]
    first=para[0]
    m=re.match(r"\*\*(.+?)\*\*, (.+?)\. (STR .+? CHA -?\d+)\. Hit points (\d+), armour class (.+?), move (.+?)\. (Attack with .+?)\. (?:(Spell attack .+?)\. )?Saves: (.+?)\. Carry limit (\d+)\. Gold (\d+)\. Spell slots: (.+?)\.$",first)
    assert m,first
    name,klass,abil,hp,ac,mv,atk,satk,saves,carry,gold,slots=m.groups()
    R=[('Who','**%s**, %s'%(name,klass)),('Abilities',abil),('Hit points',hp),('Armour class',ac),('Move',mv if 'square' in mv else mv+' squares'),('Attack',atk[len('Attack '):]),]
    if satk: R.append(('Spell attack',satk[len('Spell attack '):]))
    R+=[('Saves',saves),('Carry limit',carry),('Gold',gold),('Spell slots',slots)]
    for l in para[1:]:
        skills=None
        k=l.rfind('Skills: ')
        if k>=0: skills=l[k+8:].rstrip('.'); l=l[:k].strip()
        if l:
            if l.startswith('Starting cards'):
                a,b=l.split(': ',1); R.append((a,b.rstrip('.')))
            elif l.startswith('Loadout choice: '): R.append(('Loadout choice',l[16:].rstrip('.')))
            elif l.startswith('Spell cards: '): R.append(('Spell cards, and what is printed on the card',l[13:].rstrip('.')))
            else: R.append(('Printed on the card',l.rstrip('.')))
        if skills: R.append(('Skills',skills))
    pools=[l for l in body[j+1:] if l.startswith('**')]
    up=[l for l in pools if l.startswith('**Upgrade pool')][0]; now=[l for l in pools if l.startswith('**Now pool')][0]; lat=[l for l in pools if l.startswith('**Later pool')][0]
    ups=re.split(r'(?<=[."]) (?=[1-4]\. [A-Z][a-z]+ [a-z]|[1-4]\. [A-Z][a-z]+:)',up.split(':** ',1)[1]); assert len(ups)==4,ups
    def lst(x):
        x=x.split(':** ',1)[1].rstrip('.'); it=re.split(r'\. (?=\d+ )',x); assert len(it)==10,it
        return [re.sub(r'^\d+ ','',a) for a in it]
    nw,lt=lst(now),lst(lat)
    o=['# '+N,'','**When this page is used:** only when %s is in this game. Part 1 at hero creation, with `stage-heroes.md`, which gives the steps. Part 2 at a level-up, with `stage-levelup.md`, which gives the steps.'%N,'','# PART 1: HERO CREATION','','## %s at hero level 1'%N,'','| | |','|---|---|']
    o+=['| %s | %s |'%(a,cell(b)) for a,b in R]
    o+=['','## %s\'s pools'%N,'','| Entry | Upgrade pool (4) |','|---|---|']
    for u in ups:
        mm=re.match(r'(\d)\. (.*)',u); o.append('| %s | %s |'%(mm.group(1),cell(mm.group(2).rstrip('.').strip())))
    o+=['','| Entry | Now pool (10) | Later pool (10) |','|---|---|---|']+['| %d | %s | %s |'%(k+1,nw[k],lt[k]) for k in range(10)]
    o+=['','What each Now and Later pick does is on `stage-heroes.md`, Pick entries.','',"## %s's starting traits"%N,'','Already printed on the character card.','','| Trait | Box | Does | Card line |','|---|---|---|---|']
    for g in start[h]: o.append('| %s | %s | %s | %s |'%(g[0].strip('.'),g[1],cell(g[2].strip()),cell((g[3] or '').strip())))
    o+=['','# PART 2: LEVEL-UP PICKS','','In the order of %s\'s Level-up pool (`stage-levelup.md`). Entries 11 to 15 only from hero level 4. Every entry is written in full here: never look at another hero\'s page.'%N,'','| Entry | Pick | Box | Does | Card line |','|---|---|---|---|---|']
    for k,n in enumerate(pool[h]):
        b,d,c=find(h,n); o.append('| %d | %s | %s | %s | %s |'%(k+1,n,b,cell(d),cell(c)))
    out[h]='\n'.join(o)+'\n'
    open('v12/heroes/%s.md'%h,'w',encoding='utf8').write(out[h])
    print(h,len(s),'->',len(out[h]))
