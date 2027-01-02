"""Replay the recorded hero level 2 fights (the Mole King's Mine, campaign step 2.1) through best.py at LEVEL=2. 1 Jan 2027.
Only step 2.1 is hero level 2: steps 2.2 to 2.6 in the records are hero levels 3 and 4 (Champion, Spiritual Weapon, Scorching Ray), which the engine does not have.
    cd dev/sim; PYTHONPATH=. CAL=cal2.json CUR=curves2.json N=400 python3 replay_l2.py"""
import os, sys, re, json, glob, collections, statistics as st
os.environ['LEVEL'] = os.environ.get('RLEVEL', '2')      # RLEVEL=3 RMAP=mapshop RSTEP=2.2: the recorded hero level 3 fights (2 Jan)
import best as B
PACKNAMES = ('monkey',)      # 2 Jan 2027: Pack hunter foes by name, as ranged ones are (the Circus's monkeys: the map page's foe table). NOPACK=1 for the old way
RMAP = os.environ.get('RMAP', 'mine'); RSTEP = os.environ.get('RSTEP', '2.1'); RGLOB = os.environ.get('RGLOB')      # RMAP=ridge RSTEP=1.3: the Ridge's two fights (2 Jan)
B.MAPNAME = RMAP; B.load(step=2)
import importlib; D = importlib.import_module(RMAP)
N = int(os.environ.get('N', 400)); NAMEFN = {0: D.n1, 1: D.n2}
CAT = [('scorching', 'Scorching Ray'), ('spiritual', 'Spiritual Weapon'), ('misty', 'Misty Step'), ('aid', 'Aid'), ('vanish', 'Vanish'), ('disengage', 'quick disengage'), ('faerie', 'Faerie Fire'), ('whisper', 'Dissonant Whispers'), ('mockery', 'Vicious Mockery'), ('inspir', 'Bardic Inspiration'), ('rally', 'Rally'), ('rapier', 'rapier'), ('shortsword', 'blade'), ('stab', 'blade'), ('sneak', 'blade'), ('blade', 'blade'), ('dagger', 'dagger'), ('action surge', 'Action Surge'), ('cleave', 'Cleave'), ('divine spark', 'Divine Spark'), ('channel', 'Divine Spark'), ('goodberr', 'goodberry'), ('shield bash', 'Shield bash'), ('bless', 'Bless'), ('healing word', 'Healing Word'), ('healing touch', 'Healing Touch'), ('cure wounds', 'Healing Touch'),
       ('sacred flame', 'Sacred Flame'), ('fire bolt', 'Fire Bolt'), ('magic missile', 'Magic Missile'), ('sleep', 'Sleep'), ('second wind', 'Second Wind'), ('handaxe', 'thrown handaxe'), ('hammer', 'hammer'), ('mace', 'mace'),
       ('hunter', "longbow with Hunter's Mark"), ('mark', "longbow with Hunter's Mark"), ('ensnar', 'Ensnaring Strike'), ('longbow', 'longbow'), ('bow', 'longbow'), ('alchemist', "alchemist's fire"), ('oil', 'flask of oil'), ('potion', 'healing potion'), ('dodge', 'Dodge'),
       ('shield', 'Shield'), ('disengage', 'Disengage'), ('slip', 'Disengage'), ('help', 'Help'), ('dash', 'Dash')]
def cat(a):
    a = a.lower()
    for k, v in CAT:
        if k in a: return v
    return 'other: ' + a[:24]
def dice(sx):
    m = re.search(r'(\d*)d(\d+)\s*(?:\+\s*(\d+))?', str(sx)); return (int(m.group(1) or 1), int(m.group(2)), int(m.group(3) or 0)) if m else (1, 6, 1)
