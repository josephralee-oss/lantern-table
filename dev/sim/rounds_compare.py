# Round by round from the real start: what the simulator expects at the end of each round, against what really happened.
import sys, os, json, random, importlib, collections, oldtab
V12 = os.path.join(os.path.dirname(os.path.abspath(oldtab.__file__)), '..', '..', 'v12', 'maps')
oldtab.page = lambda commit, slug, lv, h=4: (open(os.path.join(V12, f'{slug}-rating-{lv}-{h}.md')).read() if os.path.exists(os.path.join(V12, f'{slug}-rating-{lv}-{h}.md')) else None)
import replayE as R, mapsim as M, mirror as MI
M.OPT.update(json.loads(os.environ.get('OPTS','{}')))
tid, step, mod, fid, N = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]); REAL = json.loads(sys.argv[6])
MI.PLAYED['Z'] = 'x'
recs = [json.loads(l) for l in open(f"{os.environ['RESULTS']}/{tid}/chain-{tid}-data.jsonl")]
r = next(x for x in recs if x.get('fight') == fid)
f = {'c': 'Z' + tid, 'step': step, 'mod': mod, 'fid': fid, 'nth': 1, 'r': r, 'bought': '', 'raise': 0}
S, why = R.setup(f); S = MI.fix_foes(f, S); hs = MI.hero_squares(f, S); fo = MI.real_order(f, S)
print(fid, r['name'][:50], '| foes in the sim:', [(s[0]['name'][:14], s[0]['hp'], s[0].get('dmg'), s[0].get('attacks', 1)) for s in S['fs']][:2], 'x%d' % len(S['fs']), '| order', fo)
LOG = None
_hh, _hf = M.Mission.hurt_hero, M.Mission.hurt_foe
def hh(s, h, n, crit=False):
    before = h.hp; out = _hh(s, h, n, crit); LOG['dmg'][s.st['rounds']] += before - h.hp; LOG['by'][h.name] += before - h.hp
    if before > 0 and h.hp <= 0: LOG['drop'][s.st['rounds']] += 1
    return out
def hf(s, fo_, n):
    before = fo_.hp; out = _hf(s, fo_, n); LOG['fdmg'][s.st['rounds']] += before - max(fo_.hp, 0)
    if fo_.num == 1 and before > 0 and not fo_.alive and LOG['lead'] is None: LOG['lead'] = s.st['rounds']
    return out
_fa = M.Mission.foe_attack
def fa(s_, f_, h_):
    LOG['att'] += 1; LOG['attat'][h_.name] += 1; LOG['attr'][s_.st['rounds']] += 1; LOG['attH'][s_.st['rounds']] += h_.name == 'Hilda'; b = h_.hp; out = _fa(s_, f_, h_); LOG['hits'] += h_.hp < b
    return out
M.Mission.foe_attack = fa
_ft = M.Mission.foe_turn
def ft(s_, f_):
    a0 = LOG['att']; LOG['fturns'] += 1; out = _ft(s_, f_); LOG['noatt'] += LOG['att'] == a0
    return out
M.Mission.foe_turn = ft
_heal = M.Mission.heal
def hl(s_, h, n):
    b = max(h.hp,0); out = _heal(s_, h, n); LOG['heal'] += max(h.hp,0) - b; LOG['healn'] += 1; LOG['healr'][s_.st['rounds']] += max(h.hp,0) - b
    return out
M.Mission.heal = hl
M.Mission.hurt_hero = hh; M.Mission.hurt_foe = hf
random.seed(11); A = []
for _ in range(N):
    LOG = dict(attr=collections.Counter(), attH=collections.Counter(), healr=collections.Counter(), att=0, hits=0, fturns=0, noatt=0, attat=collections.Counter(), heal=0, healn=0, dmg=collections.Counter(), fdmg=collections.Counter(), drop=collections.Counter(), by=collections.Counter(), lead=None)
    m = M.Mission(r.get('mode') or 'Normal', S['lvl'], 4); MI.start(f, S, m); m.force_order = fo
    st = m.fight(S['b'], hs, S['fs']); LOG['rounds'] = st['rounds']; LOG['alive'] = st.get('alive', []); LOG['drops'] = st['drops']; LOG['dc'] = dict(m.dropcount); A.append(LOG)
mean = lambda xs: sum(xs) / len(xs)
nfo = len(S['fs']); tot_hp = sum(h['max'] for h in r['heroes'])
print(f"  whole fight: rounds real {REAL['rounds']} sim {mean([a['rounds'] for a in A]):.1f} | hit points lost real {REAL['hp_lost']} sim {mean([sum(a['dmg'].values()) for a in A]):.1f} (of {tot_hp}) | heroes down real {REAL['drops']} sim {mean([a['drops'] for a in A]):.2f}")
print(f"  leader beaten by the end of round: real {REAL['lead']} | sim: " + ', '.join(f"r{k} {100 * sum(1 for a in A if a['lead'] is not None and a['lead'] <= k) / N:.0f}%" for k in (1, 2, 3, 4)))
print('  who took the damage, sim share: ' + ', '.join(f"{k} {100 * sum(a['by'][k] for a in A) / max(1, sum(sum(a['by'].values()) for a in A)):.0f}%" for k in ('Hilda', 'Pip', 'Tamsin', 'Sereth')) + f" | real: {REAL['by']}")
print(f"  biggest single round of damage by the heroes: real {max(REAL['fdmg'])} | sim average biggest round {mean([max(a['fdmg'].values() or [0]) for a in A]):.1f}, as big or bigger in {100 * sum(1 for a in A if max(a['fdmg'].values() or [0]) >= max(REAL['fdmg'])) / N:.0f}% | fight over in the real number of rounds or fewer: {100 * sum(1 for a in A if a['rounds'] <= REAL['rounds']) / N:.0f}%")
out={}
for k in range(1,9):
    live=[a for a in A if a['rounds']>=k]
    out[k]=dict(still=round(100*len(live)/N), lost=round(mean([a['dmg'][k] for a in A]),1), foes_lost=round(mean([a['fdmg'][k] for a in A]),1), standing=round(mean([(a['alive'][k-1] if k<=len(a['alive']) else 0) for a in A]),1),
       attacks=round(mean([a['attr'][k] for a in A]),1), at_hilda=round(mean([a['attH'][k] for a in A]),1), healed=round(mean([a['healr'][k] for a in A]),1), falls=round(mean([a['drop'][k] for a in A]),2))
print(json.dumps(out))
