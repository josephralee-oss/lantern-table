import re,sys
sys.path.insert(0,'v12/build')
t=open('dm/lantern-table-dm.md',encoding='utf8').read()
k=open('kits/kit-10.md',encoding='utf8').read()
L='`lantern.md`, '
OLD={'4i':L+'Going down','8':L+'Abilities, spells and cards','8b':L+'Your record','10':'`stage-base.md`, the price list','6a':'Tiles, faces and edges','4d':L+'Abilities, spells and cards','5':L+'Rolls','4g':L+'Fights','4c':L+'What players can say','4b':L+"A hero's turn",'6d':'What a square does','6i':L+'Moving','7':'`stage-heroes.md`','12b':'`stage-base.md`','9':L+'Exploring','4h':L+'Time','8c':L+'Your record','6g':L+'Laying an area','4f':L+'Moving','6e':'Tokens','6f':'Tokens','6':'this page','4':L+'the route','2':L+'What players can say','11':L+'Tips','7a':'`stage-heroes.md`','7b':'`stage-levelup.md`','7c':'`stage-heroes.md`','0':'`stage-setup.md`','9c':'`stage-ending.md`','12a':L+'Exploring','1':L+'Who is speaking','3':L+'How you speak','4a':'the play page','4e':L+'Moving','6c':L+'Searching and finds','6h':L+'Searching and finds','6l':'the kit page','8a':'the kit page'}
def oldrefs(s):
    s=re.sub(r'(?:the )?(?:DM file |DM file\'s )?[Ss]ections? (\d+[a-l]?)\b',lambda m:OLD.get(m.group(1),m.group(0)),s)
    s=re.sub(r'\((6a|8b|6d|6i|6g|6f|6e), ([A-Z][a-z]+)\)',lambda m:'('+OLD[m.group(1)]+')',s)
    s=re.sub(r'\((6[a-l]|8[abc]|4[a-i]|12[ab]|9c|7[abc])\)',lambda m:'('+OLD[m.group(1)]+')',s)
    s=s.replace(' (Online files)','')
    return s
E_=t[t.index('### E1. Tiles, faces and edges'):t.index('### E5. Old section numbers')].strip()
E_=E_.replace('### E1. ','## 1. ').replace('### E2. ','## 2. ').replace('### E3. ','## 3. ').replace('### E4. ','## 4. ')
for a,b in [('(B3)','(`lantern.md`, What changes a roll)'),('(C3)','(`lantern.md`, Moving)'),('(C2)','(`lantern.md`, Laying an area)'),('| A9. If all six','| `lantern.md`, Abilities, spells and cards. If all six')]: E_=E_.replace(a,b)
faces=k[k.index('## 6l. The faces (exactly as printed)'):k.index('## 8. The deck')].strip().replace('## 6l. The faces (exactly as printed)','## 5. The faces (exactly as printed)')
deck=k[k.index('## 8. The deck'):k.index('## 8a. Spell cards')].strip().replace('## 8. The deck','## 6. The deck')
spells=k[k.index('## 8a. Spell cards'):].strip().replace('## 8a. Spell cards','## 7. Spell cards')
intro=k[k.index('**Kit version.**'):k.index('## 6l.')].strip()
out="# Kit 10: what is printed in the box, and what each piece does\n\n**When this page is used:** on every reply, in a game played with kit 10. Card numbers, spell numbers and token names here are the kit's own.\n\n"+oldrefs(intro)+'\n\n'+oldrefs(E_)+'\n\n'+oldrefs(faces)+'\n\n'+oldrefs(deck)+'\n\n'+oldrefs(spells)+'\n'
out=re.sub(r'\n{3,}','\n\n',out)
open('v12/kit-10.md','w',encoding='utf8').write(out); print(len(out),'kit-10.md')
print(sorted(set(re.findall(r'[Ss]ection \d+\w?|\(\d+[a-l]\b[^)]*\)|DM file',out))))

# ---------- campaign pages
c=open('campaign.md',encoding='utf8').read()
RAW='https://raw.githubusercontent.com/josephralee-oss/lantern-table/main/'
i=c.index('## Addresses'); j=c.index('## The story')
c=c[:i]+"## Pages\n\nEvery page is named by its file name. In a game through the app the pages are given to you; otherwise `stage-setup.md` says how to fetch one by name.\n\n- Table for the difficulty: `campaign-easy.md`, `campaign-normal.md` or `campaign-hard.md`\n- Making a map (only when a mission has no map file): `author/map-guide.md`\n- Map files: named in the mission pool below\n\n"+c[j:]
c=re.sub(r'<'+re.escape(RAW)+r'([^>]+)>',r'`\1`',c)
c=c.replace(RAW,'')
i=c.index('## What the save records'); c=c[:i].rstrip()+'\n'
c=c.replace("Every map file's full address is in the Addresses list at the top of this page and in the mission pool. Fetch it exactly as written.","Each mission's map file is named in the Map file column.")
# pool: drop the Built on column, and the four maps kept aside
lines=c.split('\n'); outl=[]; dropped=[]; inpool=False; col=None
ASIDE=['Brambleford Well','Scarecrow Strike',"Smuggler's Key","Wizard's Lost Familiar"]
for ln in lines:
    if ln.startswith('## '): inpool=ln.startswith('## Mission pool')
    if inpool and ln.startswith('|'):
        cells=ln.split('|')
        if col is None and 'Built on' in ln: col=[x.strip() for x in cells].index('Built on')
        if col is not None and len(cells)>col:
            if any(a.lower() in ln.lower() for a in ASIDE): dropped.append(cells[2].strip()); continue
            del cells[col]; ln='|'.join(cells)
    outl.append(ln)
c=oldrefs('\n'.join(outl))
open('v12/campaign.md','w',encoding='utf8').write(c); print(len(c),'campaign.md','dropped:',dropped)
print(sorted(set(re.findall(r'[Ss]ection \d+\w?|DM file[^.]{0,30}|Addresses',c)))[:20])
for d in ['easy','normal','hard']:
    x=oldrefs(open(f'campaign-{d}.md',encoding='utf8').read().replace(RAW,''))
    open(f'v12/campaign-{d}.md','w',encoding='utf8').write(x); print(len(x),d,sorted(set(re.findall(r'[Ss]ection \d+\w?|DM file',x))))
