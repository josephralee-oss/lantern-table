# Builds "version B" of every map: the same map, with the order of working written into the map itself.
# Version A (v12/maps/) keeps the map as a plain look-up, with the "which part to use" table in lantern.md.
# Version B (v12/maps-route/) opens Part 2 with a numbered route, and each section says when it is used.
# Run from the repository root, after any change to a map: python3 -I v12/build/make_route_maps.py
import os,re,glob
ROUTE='''## How to use this page

This page is a look-up. Never re-read it. At each moment below, go to the one entry named and nowhere else.

1. **The party enters an area.** Read that area's entry in Areas, and nothing else. Lay it, describe it, offer the options.
2. **A hero searches, talks or looks round.** Use that area's To find rows. A place with no row is a red herring of yours: decide once.
3. **The party takes a way on.** Use that area's Way on row for the time. Then step 1 for the new area.
4. **A fight starts.** Read that fight's entry in Fights and its one row on the rating page. Place the tokens from the table. Do not look at any other fight.
5. **A foe acts.** Use the rating row's numbers. Go to Opponent numbers only for a number the row does not give. Go to its Nature line only when a Morale check is due or it is beaten.
6. **A round starts.** Check that fight's own rules for one that names this round, and nothing else.
7. **Time passes.** Use the Clock section: the deadline for the setting, and the times special to this map.
8. **The goal may be met.** Use the Clock section's goal line, then Part 3.
9. **The shard or the map's own kit find comes up.** Use its own section.

'''
WHEN={'Opponent':'Used once, when the mission opens, for the tone.',
'Opponent numbers':'Used at step 5.','Fights':'Used at steps 4 and 6.','Party rating':'Used at step 4.',
'Clock':'Used at steps 7 and 8.','Areas':'Used at steps 1, 2 and 3.','Links between levels':'Used at step 3.',
'Twist':'Used when the party finds it out, and at the ending.','The longer nights':'Used once, in any conversation.'}
os.makedirs('v12/maps-route',exist_ok=True)
for f in sorted(glob.glob('v12/maps/*.md')):
    if '-rating-' in f: continue
    s=open(f,encoding='utf8').read()
    if '# PART 2: IN PLAY' not in s: continue
    if 'siege' in f:  # the siege has its own turn order and no rating page: version B is the same as version A
        open('v12/maps-route/'+os.path.basename(f),'w',encoding='utf8').write(s); continue
    a,b=s.split('# PART 2: IN PLAY',1)
    b,c=(b.split('# PART 3',1)+[''])[:2]
    def tag(m):
        w=WHEN.get(m.group(1).strip())
        return m.group(0)+('\n*'+w+'*\n' if w else '')
    b=re.sub(r'^## ([^\n]+)\n',tag,b,flags=re.M)
    out=a+'# PART 2: IN PLAY\n\n'+ROUTE+b.lstrip('\n')+('# PART 3'+c if c else '')
    open('v12/maps-route/'+os.path.basename(f),'w',encoding='utf8').write(out)
    print(os.path.basename(f),len(s),'->',len(out))
