"""Replay recorded hero level 1 fights through best.py (1 Jan 2027). The older replay tools (lockstep, rounds_compare, mirror) use mapsim.

For each recorded fight (a "type": "fight" line of a data.jsonl): start the engine from the recorded start (heroes' squares, hit points,
slots, one-use cards and loadout; each foe's recorded numbers and square; the recorded turn order), play it N times on table play, and
set what really happened beside the engine's spread: damage taken by the end of each round, falls, rounds. Then, over all the fights,
how often each hero used each move, real against engine.

    cd dev/sim; PYTHONPATH=. CAL=cal2.json CUR=curves2.json python3 replay_best.py ../tests/l1-records/*.jsonl
"""
import sys, os, re, json, glob, collections, statistics as st
ARGS = sys.argv[1:]      # before best.load(): the page builder it calls rewrites sys.argv
import best as B, dragon as D
N = int(os.environ.get('N', 1000))
B.load()
NAMEFN = {0: D.n1, 1: D.n2}
CAT = [('bless', 'Bless'), ('healing word', 'Healing Word'), ('healing touch', 'Healing Touch'), ('cure wounds', 'Healing Touch'), ('sacred flame', 'Sacred Flame'), ('fire bolt', 'Fire Bolt'),
       ('magic missile', 'Magic Missile'), ('sleep', 'Sleep'), ('second wind', 'Second Wind'), ('handaxe', 'thrown handaxe'), ('warhammer', 'hammer'), ('hammer', 'hammer'), ('mace', 'mace'),
       ('inspir', 'Bardic Inspiration'), ('mockery', 'Vicious Mockery'), ('whisper', 'Dissonant Whispers'), ('rally', 'Rally'), ('hunter', "Hunter's Mark"), ('ensnar', 'Ensnaring Strike'),
       ('longbow', 'longbow'), ('shortbow', 'shortbow'), ('thrown dagger', 'thrown dagger'), ('dagger', 'dagger'), ('rapier', 'blade'), ('shortsword', 'blade'), ('flash', 'flash powder'),
       ('alchemist', "alchemist's fire"), ('oil', 'flask of oil'), ('potion', 'healing potion'), ('dodge', 'Dodge'), ('receipt', 'go for the receipt'), ('box', 'go for the receipt'),
       ('shield', 'Shield'), ('disengage', 'Disengage'), ('help', 'Help'), ('dash', 'Dash')]
def cat(a):
    a = a.lower()
    for k, v in CAT:
        if k in a: return v
    return 'other: ' + a[:24]
def dice(sx):
    m = re.search(r'(\d*)d(\d+)\s*(?:\+\s*(\d+))?', str(sx)); return (int(m.group(1) or 1), int(m.group(2)), int(m.group(3) or 0)) if m else (1, 6, 1)
def setup(e):
    hs = e['heroes']; fi = 1 if any('Newt' in str(h.get('square')) for h in hs) else 0
    if not all(str(h.get('square', '')).split(' ')[0] in ('Lynx', 'Newt') for h in hs): return None
    if not all(str(f.get('square', '')).split(' ')[0] in ('Lynx', 'Newt') for f in e['foes']): return None
    nf = NAMEFN[fi]; flags = {}; kit = {}
    for h in hs:
        fl = set(); cards = ' '.join(h.get('cards') or h.get('usable_cards') or []) + ' ' + ' '.join(h.get('gear') if isinstance(h.get('gear'), list) else [str(h.get('gear'))]); lc = cards.lower()
        un = ' '.join(h.get('unused') or []).lower()
        if h['name'] == 'Brannoc' and 'rapier' in lc: fl.add('rapier')
        if 'studded' in lc: fl.add('studded')
        if 'rally' in un or 'rally' in lc: fl.add('rally')
        if h['name'] == 'Pip' and 'fire bolt' in lc: fl.add('firebolt')
        if 'barbed' in lc: fl.add('barbed')
        if h['name'] == 'Sereth' and h.get('ac', 12) >= 15: fl.add('magearmor')
        if h.get('max', 0) > B.SHEET[h['name']]['hp']: fl.add('tough')
        k = []
        for word, card in (('flash powder', 'flash'), ('greater healing', 'greater'), ("alchemist's fire", 'fire'), ('flask of oil', 'oil'), ('caltrops', 'caltrops'), ('smoke', 'smoke')):
            if word in lc: k.append(card)
        m = re.search(r'healing potion(?: x(\d))?', lc)
        if m: k += ['potion'] * int(m.group(1) or 1)
        fl.add('kit:' + ','.join(k)); flags[h['name']] = sorted(fl)
    foes = []
    for f in sorted(e['foes'], key=lambda f: not f.get('leader', False)):
        foes.append((dict(name=f.get('name', 'foe'), hp=int(f.get('hp') or 8), ac=int(f.get('ac') or 12), hit=int(f.get('to_hit') or 4), dmg=dice(f.get('damage')), attacks=int(f.get('attacks') or 1)), nf(f['square'])))
    return fi, flags, foes, [nf(h['square']) for h in hs]
