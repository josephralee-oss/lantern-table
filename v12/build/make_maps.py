# Moves every map file to the v12 three-part layout. Story, fights, numbers and rewards are unchanged:
# sections are re-ordered, the Fights intro and Party rating steps are replaced by short uniform text,
# difficulty tables of rated maps move to Part 4 (author notes), and references are updated.
import re,glob,os,sys
sys.path.insert(0,'v12/build')
RAW='https://raw.githubusercontent.com/josephralee-oss/lantern-table/main/'
L='`lantern.md`, '
OLD={'0':'`stage-setup.md`','1':L+'Who is speaking','2':L+'What players can say','3':L+'How you speak','4':L+'the route','4a':'the play page','4b':L+"A hero's turn",'4c':L+'What players can say','4d':L+'Abilities, spells and cards','4e':L+'Moving','4f':L+'Moving','4g':L+'Fights','4h':L+'Time','4i':L+'Going down','5':L+'Rolls','6':'the kit page','6a':'the kit page','6b':'the kit page','6c':L+'Searching and finds','6d':'the kit page','6e':'the kit page','6f':'the kit page','6g':L+'Laying an area','6h':L+'Searching and finds','6i':L+'Moving','6j':L+'Laying an area','6k':'the kit page','6l':'the kit page','7':'`stage-heroes.md`','7a':'`stage-heroes.md`','7b':'`stage-levelup.md`','7c':'`stage-heroes.md`','8':L+'Abilities, spells and cards','8a':'the kit page','8b':L+'Your record','8c':L+'Searching and finds','9':L+'Exploring','9c':'`stage-ending.md`, The party rating','10':'`stage-ending.md`','11':L+'Tips','12':'`stage-base.md`','12a':L+'Exploring','12b':'`stage-base.md`'}
def oldrefs(s):
    s=re.sub(r'(?:the )?(?:DM file,? |DM file\'s )?[Ss]ections? (\d+[a-l]?)\b',lambda m:OLD.get(m.group(1),m.group(0)),s)
    s=re.sub(r'<'+re.escape(RAW)+r'([^>]+)>',r'`\1`',s).replace(RAW,'')
    s=re.sub(r'\(?DM file (\d+[a-l]?)\)?',lambda m:'('+OLD.get(m.group(1),'the rules')+')' if m.group(0).startswith('(') else OLD.get(m.group(1),'the rules'),s)
    s=s.replace('the DM file','the rules').replace('DM file','rules')
    s=s.replace("the numbers in the fight's table or rating row replace them","the numbers in the fight's rating row replace them")
    return s
P1=['Synopsis','Hook','Mission information','Start','App']
P3=['Exits and rewards']
P4=['Combat difficulty','Kit check']
def split(t):
    head,*rest=re.split(r'(?m)^## ',t)
    secs=[]
    for r in rest:
        h,_,b=r.partition('\n'); secs.append((h.strip(),b.strip()))
    return head.strip(),secs
def key(h): 
    for k in P1+P3+P4+['Fights','Party rating']:
        if h==k or h.startswith(k+' '): return k
    return None