def words(h, *keys): return ' '.join(str(x) for k in keys for x in (h.get(k) if isinstance(h.get(k), list) else [h.get(k)] if h.get(k) else [])).lower()
def setup(e):
    fi = 0 if e.get('fight') == 'F1' else 1
    try: NAMEFN[fi](e['heroes'][0]['square'])
    except Exception: fi = 1 - fi      # the recorder's fight label can be wrong (mine-f2, 2 Jan: the hall logged once as F1): go by the tile
    nf = NAMEFN[fi]; flags = {}; acts = collections.defaultdict(str)
    for t in e.get('turns') or []:
        if isinstance(t, dict): acts[t.get('who')] += ' ' + str(t.get('action')).lower()
    for h in e['heroes']:
        fl = set(); w = words(h, 'unused', 'once_unused', 'gear', 'cards', 'usable_cards', 'effects') + acts[h['name']]
        for word, flag in (('shield bash', 'bash'), ('cleave', 'cleave'), ('lucky', 'lucky'), ('warding', 'warding'), ('wand', 'wand'), ('barbed', 'barbed'), ('vanish', 'vanish'), ('rally', 'rally'), ('goodberr', 'goodberry')):
            if word in w: fl.add(flag)
        if (h['name'] in ('Hilda', 'Pip') or (h['name'] == 'Tamsin' and not os.environ.get('NOBOWHIT'))) and any(x in w for x in ('plus 1 to hit', '+1 to hit', 'masterwork')): fl.add('masterwork')
        if h['name'] == 'Hilda' and 'card 6 has' in w: fl.add('masterwork')
        if h['name'] == 'Tamsin' and any(x in w for x in ('1d8+4', 'plus 1 damage', '+1 damage', 'barbed')): fl.add('barbed')
        if h['name'] == 'Pip' and not os.environ.get('NOSYMBOL') and any(x in w for x in ('sacred flame plus 1', 'sacred flame +1', 'blessed holy symbol')): fl.add('symbol')      # 2 Jan 20:30: on his sheet in nearly every hero level 2 record and never passed on: Sacred Flame plus 1 damage, range 18
        if h['name'] == 'Corin': fl.add('mockingwit')      # on his card in the 1 Jan records (a trait, so not in the unused list)
        k = []
        for word, card in (('scroll of magic missile', 'mmscroll'), ('scroll of burning hands', 'bhscroll'), ('flash powder', 'flash'), ('greater healing', 'greater'), ("alchemist's fire", 'fire'), ('flask of oil', 'oil'), ('caltrops', 'caltrops'), ('smoke', 'smoke')):
            if word in words(h, 'cards', 'usable_cards'): k.append(card)
        k += ['potion'] * max(0, int(h.get('potions') or 0) - k.count('greater')); fl.add('kit:' + ','.join(k)); flags[h['name']] = sorted(fl)
    foes = [(dict(name=f.get('name', 'foe'), hp=int(f.get('hp') or 13), ac=int(f.get('ac') or 13), hit=int(f.get('to_hit') or 4), dmg=dice(f.get('damage')), attacks=int(f.get('attacks') or 1), range=12 if any(w in str(f.get('name')).lower() for w in ('hurler', 'bow', 'juggler')) else 1, pack=(not os.environ.get('NOPACK')) and any(w in str(f.get('name')).lower() for w in PACKNAMES)), nf(f['square'])) for f in sorted(e['foes'], key=lambda f: not f.get('leader', False))]
    return fi, flags, foes, [nf(h['square']) for h in e['heroes']]
def one(e, su, seed):
    fi, flags, foes, hsq = su; party = [h['name'] for h in e['heroes']]
    B.R.seed(seed); s = B.State(party, flags); keepF, keepX = B.FIGHTS[fi], B.EXTRA[fi]
    B.FIGHTS[fi] = (keepF[0], hsq, foes); B.EXTRA[fi] = dict(keepX, traps=0, hazards=[], challenge=None)
    try: s.fi = fi - 1; s.start_fight()
    finally: B.FIGHTS[fi], B.EXTRA[fi] = keepF, keepX
    for h, r in zip(s.H, e['heroes']):
        h.max = int(r.get('max') or h.max); h.hp = min(h.max, int(r.get('hp') or h.max)); h.ac = int(r.get('ac') or h.ac); un = words(r, 'unused', 'once_unused')
        sl = r.get('slots') or {}
        if isinstance(sl, dict) and h.name in s.slots: s.slots[h.name] = int(sl.get('1', 0) or 0)
        if isinstance(sl, dict) and h.name in s.s2: s.s2[h.name] = int(sl.get('2', 0) or 0) if B.LEVEL >= 3 else 0
        if h.name == 'Hilda':
            if 'second wind' not in un: s.used.add('secondwind')
            if 'action surge' not in un: s.used.add('surge')
        if h.name == 'Pip' and 'channel' not in un and 'divine spark' not in un: s.used.add('channel')
        if h.name == 'Sereth' and 'warding' not in un: s.used.add('warding')
        if h.name == 'Tamsin':
            if 'goodberr' in un + words(r, 'gear'): s.berries = 4
            m = re.search(r'(?:favoured enemy|hunter.s mark)[^0-9]*(\d)', un); left = int(m.group(1)) if m else (1 if ('favoured' in un or 'free' in un) else 0)
            for key in ('fe1', 'fe2')[:2 - min(2, left)]: s.used.add(key)
    order = []
    for w in (e.get('initiative') or {}).get('order') or []:
        if w in party: order.append(('h', party.index(w)))
        elif s.F and (w == s.F[0].name or 'leader' in str(w).lower()) and ('f', 0) not in order: order.append(('f', 0))
        else: order += [('f', f.num) for f in s.F if f.num != 0 and ('f', f.num) not in order]
    if len(order) == len(s.H) + len(s.F) and len(set(order)) == len(order): s.order = order
    by = {}
    while not s.over:
        u = s.unit(s.order[s.ti])
        if u.side == 'f':
            if u.alive: s.foe_turn(u)
        elif u.down: s.death_save(u)
        else:
            u.dodge = False; u.shield = False; u.acdrop = 0; u.tpos = u.pos; u.steady = False; B.table(s, u)
        rnd = s.round
        if not s.check_over(): s.advance()
        if s.over or s.round != rnd: by[rnd] = s.stats['hp']
    return s, by