def one(e, su, seed):
    fi, flags, foes, hsq = su; party = [h['name'] for h in e['heroes']]
    B.R.seed(seed); s = B.State(party, flags)
    keepF, keepX = B.FIGHTS[fi], B.EXTRA[fi]
    B.FIGHTS[fi] = (keepF[0], hsq, foes); B.EXTRA[fi] = dict(keepX, traps=0, hazards=[])
    try:
        s.fi = fi - 1; s.start_fight()
    finally: B.FIGHTS[fi], B.EXTRA[fi] = keepF, keepX
    for h, r in zip(s.H, e['heroes']):
        h.hp = min(h.max, int(r.get('hp') or h.max))
        if r.get('ac') and not os.environ.get('NORECAC'): h.ac = int(r['ac'])      # 2 Jan (rules walk): the old heroes' Tamsin was on 16 at the table, 14 here, in all 13 of her fights
        sl = r.get('slots') or {}
        if isinstance(sl, dict) and h.name in s.slots: s.slots[h.name] = int(sl.get('1', s.slots[h.name]) or 0)
        if 'second wind' not in ' '.join(r.get('unused') or []).lower() and h.name == 'Hilda': s.used.add('secondwind')
    order = []
    for w in (e.get('initiative') or {}).get('order') or []:
        if w in party: order.append(('h', party.index(w)))
        elif any(f.name == w and f.num == 0 for f in s.F) or 'big' in w or w == s.F[0].name and len({f.name for f in s.F}) > 1: order.append(('f', 0))
        else: order += [('f', f.num) for f in s.F if f.num != 0 and ('f', f.num) not in order]
    if len(order) == len(s.H) + len(s.F) and len(set(order)) == len(order): s.order = order
    byround = {}
    while not s.over:
        u = s.unit(s.order[s.ti])
        if u.side == 'f':
            if u.alive: s.foe_turn(u)
        elif u.down: s.death_save(u)
        else:
            u.dodge = False; u.shield = False; u.acdrop = 0; B.table(s, u)
        rnd = s.round
        if not s.check_over(): s.advance()
        if s.over or s.round != rnd: byround[rnd] = s.stats['hp']; s.foegone = getattr(s, 'foegone', {}); s.foegone[rnd] = sum(f.max - max(f.hp, 0) for f in s.F)
    return s, byround
def real_by_round(e):
    party = {h['name'] for h in e['heroes']}; out = collections.Counter()
    for t in e.get('turns') or []:
        if isinstance(t, dict) and t.get('who') not in party and t.get('target') in party: out[int(t.get('round') or 0)] += int(t.get('damage') or 0)
    tot = 0; res = {}
    for r in sorted(out): tot += out[r]; res[r] = tot
    return res
