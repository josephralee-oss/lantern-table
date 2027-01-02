import os, sys, json, collections, re
import fromround as FR
HW = FR.HW; B = HW.B; RP = HW.RP
C = collections.Counter(); _do = HW._do; _cnt = B.State.count
def do(s, h, opt):
    for l in opt[0]: C[h.name + ': ' + re.sub(r'[ @#]*\d+$', '', l.split(': ', 1)[-1])] += 1
    return _do(s, h, opt)
B.do = do
def cnt(s, k, *a, **kw):
    C['#' + str(k)] += 1; return _cnt(s, k, *a, **kw)
B.State.count = cnt
KEYS = ['action surge','cleave','shield bash','second wind','bless','sacred flame','healing word','mace','divine spark','hunter','mark','longbow','goodberr','fire bolt','magic missile','sleep','shield','dagger','burning hands','scroll','alchemist','vanish','sneak','disengage','shortbow','mockery','rapier','inspir','rally','whisper','faerie','potion','card 1','handaxe','steady','hide']
R = collections.Counter(); nr = 0; n = 0
for f in HW.ARGS:
    for l in open(f):
        e = json.loads(l)
        if e.get('type') != 'fight' or str(e.get('step')) != RP.RSTEP: continue
        su = RP.setup(e); e['_id'] = f; party = {h['name'] for h in e['heroes']}; nr += 1
        for t in e['turns']:
            if t.get('who') in party:
                a = str(t.get('action')).lower()
                for k in KEYS:
                    if k in a: R[t['who'] + ': ' + k] += 1
        for k in range(int(os.environ.get('K', 20))):
            s, _, _ = HW.walk(e, su, stop=1); HW.SEED[0] += 1; B.R.seed(HW.SEED[0]); s.over = False; s.round = 1; s.ti = 0
            if not s.check_over(): FR.play_on(s)
            n += 1
print(json.dumps(dict(nr=nr, n=n, R=dict(R), C=dict(C))))