def real_by_round(e):
    party = {h['name'] for h in e['heroes']}; out = collections.Counter()
    for t in e.get('turns') or []:
        if isinstance(t, dict) and t.get('who') not in party and t.get('target') in party: out[int(t.get('round') or 0)] += int(t.get('damage') or 0)
    tot = 0; res = {}
    for r in sorted(out): tot += out[r]; res[r] = tot
    return res
if __name__ == '__main__':
    files = sorted(glob.glob('../tests/campaign-29dec/**/*.jsonl', recursive=True) + glob.glob('../tests/fight-tests/**/*.jsonl', recursive=True) + glob.glob('../tests/l2-records/*data.jsonl')); rows = []; useR = collections.Counter(); useE = collections.Counter(); heroes = set()
    if RGLOB: files = sorted(glob.glob(RGLOB))
    for f in files:
        for l in open(f):
            try: e = json.loads(l)
            except Exception: continue
            if not (isinstance(e, dict) and e.get('type') == 'fight' and str(e.get('step')) == RSTEP and isinstance(e.get('end'), dict)): continue
            su = setup(e); en = e['end']; party = [h['name'] for h in e['heroes']]; heroes |= set(party)
            sims = [one(e, su, 1000 * len(rows) + k) for k in range(N)]
            hp = sorted(s.stats['hp'] for s, _ in sims); rb = real_by_round(e); realhp = e.get('hp_lost') if isinstance(e.get('hp_lost'), (int, float)) else (max(rb.values()) if rb else 0)
            pct = sum(1 for a in hp if a < realhp) / len(hp) + sum(1 for a in hp if a == realhp) / len(hp) / 2
            rows.append(dict(file=f.split('/')[-2][:10] + '/' + os.path.basename(f)[:18], fight=e.get('fight'), foes=' + '.join(f"{x.get('name')} {x.get('hp')}" for x in e['foes'])[:60], real_hp=realhp, sim_hp=st.mean(hp), lo=hp[len(hp) // 10], hi=hp[9 * len(hp) // 10], pct=pct,
                             real_rounds=en.get('rounds'), sim_rounds=st.mean(s.round for s, _ in sims), real_falls=en.get('drops') or 0, sim_falls=st.mean(s.stats['drops'] for s, _ in sims), real_r1=rb.get(1, 0), sim_r1=st.mean(b.get(1, 0) for _, b in sims), standing=en.get('foes_standing')))
            for t in e.get('turns') or []:
                if isinstance(t, dict) and t.get('who') in party and t.get('kind', 'turn') == 'turn': useR[(t['who'], cat(str(t.get('action'))))] += 1
            for s, _ in sims:
                for lab, n in s.log.items():
                    if ': ' in lab and lab.split(': ')[0] in party:
                        a = lab.split(': ')[1]; useE[(lab.split(': ')[0], cat('hammer' if 'hammer twice' in a else a))] += n / N
                        if 'Action Surge' in a: useE[('Hilda', 'Action Surge')] += n / N
    print(f'{len(rows)} recorded hero level 2 fights, {N} engine plays each\n')
    print('| Record | Fight | Damage taken: real | engine (middle 80%) | Where the real one falls | Round 1: real, engine | Rounds: real, engine | Falls: real, engine | Foes left standing |'); print('|---|---|---|---|---|---|---|---|---|')
    for r in rows: print(f"| {r['file']} | {r['fight']} | {r['real_hp']} | {r['sim_hp']:.1f} ({r['lo']} to {r['hi']}) | {r['pct']:.0%} | {r['real_r1']}, {r['sim_r1']:.1f} | {r['real_rounds']}, {r['sim_rounds']:.1f} | {r['real_falls']}, {r['sim_falls']:.2f} | {r['standing']} |")
    m = st.mean
    print(f"| ALL | | {m(r['real_hp'] for r in rows):.1f} | {m(r['sim_hp'] for r in rows):.1f} | {m(r['pct'] for r in rows):.0%} | {m(r['real_r1'] for r in rows):.1f}, {m(r['sim_r1'] for r in rows):.1f} | {m(r['real_rounds'] or 0 for r in rows):.1f}, {m(r['sim_rounds'] for r in rows):.1f} | {m(r['real_falls'] for r in rows):.2f}, {m(r['sim_falls'] for r in rows):.2f} | |")
    print('\nMoves a fight, real against engine')
    for h in sorted(heroes):
        ks = sorted({k[1] for k in list(useR) + list(useE) if k[0] == h}, key=lambda c: -(useR[(h, c)] + useE[(h, c)]))
        print(f'  {h}: ' + '; '.join(f"{c} {useR[(h, c)] / len(rows):.2f} / {useE[(h, c)] / len(rows):.2f}" for c in ks if useR[(h, c)] / len(rows) >= 0.1 or useE[(h, c)] / len(rows) >= 0.1))