if __name__ == '__main__':
    files = ARGS; rows = []; useR = collections.Counter(); useE = collections.Counter(); nf = collections.Counter(); skipped = 0
    for f in files:
        for l in open(f):
            try: e = json.loads(l)
            except Exception: continue
            if e.get('type') != 'fight' or not isinstance(e.get('end'), dict): continue
            su = setup(e)
            if su is None: skipped += 1; continue
            en = e['end']; party = [h['name'] for h in e['heroes']]; key = ('F2' if su[0] else 'F1', '+'.join(p[:3] for p in party))
            sims = [one(e, su, 1000 * len(rows) + k) for k in range(N)]
            hp = sorted(s.stats['hp'] for s, _ in sims); rd = sorted(s.round for s, _ in sims); dr = [s.stats['drops'] for s, _ in sims]
            rb = real_by_round(e); realhp = e.get('hp_lost') if isinstance(e.get('hp_lost'), (int, float)) else (max(rb.values()) if rb else 0)
            pct = lambda v, x: sum(1 for a in v if a < x) / len(v) + sum(1 for a in v if a == x) / len(v) / 2
            r1 = st.mean(b.get(1, 0) for _, b in sims)
            # A recorded test fight is often cut off by the run's round limit with foes still standing (8 of the 11 vault fights): its rounds and
            # damage are then a floor, not the fight's. Like for like: both sides to the end of the last round the record has whole.
            unfinished = (en.get('foes_standing') or 0) > 0 and 'beaten' not in str(en.get('why')).lower()
            lastr = max([int(t.get('round') or 0) for t in e.get('turns') or [] if isinstance(t, dict)] or [0]); k = lastr - 1 if unfinished else lastr
            cut = lambda b: b.get(k, b[max(b)] if b else 0) if unfinished else (b[max(b)] if b else 0)
            real_k = rb.get(k, max([v for r, v in rb.items() if r <= k] or [0])) if unfinished else realhp
            sim_k = st.mean(cut(b) for _, b in sims)
            rows.append(dict(key=key, file=os.path.basename(f)[:34], real_hp=realhp, sim_hp=st.mean(hp), p_hp=pct(hp, realhp), real_rounds=en.get('rounds'), sim_rounds=st.mean(rd), p_rounds=pct(rd, en.get('rounds') or 0),
                             real_falls=en.get('drops') or 0, sim_falls=st.mean(dr), real_r1=rb.get(1, 0), sim_r1=r1, unfinished=unfinished, real_k=real_k, sim_k=sim_k))
            for t in e.get('turns') or []:
                if isinstance(t, dict) and t.get('who') in party and t.get('kind', 'turn') == 'turn': useR[(key, t['who'], cat(str(t.get('action'))))] += 1
            for s, _ in sims:
                for lab, n in s.log.items():
                    if ': ' in lab and lab.split(': ')[0] in party:
                        c = cat(lab.split(': ')[1]); useE[(key, lab.split(': ')[0], 'blade' if c in ('blade', 'dagger') and 'shortsword' in lab else c)] += n / N
            nf[key] += 1
    print(f"{len(rows)} fights replayed, {skipped} skipped (a square off the fight's own tile), {N} engine plays each\n")
    print('| Fight, party | Fights | Damage taken: real, engine | Round 1 damage: real, engine | Rounds: real, engine | Falls: real, engine | Real fights below the engine middle (damage) |'); print('|---|---|---|---|---|---|---|')
    for key in sorted(nf):
        R = [r for r in rows if r['key'] == key]; m = st.mean
        print(f"| {key[0]}, {key[1]} | {len(R)} | {m(r['real_hp'] for r in R):.1f}, {m(r['sim_hp'] for r in R):.1f} | {m(r['real_r1'] for r in R):.1f}, {m(r['sim_r1'] for r in R):.1f} | {m(r['real_rounds'] or 0 for r in R):.2f}, {m(r['sim_rounds'] for r in R):.2f} | {m(r['real_falls'] for r in R):.2f}, {m(r['sim_falls'] for r in R):.2f} | {sum(1 for r in R if r['p_hp'] < 0.5)} of {len(R)} (mean place {m(r['p_hp'] for r in R):.0%}) |")
    print('\nMoves used in a fight, real against engine (uses a fight)\n')
    for key in sorted(nf):
        print(f'{key[0]}, {key[1]} ({nf[key]} fights)')
        labs = sorted({(w, c) for (k, w, c) in list(useR) + list(useE) if k == key})
        for w, c in labs:
            a = useR.get((key, w, c), 0) / nf[key]; b = useE.get((key, w, c), 0) / nf[key]
            if max(a, b) >= 0.15: print(f"   {w:8s} {c:22s} real {a:4.2f}   engine {b:4.2f}" + ('   <-- differs' if abs(a - b) > 0.35 and (a > 2 * b or b > 2 * a) else ''))
    print('\nLike for like (a cut-off fight compared only to the end of its last whole round)\n')
    print('| Fight, party | Fights | Cut off by the round limit | Damage taken to the same point: real, engine | Finished fights only, rounds: real, engine |'); print('|---|---|---|---|---|')
    for key in sorted(nf):
        R = [r for r in rows if r['key'] == key]; Fi = [r for r in R if not r['unfinished']]; m = st.mean
        print(f"| {key[0]}, {key[1]} | {len(R)} | {len(R) - len(Fi)} | {m(r['real_k'] for r in R):.1f}, {m(r['sim_k'] for r in R):.1f} | " + (f"{m(r['real_rounds'] for r in Fi):.2f}, {m(r['sim_rounds'] for r in Fi):.2f} ({len(Fi)})" if Fi else 'none finished') + ' |')
    json.dump(rows, open(os.environ.get('OUT', '/tmp/replay_rows.json'), 'w'))
