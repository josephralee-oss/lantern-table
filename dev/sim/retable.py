import sys, re
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import tables as T
from edit import example
slug, leader = sys.argv[1], sys.argv[2]; LVL = int(sys.argv[3]) if len(sys.argv) > 3 else 1
p=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', '..', 'maps', f'{slug}.md'); t=open(p).read()
for fid in ('F1','F2','F3'):
    m=re.search(rf"^### {fid}\. .*$",t,re.M)
    if not m: continue
    j=t.index('| Heroes | Easy | Normal | Hard |',m.end()); k=t.find('\n\n',j)
    t=t[:j]+T.table(slug,LVL,fid)+t[k:]
t,n=re.subn(r"^Example: \d heroes(?: at level \d)?, rating played \d+, F2\..*$", lambda m: example(slug,LVL,4,'F2',1080,leader), t, flags=re.M)
assert n==1; open(p,'w').write(t); print('ok', slug)
