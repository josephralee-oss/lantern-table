import os, sys, runpy
os.environ['LEVEL'] = os.environ.get('RLEVEL', '2')
import best as B
q = float(os.environ.get('HEROMISS', 0)); fq = float(os.environ.get('FOEDMG', 1)); _a = B.State.attack
def att(s, h, f, *a, **k):
    r = _a(s, h, f, *a, **k)
    if q and getattr(h, 'side', '') == 'h' and r and B.R.random() < q: return 0
    return r
B.State.attack = att
sys.argv = ['replay_l2.py']; runpy.run_path('replay_l2.py', run_name='__main__')
