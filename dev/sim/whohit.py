import json, glob, collections, sys, re
HER = ('Hilda','Pip','Tamsin','Sereth','Brannoc','Corin')
def real(globp, step, fight):
    C = collections.Counter(); n = 0
    for f in glob.glob(globp):
        for l in open(f):
            e = json.loads(l)
            if e.get('type') != 'fight' or str(e.get('step')) != step or e.get('fight') != fight: continue
            n += 1
            for t in e['turns']:
                if t.get('kind') != 'turn' or t['who'] in HER: continue
                C['foe turns'] += 1
                a = len(t.get('d20') or [])
                if a == 0 or not t.get('target') or str(t.get('target')).split(',')[0].strip() not in HER: C['no attack'] += 1; continue
                tg = str(t['target']).split(',')[0].strip(); C['att'] += a; C['att on ' + tg] += a
            for t in e['turns']:
                if t.get('kind') == 'turn' and t['who'] in HER:
                    C['hero turns ' + t['who']] += 1; C['hero moved ' + t['who']] += t.get('from') != t.get('to')
    return n, C
for lab, g, st_, fg in (('Mine F2 old', '../tests/l2-records/mine-f2-2jan-data.jsonl', '2.1', 'F2'), ('Mine F1 old (30 Dec)', '../tests/l2-records/*.jsonl ../tests/campaign-29dec/*.jsonl', '2.1', 'F1'), ('Ridge F1 old', '../tests/l2-records/ridge-f1-2jan-data.jsonl', '1.3', 'F1'), ('Ridge F1 new', '../tests/l2-records/ridge-f1-new-2jan-data.jsonl', '1.3', 'F1')):
    n, C = 0, collections.Counter()
    for gg in g.split():
        a, b = real(gg, st_, fg); n += a; C += b
    if not n: print(lab, 'none'); continue
    print(f"{lab}: {n} fights | foe turns {C['foe turns']/n:.1f}, with no attack {C['no attack']/n:.1f} ({100*C['no attack']/max(1,C['foe turns']):.0f}%) | attack rolls {C['att']/n:.1f} | share on: " + ', '.join(f"{h} {100*C['att on '+h]/max(1,C['att']):.0f}%" for h in HER if C['att on '+h]) + ' | hero turns moved: ' + ', '.join(f"{h} {100*C['hero moved '+h]/max(1,C['hero turns '+h]):.0f}%" for h in HER if C['hero turns '+h]))