report=[]
def convert(f,dest):
    t=open(f,encoding='utf8').read(); base=os.path.basename(f)[:-3]
    rated=sorted(os.path.basename(x) for x in glob.glob(f'maps/{base}-rating-*.md'))
    head,secs=split(t)
    title,_,meta=head.partition('\n'); meta=meta.strip()
    p1,p2,p3,p4=[],[],[],[]; moved_tables=[]
    for h,b in secs:
        k=key(h)
        if k in P1: p1.append((h,b))
        elif k in P3: p3.append((h,b))
        elif k in P4: p4.append((h,b))
        elif k=='Fights':
            intro,*fights=re.split(r'(?m)^### ',b)
            newb="Each fight below gives where and when it happens, where the tokens go, its special rules and what follows it. Who fights, and with what numbers, comes from the Party rating section."+("" if rated else " This map has no rating page yet: use the table in each fight, the row for the number of heroes and the column for the difficulty.")+" Never add or remove anyone.\n"
            for fg in fights:
                fh,_,fb=fg.partition('\n')
                if rated:
                    # pull out difficulty tables (header row starts '| Heroes | Easy')
                    lines=fb.split('\n'); keep=[]; tab=[]; intab=False
                    for ln in lines:
                        if re.match(r'\|\s*Heroes\s*\|\s*Easy',ln): intab=True
                        if intab and ln.startswith('|'): tab.append(ln); continue
                        intab=False; keep.append(ln)
                    if tab: moved_tables.append((fh.strip(),'\n'.join(tab)))
                    fb='\n'.join(keep)
                newb+=f"\n### {fh.strip()}\n\n{fb.strip()}\n"
            p2.append(('Fights',newb.strip()))
        elif k=='Party rating':
            m=re.search(r'\*\*Expected loot\*\*[^\n]*',b); loot=m.group(0) if m else ''
            pages=re.findall(r'-\s*(Level[^:\n]*):\s*<?[^\s>]*?(maps/[^\s>]+\.md)>?',b)
            nb="Every fight is built from the party rating in the save. This map's rating pages, one for each hero level and party size:\n\n"+'\n'.join(f"- {a.replace('Level','Hero level')}: `{p}`" for a,p in pages)+"\n\nOn the page for this party, in the fight's table, take the row with the highest rating at or below the party rating (the first row if the rating is lower than every row). Set the fight up exactly as the row says. Then add extra hit points to the foe the row names: (party rating minus the row's rating) divided by the row's rating per extra hit point, rounded. Anything the row does not give comes from Opponent numbers and the fight's own notes.\n\n"+loot
            if not pages: nb=b
            p2.append(('Party rating',nb.strip())); report.append((base,'rating pages',len(pages),len(rated)))
        else: p2.append((h,b))
    if moved_tables: p4.append(('Fight tables by difficulty (not used when the save has a party rating)','\n\n'.join(f"### {h}\n\n{tb}" for h,tb in moved_tables)))
    o=[title,'',meta,'',"**How this file is used.** Part 1 is needed until the mission's opening has been told. Part 2 is needed on every reply of the mission. Part 3 is needed at the ending. Part 4 is the author's notes: never used in play.",'']
    for name,ps in [('PART 1: BEFORE PLAY',p1),('PART 2: IN PLAY',p2),('PART 3: THE ENDING',p3),('PART 4: AUTHOR NOTES',p4)]:
        o.append('# '+name); o.append('')
        for h,b in ps: o+=['## '+h,'',b,'']
    out=oldrefs('\n'.join(o)); out=re.sub(r'\n{3,}','\n\n',out).strip()+'\n'
    os.makedirs(os.path.dirname(dest),exist_ok=True); open(dest,'w',encoding='utf8').write(out)
    # check: every original line survives, except in the rewritten sections
    skip=set()
    for h,b in secs:
        k=key(h)
        if k=='Party rating' and rated: skip|=set(b.split('\n'))
        if k=='Fights': skip|=set(re.split(r'(?m)^### ',b)[0].split('\n'))
    lost=[ln for ln in t.split('\n') if ln.strip() and ln not in skip and not ln.startswith(('## ','# ')) and oldrefs(ln).strip() not in out]
    i2=out.index('# PART 2'); i3=out.index('# PART 3'); i4=out.index('# PART 4')
    report.append((base,'old',len(t),'new',len(out),'in play',i3-i2,'lost lines',len(lost)))
    for ln in lost[:3]: report.append(('   LOST',ln[:120]))
ASIDE=['brambleford-well','scarecrow-strike','smugglers-key','wizards-lost-familiar']
for f in sorted(glob.glob('maps/*.md')):
    b=os.path.basename(f)
    if '-rating-' in b:
        x=oldrefs(open(f,encoding='utf8').read()); open('v12/maps/'+b,'w',encoding='utf8').write(x) if os.path.isdir('v12/maps') else None
        continue
    convert(f,'v12/maps/'+('aside/' if b[:-3] in ASIDE else '')+b)
for f in sorted(glob.glob('maps/*-rating-*.md')):
    x=oldrefs(open(f,encoding='utf8').read()); open('v12/maps/'+os.path.basename(f),'w',encoding='utf8').write(x)
for r in report: print(*r)
