import sys, re
sys.path.insert(0,'/home/claude/work')
import tables as T
from edit import example
slug, leader = sys.argv[1], sys.argv[2]
p=f'/home/claude/lantern-table/maps/{slug}.md'; t=open(p).read()
for fid in ('F1','F2','F3'):
    m=re.search(rf"^### {fid}\. .*$",t,re.M)
    if not m: continue
    j=t.index('| Heroes | Easy | Normal | Hard |',m.end()); k=t.find('\n\n',j)
    t=t[:j]+T.table(slug,1,fid)+t[k:]
t,n=re.subn(r"^Example: \d heroes, rating played \d+, F2\..*$", lambda m: example(slug,1,4,'F2',1080,leader), t, flags=re.M)
assert n==1; open(p,'w').write(t); print('ok', slug)
