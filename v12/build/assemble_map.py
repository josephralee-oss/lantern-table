# Second pass: put a hand-written Parts 2 and 3 into a map file, move the Loot table and author notes to Part 4, and check nothing factual was lost.
# usage: python3 assemble_map.py <map-name> <parts-2-and-3 file> [notes file]   (run from the repository root; add 'write' as last argument to save)
import re,sys
sys.path.insert(0,'v12/build')
from mapcheck import compare
name=sys.argv[1]; write=sys.argv[-1]=='write'
f=('v12/maps/aside/' if name in ('brambleford-well','scarecrow-strike','smugglers-key','wizards-lost-familiar') else 'v12/maps/')+name+'.md'
cur=open(f,encoding='utf8').read(); new23=open(sys.argv[2],encoding='utf8').read().strip()
extra=open(sys.argv[3],encoding='utf8').read().strip() if len(sys.argv)>3 and sys.argv[3]!='write' else ''
i2=cur.index('# PART 2'); i4=cur.index('# PART 4'); oldp2=cur[i2:i4]; part4=cur[i4:]
def sec(t,h):
    i=t.find('\n## '+h)
    if i<0: return ''
    j=t.find('\n## ',i+5); k=t.find('\n# PART',i+5)
    ends=[x for x in (j,k) if x>0]; return t[i:min(ends) if ends else len(t)].strip()
loot=sec(oldp2,'Loot'); m=re.search(r'\*\*Expected loot\*\*[^\n]*',oldp2); exp=m.group(0) if m else ''
notes="## Notes moved out of play (second pass)\n\n"+(extra+'\n' if extra else '')+('- '+exp+'\n' if exp else '')+"- Nature lines no longer repeat \"attacks the nearest hero every turn\": it is the rule for every foe (`lantern.md`, A foe's turn).\n- Opponent numbers no longer explain To hit, Saves and Damage (`lantern.md`, Rolls), or repeat the Ranged foe rule (`lantern.md`, A foe's turn).\n"
if loot: notes+='\n'+loot.replace('## Loot','## Loot table (values are on the kit page; places are in the To find lists)')
out=cur[:i2]+new23+'\n\n'+part4.rstrip()+'\n\n'+notes.rstrip()+'\n'
lost,added=compare(cur,out,name)
for k,v in sorted(lost.items()): print('  LOST',v,k[:140])
print('  parts 2 and 3:',len(oldp2),'->',len(new23))
if write: open(f,'w',encoding='utf8').write(out); print('  written',f)
