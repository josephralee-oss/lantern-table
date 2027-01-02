#!/usr/bin/env python3
"""Lantern Table map fight simulator (17 Dec 2026).
Plays a mission's fights on the real tiles, back to back, with the real starting squares, free swings,
melee and ranged foes, the DM file's Easy or Normal rules at 0 hit points, and the map lab's player script.
Party: the level 2 baseline party from map lab 1 (Hilda, Pip, Tamsin, Sereth)."""
import random, re, heapq, sys
OPT = {}   # foes pass through each other (Joe, 28 Dec, confirmed 29 Dec 13:35 after a short spell of blocking: v12 clashes 121 and 122). OPT foeblock gives the old blocking
STATS = {}
R = random.Random()
def d(n, s): return sum(R.randint(1, s) for _ in range(n))
def cheb(a, b): return max(abs(a[0] - b[0]), abs(a[1] - b[1]))
COLS = "ABCDE"
BLOCK = set('#PBFsoHT') ; DIFF = set('bcx,%"~') ; CLIMB = set('=a^fO') ; RAISED = set('=a^O')

def load_tiles(kit):
    t = {}
    for m in re.finditer(r"\*\*(\w+)\*\* \(tile \d+[^\n]*\n```\n((?:.{5}\n){5})```", open(kit).read()):
        t[m.group(1)] = m.group(2).split()
    return t

class Board:
    """tiles: list of (face, x0, y0); seams: list of ((x,y),(x2,y2)) pairs that are passable across a tile join."""
    def __init__(s, tiles, faces, doors=(), open_joins=False, blocked=''):
        s.sq = {}; s.owner = {}; s.open = open_joins; s.xblock = set(blocked)
        for face, x0, y0 in tiles:
            g = faces[face]
            for r in range(5):
                for c in range(5):
                    s.sq[(x0 + c, y0 + r)] = g[r][c]; s.owner[(x0 + c, y0 + r)] = (x0, y0)
        s.doors = {frozenset(p) for p in doors}
    def name(s, face_at, ref):    # 'Hawk C3' -> square, face_at maps face -> (x0, y0)
        f, cell = ref.split(); x0, y0 = face_at[f]
        return (x0 + COLS.index(cell[0]), y0 + int(cell[1]) - 1)
    def sees(s, a, b):
        """Line of sight (30 Dec, Map Shop F1): a wall between two tiles blocks it; only a doorway or an open join lets it through.
        Before this, heroes in the next room shot through the wall and never had to step into the fight."""
        if s.open or s.owner.get(a) == s.owner.get(b): return True
        n = 4 * max(abs(a[0] - b[0]), abs(a[1] - b[1])); last = a
        for i in range(1, n + 1):
            x = a[0] + (b[0] - a[0]) * i / n; y = a[1] + (b[1] - a[1]) * i / n; c = (int(round(x)), int(round(y)))
            if c == last: continue
            if c not in s.owner: return False
            if s.owner[c] != s.owner[last] and frozenset((last, c)) not in s.doors: return False
            last = c
        return True
    def step_ok(s, a, b):
        if b not in s.sq or s.sq[b] in BLOCK or s.sq[b] in s.xblock: return False
        if s.owner[a] == s.owner[b]: return True
        if a[0] != b[0] and a[1] != b[1]: return False        # no diagonal through a tile join
        return s.open or frozenset((a, b)) in s.doors
    def cost(s, b): return 2 if s.sq[b] in DIFF or (s.sq[b] in CLIMB and not getattr(s, 'freeclimb', False)) else 1      # freeclimb: set by best.py for a Thief's move only (2 Jan 2027)
    def paths(s, start, blocked):
        dist = {start: 0}; prev = {}; q = [(0, start)]
        while q:
            dd, c = heapq.heappop(q)
            if dd > dist[c]: continue
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    n = (c[0] + dx, c[1] + dy)
                    if n == c or not s.step_ok(c, n): continue
                    nd = dd + s.cost(n)
                    if n in blocked and n != start: continue
                    if nd < dist.get(n, 99): dist[n] = nd; prev[n] = c; heapq.heappush(q, (nd, n))
        return dist, prev
    def adjacent(s, a, b):
        if cheb(a, b) != 1: return False
        return s.step_ok(a, b) or s.step_ok(b, a) or s.owner[a] == s.owner[b]

class U:
    def __init__(s, **k): s.__dict__.update(k)

# Level tables for the baseline parties (agreed kit): hit points, armour, weapon (bonus, dice, sides, flat), slots and abilities.
LV = {
 1: dict(Hilda=dict(hp=15, ac=18, w=(5, 1, 8, 3)), Pip=dict(hp=10, ac=17, w=(3, 1, 6, 1), flame=(1, 8, 0), frange=12, slots=2, pots=2),
         Tamsin=dict(hp=12, ac=14, bow=(5, 1, 8, 3), w=(5, 1, 6, 3), slots=2), Sereth=dict(hp=10, ac=15, bolt=(5, 1, 10, 0), slots=1),
         surge=False, spark=False, arcane=False),
 2: dict(Hilda=dict(hp=28, ac=18, w=(6, 1, 8, 3)), Pip=dict(hp=17, ac=17, w=(3, 1, 6, 1), flame=(1, 8, 1), frange=18, slots=4),
         Tamsin=dict(hp=24, ac=15, bow=(7, 1, 8, 4), w=(5, 1, 6, 3), slots=2), Sereth=dict(hp=16, ac=15, bolt=(5, 1, 10, 2), slots=3),
         surge=True, spark=True, arcane=True),
 # Level 3 (agreed 17 Dec): +1 warhammer and Hardy (Hilda); Life Domain and Hearty (Pip); masterwork longbow, Hunter
 # (about 1d8 once a turn on a hurt foe, taken as +2 on every arrow) and Hardy (Tamsin); fine robes, Ring of Protection
 # and Extra slot (Sereth). Spell slots are counted together; Mage Armor is already cast.
 3: dict(Hilda=dict(hp=32, ac=18, w=(6, 1, 8, 4)), Pip=dict(hp=28, ac=17, w=(4, 1, 6, 1), flame=(1, 8, 1), frange=18, slots=7),
         Tamsin=dict(hp=32, ac=15, bow=(8, 1, 8, 6), w=(5, 1, 6, 3), slots=3), Sereth=dict(hp=17, ac=17, bolt=(5, 1, 10, 1), slots=6),
         surge=True, spark=True, arcane=True),
 # Level 4 (26 Dec): level 3 plus rules/level-up.md: +8/+7/+8/+5 HP; main ability 18 (Hilda and Tamsin +1 to hit and damage,
 # Tamsin AC +1, Sereth spell attack +1); slots 4/3 (+1 each). Same agreed kit; level 4 picks not modelled.
 4: dict(Hilda=dict(hp=40, ac=18, w=(7, 1, 8, 5)), Pip=dict(hp=35, ac=17, w=(4, 1, 6, 1), flame=(1, 8, 1), frange=18, slots=8),
         Tamsin=dict(hp=40, ac=16, bow=(9, 1, 8, 7), w=(6, 1, 6, 4), slots=3), Sereth=dict(hp=22, ac=17, bolt=(6, 1, 10, 1), slots=7),
         surge=True, spark=True, arcane=True)}
# 27 Dec: the save's party (the K6M path, as in the standard test saves and every K table at hero levels 2 to 4): Hilda Tough and
# Hardy, Sereth Tough, no Hardy on Tamsin, no Hearty on Pip; Arcane recovery only from hero level 4 (Sereth's level 4 pick).
# OPT['oldparty'] gives back the 17 December party (LV_OLD).
import copy as _copy
LV_OLD = _copy.deepcopy(LV)
for _lv, _hp in {2: dict(Hilda=24, Pip=17, Tamsin=20, Sereth=16), 3: dict(Hilda=37, Pip=24, Tamsin=28, Sereth=22), 4: dict(Hilda=46, Pip=31, Tamsin=36, Sereth=28)}.items():
    for _h, _v in _hp.items(): LV[_lv][_h]['hp'] = _v
for _lv in (2, 3): LV[_lv]['arcane'] = False
WIS = {1: 3, 2: 3, 3: 3, 4: 4}          # Pip's wisdom bonus (Wisdom 18 at hero level 4): his heals, Spiritual Weapon, Divine Spark
SPELL_DC = {1: 13, 2: 13, 3: 13, 4: 14}  # Sleep (Sereth, Intelligence 18 at 4) and Sacred Flame (Pip) difficulty
INIT = dict(Hilda=1, Pip=1, Tamsin=3, Sereth=2); SPEED = dict(Hilda=5, Pip=5, Tamsin=6, Sereth=6); CONS = dict(Hilda=4, Pip=2, Tamsin=2, Sereth=1)
ORDER = ('Hilda', 'Pip', 'Tamsin', 'Sereth')

def heroes(level=2, n=4, table=None):
    L = (table or LV)[level]
    return {nm: U(name=nm, hp=L[nm]['hp'], max=L[nm]['hp'], ac=L[nm]['ac'], speed=SPEED[nm], init=L[nm].get('init', INIT[nm]), side='h', reach=1, cons=CONS[nm])
            for nm in ORDER[:n]}

class Mission:
    def __init__(s, mode='Easy', level=2, n=4):
        s.mode = mode; s.level = level; s.sp = not OPT.get('oldparty') and level >= 2;   # hero level 1 (the openings) keeps its settled party
        s.L = (LV if s.sp else LV_OLD)[level]; s.H = heroes(level, n, None if s.sp else LV_OLD)
        s.wis = WIS[level] if s.sp else 3; s.dc = SPELL_DC[level] if s.sp else 13; s.wide = s.sp and level >= 4; s.winds = 0
        if s.sp and 'Tamsin' in s.H: s.H['Tamsin'].init = 6 if level >= 4 else 5     # Alert: +2 to initiative
        if level == 1 and not OPT.get('nogear'):
            import copy as _c; s.L = _c.deepcopy(LV[1]); second = R.random() < 0.5
            barbed, holy, studded = (0.67, 0.83, 0.83) if second else (0.5, 0.17, 0.0)
            if R.random() < barbed: b, n_, sd, fl = s.L['Tamsin']['bow']; s.L['Tamsin']['bow'] = (b, n_, sd, fl + 1)
            if R.random() < holy: n_, sd, fl = s.L['Pip']['flame']; s.L['Pip']['flame'] = (n_, sd, fl + 1); s.L['Pip']['frange'] = 18
            if R.random() < studded and 'Tamsin' in s.H: s.H['Tamsin'].ac = 15
        s.slots = {nm: s.L[nm].get('slots', 0) for nm in ORDER}
        if level == 2 and OPT.get('oldslots'): s.slots['Sereth'] = 2   # before 24 Dec: real Sereths go into level 2 with 3 slots          # Sereth's slots are after Mage Armor
        if n < 4: s.slots['Sereth'] = 0
        s.pots = {k: s.L[k].get('pots', 1) for k in s.H}; s.dropcount = {k: 0 for k in s.H}; s.failed = False; s.used = set(); s.healer = set(); s.marks = 3 if (s.sp and level >= 3) else 2; s.arcane = False; s.fightno = 0; s.climax = True
        s.log = []
        # 30 Dec: picks the simulator's own party holds, set to the one real party we have sheets for (the 29 to 30 Dec campaign):
        # no Burning Hands (an upgrade or level-up pick it never took; `burnpick` gives it back), and Sereth's Warding from hero level 2 (`nowarding` takes it away).
        s.burn = 'known' if OPT.get('burnpick') else None
        s.warding = level >= 2 and not OPT.get('nowarding')
        # Shield wall is a level-up pick for Hilda (one of three), not a given: about half the tables take it from level 2.
        s.wallpick = (level >= 2 and R.random() < 0.5) if 'wall' not in OPT else bool(OPT['wall'])
    # ------------------------------------------------------------------ one fight
    def hold_back(s):   # 26 Dec 'save': before the climax, keep the big once-a-mission tools unless the fight is going badly
        if not OPT.get('save') or s.climax: return False
        st = list(s.H.values())
        if any(h.down for h in st): return False
        return sum(max(0, h.hp) for h in st) * 2 >= sum(h.max for h in st)
    def fight(s, board, hero_sq, foes, cap=40):
        s.fightno += 1; s.B = board; s.F = []
        for i, (spec, sq) in enumerate(foes):
            s.F.append(U(name=f"{spec['name']}", hp=spec['hp'], max=spec['hp'], ac=spec.get('ac', 13), hit=spec.get('hit', 4),
                         dmg=spec['dmg'], att=spec.get('attacks', 1), range=spec.get('range', 1), speed=spec.get('speed', 6),
                         save=spec.get('save', 1), init=spec.get('init', 1), flee=spec.get('flee', False), pack=spec.get('pack', False), pos=sq, side='f', alive=True, incap=False, asleep=False, fresh=False, num=i + 1, react=True))
        for nm, sq in zip([x for x in ORDER if x in s.H], hero_sq):
            h = s.H[nm]; h.pos = sq; h.down = h.hp <= 0 or getattr(h, 'out', False); h.react = True; h.moved = False
        s.bless = False; s.mark = None; s.hm = bool(getattr(s, 'hm_keep', False)) and not OPT.get('oldtamsin'); s.sleep_conc = False; s.wall = False; s.shield = False; s.healed = set(); s.sw = False
        st = dict(taken=0, drops=0, wipes=0, rounds=0, contact=None)
        s.st = st; s.first = {k: True for k in s.H}
        if getattr(s, 'prestrike', False) and s.F:
            s.prestrike = False; t = s.H.get('Tamsin')
            if t and t.hp > 0:
                b, n_, sd, fl = s.L['Tamsin']['bow']; r = s.roll(b, s.F[0].ac, 1, bless=False)
                if r: s.hurt_foe(s.F[0], d(n_ * r, sd) + fl)
        if not OPT.get('nogroupinit'):     # Lantern: one roll for the leader, one for all followers, no bonus
            gl, gf = R.randint(1, 20), R.randint(1, 20)
            order = [(R.randint(1, 20) + u.init, R.random(), u) for u in s.H.values()] + [((gl if f.num == 1 else gf) + getattr(f, 'ginit', 0), R.random(), f) for f in s.F]
        else:
            order = [(R.randint(1, 20) + u.init, R.random(), u) for u in list(s.H.values()) + s.F]
        order.sort(key=lambda t: (-t[0], t[1]))
        fo_ = getattr(s, 'force_order', None)
        if fo_:      # mirror replays: the turn order the real table used
            def rank(u):
                k = u.name if u.side != 'f' else ('leader' if u.num == 1 else 'followers')
                return fo_.index(k) if k in fo_ else (fo_.index('followers') if u.side == 'f' and 'followers' in fo_ else 99)
            order.sort(key=lambda t: (rank(t[2]), -t[0], t[1]))
        c = getattr(s, 'chal', None)
        if c is not None and c['kind'] == 'reach':             # the hero best placed goes for the objective
            free = lambda: s.occupied()
            best = None
            for h in s.standing():
                dist, _ = s.B.paths(h.pos, s.hero_pass() - {h.pos})
                dd = min([dist[q] for q in c['squares'] if q in dist] or [99])
                if best is None or dd < best[0]: best = (dd, h.name)
            c['runner'] = best[1] if best else None
            if OPT.get('firstrunner'):
                # firstrunner (30 Dec, Circus finale, 3 repeats and the campaign game; off): real players take the offered objective at once,
                # so the runner is the first hero in the turn order who can get there this turn (Tamsin, before Lark has acted), not the nearest.
                for _, _, u in order:
                    if getattr(u, 'side', None) != 'h' or u.down: continue
                    dist, _ = s.B.paths(u.pos, s.hero_pass() - {u.pos})
                    if min([dist[q] for q in c['squares'] if q in dist and q not in s.occupied()] or [99]) <= u.speed: c['runner'] = u.name; break
        while st['rounds'] < cap:
            st['rounds'] += 1
            for u in s.H.values(): u.react = True
            for f in s.F: f.react = True
            for _, _, u in order:
                if not s.alive_foes(): break
                if u.side == 'f':
                    if u.alive:
                        fresh = u.fresh; u.fresh = False
                        s.foe_turn(u)
                        if not fresh and u.incap: s.sleep_end(u)
                else:
                    if getattr(u, 'out', False): continue
                    if u.down:
                        if s.mode != 'Easy': s.death_save(u)
                        continue
                    if u.name == 'Sereth': s.shield = False
                    s.actor = u
                    if not s.chal_turn(u): s.into_sight(u); getattr(s, 'act_' + u.name)(u)
                    s.first[u.name] = False; s.healed.discard(u.name)
                if s.mode != 'Easy' and not s.standing() and all(h.down or getattr(h, 'out', False) for h in s.H.values()):
                    s.failed = True; st['wipes'] += 1; break
                if s.mode == 'Easy' and not s.standing():      # Easy: everyone up on 1 hit point, heroes act first
                    st['wipes'] += 1
                    for h in s.H.values(): h.down = False; h.hp = 1; s.stand_up(h)
            if c is not None and not c.get('done') and not c.get('over'):
                if c['kind'] == 'beat' and not any(f.num == c['foe'] for f in s.alive_foes()): c['done'] = True
                elif st['rounds'] >= (c['deadline'][s.mode] if isinstance(c['deadline'], dict) else c['deadline']): c['over'] = True
            st.setdefault('alive', []).append(len(s.alive_foes()))
            if not s.alive_foes() or s.failed: break
        if c is not None and c['kind'] == 'beat' and not c.get('over') and not any(f.num == c['foe'] for f in s.alive_foes()): c['done'] = True
        if c is not None and c['kind'] == 'reach' and not c.get('over') and not s.failed: c['done'] = True   # fight over in time: they take it out after
        for h in s.H.values():                                 # end of the fight: anyone down gets up on 1
            if h.down and not getattr(h, 'out', False): h.down = False; h.hp = 1
        return st
    def chal_turn(s, h):
        c = getattr(s, 'chal', None)
        if c is None or c['kind'] != 'reach' or c.get('done') or c.get('over'): return False
        if h.pos in c['squares']: c['done'] = True; return True          # any hero already there takes it out
        if c.get('remote') and s.sp and s.level >= 3 and s.slots.get(h.name, 0) > 0:
            # 27 Dec (M1, M2): from range, as the map allows. Pip: Spiritual Weapon within the range after his move;
            # Sereth: Misty Step (6 squares) onto a free challenge square, then the action
            free = [q for q in c['squares'] if q not in s.occupied()]
            if h.name == 'Pip' and not s.sw and min(cheb(q, h.pos) for q in c['squares']) <= c['remote'] + h.speed:
                s.slots['Pip'] -= 1; s.sw = True; c['done'] = True; return True
            if h.name == 'Sereth' and ('misty%d' % s.fightno) not in s.used and free and min(cheb(q, h.pos) for q in free) <= 6:
                s.slots['Sereth'] -= 1; s.used.add('misty%d' % s.fightno); h.pos = min(free, key=lambda q: cheb(q, h.pos)); c['done'] = True; return True
        if c.get('runner') != h.name:
            r = s.H.get(c.get('runner'))
            if r is not None and not r.down and not getattr(r, 'out', False): return False
            c['runner'] = h.name                                         # the runner is down: this hero goes instead
        dist, prev = s.B.paths(h.pos, s.hero_pass() - {h.pos})
        open_t = [q for q in c['squares'] if q in dist and q not in s.occupied()]
        if not open_t: c['clear'] = True; return False                   # blocked: fight the foe in the way this turn
        goal = min(open_t, key=lambda q: dist[q])
        if dist[goal] <= h.speed:
            s.walk(h, goal, prev, s.alive_foes())
            if not h.down: c['done'] = True
            return True
        back, _ = s.B.paths(goal, s.hero_pass() - {goal})
        steps = [p for p in dist if dist[p] <= h.speed and p not in s.occupied() and p in back]
        if not steps: return False
        s.walk(h, min(steps, key=lambda p: back[p]), prev, s.alive_foes())
        return True
    def death_save(s, h):
        if getattr(h, 'stable', False): return
        r = R.randint(1, 20)
        if r == 20: h.down = False; h.hp = 1; s.stand_up(h); return
        if r == 1: h.fails += 2
        elif r >= 10: h.succ += 1
        else: h.fails += 1
        if h.fails >= 3: h.out = True
        elif h.succ >= 3: h.stable = True
    def alive_foes(s): return [f for f in s.F if f.alive]
    def standing(s): return [h for h in s.H.values() if not h.down and not getattr(h, 'out', False)]
    def occupied(s): return {u.pos for u in s.H.values()} | {f.pos for f in s.alive_foes()}
    def hero_pass(s):    # SRD 5.2: a hero may move through a friend's square (never end there); only foes block
        return s.occupied() if OPT.get('oldmove') else {f.pos for f in s.alive_foes()}
    def foe_pass(s):     # 28 Dec, Joe: foes pass through each other's squares like heroes (DM file 6, movement); OPT foeblock restores the old blocking
        return s.foe_block() if OPT.get('foeblock') else {u.pos for u in s.standing()}
    def foe_block(s):    # rule E: a foe may move onto and stop on a fallen hero's square, standing over them
        return {u.pos for u in s.standing()} | {f.pos for f in s.alive_foes()}
    def stand_up(s, h):  # a hero getting up under a foe moves to the nearest free square next to it
        if not any(f.pos == h.pos for f in s.alive_foes()): return
        occ = s.occupied() - {h.pos}
        free = [q for q in ((h.pos[0] + dx, h.pos[1] + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)) if q != h.pos and q not in occ and s.B.step_ok(h.pos, q)]
        if free: h.pos = free[0]
    # ------------------------------------------------------------------ damage
    def hurt_hero(s, h, n, crit=False):
        lost = min(h.hp, n); h.hp -= lost; s.st['taken'] += lost
        if h.hp <= 0:
            h.down = True; s.st['drops'] += 1; s.dropcount[h.name] += 1; h.fails = h.succ = 0
            if h.name == 'Tamsin': s.mark = None; s.hm = False; s.hm_keep = False
            if h.name == 'Pip': s.bless = False
            if h.name == 'Sereth' and s.sleep_conc: s.end_sleep()
            return
        if h.name in ('Pip', 'Tamsin', 'Sereth'):
            if R.randint(1, 20) + h.cons + (d(1, 4) if s.bless and (h.name in ('Pip', 'Tamsin') or (s.wide and h.name == 'Sereth')) else 0) < max(10, n // 2):
                if h.name == 'Pip': s.bless = False
                if h.name == 'Tamsin': s.mark = None; s.hm = False; s.hm_keep = False
                if h.name == 'Sereth' and s.sleep_conc: s.end_sleep()
    def end_sleep(s):
        s.sleep_conc = False
        for f in s.F: f.incap = False; f.asleep = False
    def hurt_foe(s, f, n):
        if not f.alive: return
        f.hp -= n; f.asleep = False
        if f.incap and (not s.sleep_conc or not OPT.get('oldincap')): f.incap = False
        if f.hp <= 0:
            f.alive = False
            if s.mark is f: s.mark = None
    def roll(s, bonus, ac, adv=0, bless=False, halfling=False):
        a, b = R.randint(1, 20), R.randint(1, 20)
        r = max(a, b) if adv > 0 else min(a, b) if adv < 0 else a
        if halfling and r == 1: r = R.randint(1, 20)
        if r == 1: return 0
        if r == 20: return 2
        return 1 if r + bonus + (d(1, 4) if bless else 0) >= ac else 0
    # ------------------------------------------------------------------ foes
    def foe_attack(s, f, h):
        if s.st['contact'] is None: s.st['contact'] = s.st['rounds']
        ac = h.ac + (5 if h.name == 'Sereth' and s.shield else 0)
        if f.range > 1: ac += s.cover(f.pos, h.pos)
        hil = s.H['Hilda']
        if s.wallpick and h.name != 'Hilda' and not s.wall and not hil.down and s.B.adjacent(hil.pos, h.pos): s.wall = True; ac += 2
        adv = -1 if f.range > 1 and any(s.B.adjacent(f.pos, x.pos) for x in s.standing()) else 0
        if getattr(f, 'pack', False) and any(g is not f and s.B.adjacent(g.pos, h.pos) for g in s.alive_foes() if not g.incap and not g.asleep):
            adv += 1     # pack hunter: advantage when another foe stands next to its target
        a, b = R.randint(1, 20), R.randint(1, 20)
        r = min(a, b) if adv < 0 else max(a, b) if adv > 0 else a
        if r == 1: return
        crit = r == 20
        hb = s.up(f.pos, h.pos) if f.range > 1 else 0
        if not crit and r + f.hit + hb < ac: return
        if not crit and h.name == 'Sereth' and not OPT.get('noshield') and not s.shield and (s.slots['Sereth'] > 0 or ((OPT.get('warding') or getattr(s, 'warding', False)) and 'warding' not in s.used)) and r + f.hit + hb < ac + 5:
            if (OPT.get('warding') or getattr(s, 'warding', False)) and 'warding' not in s.used: s.used.add('warding')     # warding (30 Dec): the Warding pick, one Shield a mission with no slot
            else: s.slots['Sereth'] -= 1
            s.shield = True; return
        n, sides, flat = f.dmg
        s.hurt_hero(h, d(n * (2 if crit else 1), sides) + flat)
    def free_swings(s, mover, frm, to, enemies):
        for e in enemies:
            if e.react and s.B.adjacent(e.pos, frm) and not s.B.adjacent(e.pos, to):
                e.react = False
                if mover.side == 'f':
                    if e.down: continue
                    s.hero_melee(e, mover)
                else:
                    s.foe_attack(e, mover)
    def walk(s, u, dest, prev, enemies):
        path = []; c = dest
        while c != u.pos: path.append(c); c = prev[c]
        for nxt in reversed(path):
            frm = u.pos; s.free_swings(u, frm, nxt, enemies); u.pos = nxt
            if (u.side == 'f' and not u.alive) or (u.side == 'h' and u.down): return
            bt = getattr(s.B, 'traps', None)
            if bt and u.side == 'h' and nxt in bt and ('bt', s.fightno, nxt) not in s.used and not OPT.get('notraps') and not OPT.get('noboardtraps'):
                # 30 Dec (Mine F1, five runs): a trap on the fight's own squares. The hero who steps on it stops there; DEX save for half. It never drops a hero.
                s.used.add(('bt', s.fightno, nxt)); n_, sd_, fl_, dc_ = bt[nxt]; dm = d(n_, sd_) + fl_
                if d(1, 20) + s.DEXSAVE.get(u.name, 0) >= dc_: dm //= 2
                s.hurt_hero(u, min(dm, max(u.hp - 1, 0))); return
    def foe_turn(s, f):
        if f.asleep: return
        if f.flee and f.hp * 4 <= f.max: f.alive = False; return       # badly hurt: flees, by its Nature line
        st = s.standing()
        if not st: return
        if OPT.get('soft'):    # goes for the softest hero it can reach this turn
            dist0, _ = s.B.paths(f.pos, s.foe_pass() - {f.pos})
            reach = lambda h: min([dist0.get(p, 99) for p in dist0 if s.B.adjacent(p, h.pos)] + [0 if s.B.adjacent(f.pos, h.pos) else 99])
            heroes_by = sorted(st, key=lambda h: (reach(h) > f.speed, h.ac, cheb(f.pos, h.pos)))
        elif OPT.get('tie_ac'): heroes_by = sorted(st, key=lambda h: (cheb(f.pos, h.pos), h.ac))
        elif OPT.get('chebtarget'): heroes_by = sorted(st, key=lambda h: (cheb(f.pos, h.pos), R.random()))
        else:
            # 30 Dec: lantern.md, "Whom does it attack?": the nearest hero by squares to WALK (round pits, walls and heroes; foes pass each other), ties by a roll.
            # Before this it measured in a straight line, which sent foes at Hilda across the Mine's pit.
            dist1, _ = s.B.paths(f.pos, s.foe_pass() - {f.pos}); occ1 = s.occupied() - {f.pos}
            def walk1(h):
                if s.B.adjacent(f.pos, h.pos): return 0
                c = [dist1[p] for p in dist1 if p not in occ1 and s.B.adjacent(p, h.pos)]
                return min(c) if c else 90 + cheb(f.pos, h.pos)
            sp = OPT.get('spread')     # spread (30 Dec, off): Lantern treats heroes within this many extra steps of the nearest as tied, and rolls between them
            if sp:
                near = min(walk1(h) for h in st); heroes_by = sorted(st, key=lambda h: (0 if walk1(h) <= near + sp and walk1(h) <= max(f.speed, near) else 1, R.random() if walk1(h) <= near + sp else walk1(h)))
            else: heroes_by = sorted(st, key=lambda h: (walk1(h), R.random()))
        if f.range > 1:      # ranged: step out of reach if a hero is next to it, then shoot the nearest in range
            if any(s.B.adjacent(f.pos, h.pos) for h in st):
                dist, prev = s.B.paths(f.pos, s.foe_pass() - {f.pos})
                spots = [p for p in dist if dist[p] <= f.speed and p not in s.foe_block() and not any(cheb(p, h.pos) <= 1 for h in st)]
                if spots: s.walk(f, min(spots, key=lambda p: dist[p]), prev, st)
            if not f.alive or f.incap: return
            tg = [h for h in s.standing() if cheb(f.pos, h.pos) <= f.range]
            if not tg:
                dist, prev = s.B.paths(f.pos, s.foe_pass() - {f.pos})
                near = min([p for p in dist if p not in s.foe_block() or p == f.pos], key=lambda p: (min(cheb(p, h.pos) for h in s.standing()), dist[p]))
                if dist.get(near, 99) <= f.speed: s.walk(f, near, prev, st)
                tg = [h for h in s.standing() if cheb(f.pos, h.pos) <= f.range]
            if f.incap: return
            for _ in range(f.att):
                tg = sorted([h for h in s.standing() if cheb(f.pos, h.pos) <= f.range], key=lambda h: (cheb(f.pos, h.pos), R.random()))
                if tg: s.foe_attack(f, tg[0])
            return
        target = None
        for h in heroes_by:
            if s.B.adjacent(f.pos, h.pos): target = h; break
        if getattr(f, 'pinned', False):
            f.pinned = False
            if target is None: return
        if target is None and OPT.get('greedy'):
            # 25 Dec test: Lantern moves a foe straight at the nearest hero, a square at a time, each step closer;
            # no detours round blockers. It stops when next to a hero or when no step gets it closer.
            h0 = heroes_by[0]; left = f.speed; blk = s.foe_pass() - {f.pos}
            while left > 0 and not s.B.adjacent(f.pos, h0.pos):
                best = None
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        n = (f.pos[0] + dx, f.pos[1] + dy)
                        if n == f.pos or not s.B.step_ok(f.pos, n) or n in blk or n in s.foe_block(): continue
                        if s.B.cost(n) > left: continue
                        k = (cheb(n, h0.pos), abs(n[0] - h0.pos[0]) + abs(n[1] - h0.pos[1]))
                        if k[0] < cheb(f.pos, h0.pos) and (best is None or k < best[0]): best = (k, n)
                if best is None: break
                frm = f.pos; left -= s.B.cost(best[1]); s.free_swings(f, frm, best[1], s.standing()); f.pos = best[1]
                if not f.alive: return
            adj = [h for h in s.standing() if s.B.adjacent(f.pos, h.pos)]
            target = min(adj, key=lambda h: (h is not h0, R.random())) if adj else None
        if target is None and not OPT.get('greedy'):
            dist, prev = s.B.paths(f.pos, s.foe_pass() - {f.pos})
            for h in (heroes_by[:1] if OPT.get('lock') else heroes_by):
                spots = [(dist[p], p) for p in dist if s.B.adjacent(p, h.pos) and p not in s.foe_block()]
                if not spots and OPT.get('lock'):
                    # 25 Dec test: Lantern keeps to the nearest hero; with no free square next to them it gets as close as it can
                    near = [p for p in dist if dist[p] <= f.speed and p not in s.foe_block()]
                    if near:
                        p = min(near, key=lambda q: (cheb(q, h.pos), dist[q]))
                        if cheb(p, h.pos) < cheb(f.pos, h.pos): s.walk(f, p, prev, s.standing())
                    adj = [x for x in s.standing() if s.B.adjacent(f.pos, x.pos)]
                    target = adj[0] if adj else None
                    break
                if not spots: continue
                dd, p = min(spots)
                if dd <= f.speed: s.walk(f, p, prev, s.standing()); target = h if not h.down else None
                else:
                    back, _ = s.B.paths(p, s.foe_pass() - {f.pos})
                    cands = [q for q in dist if dist[q] <= f.speed and q not in s.foe_block() and q in back]
                    if cands: s.walk(f, min(cands, key=lambda q: (back[q], dist[q])), prev, s.standing())
                break
        if f.incap or not f.alive or target is None: return
        for _ in range(f.att):
            if target.down:
                adj = [h for h in s.standing() if s.B.adjacent(f.pos, h.pos)]
                if not adj: break
                target = R.choice(adj)
            s.foe_attack(f, target)
    def sleep_end(s, f):
        f.incap = False
        if s.sleep_conc and R.randint(1, 20) + f.save < s.dc: f.asleep = True
    # ------------------------------------------------------------------ heroes
    def cover(s, a, b):
        """Cover for a ranged attack from square a at square b (17 Dec, Joe): +2 for half cover, +5 for three-quarters.
        Any square the line passes through between them (not the two ends) gives cover: another creature, standing
        or fallen, gives half; a printed feature gives what the DM file's table 6d says."""
        if OPT.get('nocover') or cheb(a, b) <= 1: return 0
        n = 4 * cheb(a, b); cells = set()
        for i in range(1, n):
            t = i / n; x = a[0] + (b[0] - a[0]) * t; y = a[1] + (b[1] - a[1]) * t
            c = (int(round(x)), int(round(y)))
            if c != a and c != b: cells.add(c)
        bodies = {u.pos for u in s.H.values() if not getattr(u, 'out', False)} | {f.pos for f in s.alive_foes()}
        if OPT.get('nobodycover'): bodies = set()      # 2 Jan 2027, Joe (v12 clash 205): no cover from creatures. A switch until shown on the gate
        best = 0
        for c in cells:
            ch = s.B.sq.get(c, '.')
            if ch in 'PBsTO': best = max(best, 5)
            elif ch in '=baxfo' or c in bodies: best = max(best, 2)
        return best
    def up(s, a, b):     # DM 10.40 6i: +2 to ranged attacks from a Raised square at a lower target
        if OPT.get('noheight'): return 0
        return 2 if s.B.sq.get(a) in RAISED and s.B.sq.get(b) not in RAISED else 0
    def awake_adj(s, pos, enemies): return any(s.B.adjacent(pos, e.pos) for e in enemies if not getattr(e, 'incap', False) and not getattr(e, 'asleep', False))
    def into_sight(s, h):
        # 30 Dec: a hero who can see no foe (a wall between) walks to the nearest square that sees one, as real players do, then acts.
        if OPT.get('nosight') or s.B.open or h.down or h.name == 'Hilda': return
        fo = s.alive_foes()
        if not fo or any(s.B.sees(h.pos, f.pos) for f in fo): return
        dist, prev = s.B.paths(h.pos, s.hero_pass() - {h.pos}); occ = s.occupied()
        ok = [q for q in dist if 0 < dist[q] <= h.speed and q not in occ and any(s.B.sees(q, f.pos) for f in fo)]
        if not ok: return
        tiles = {s.B.owner[f.pos] for f in fo}; inroom = [q for q in ok if s.B.owner[q] in tiles]      # real players walk through the door into the room; they do not peer through it from the back of the next one
        ok = inroom or ok
        q = min(ok, key=lambda q: (dist[q], any(s.B.adjacent(q, f.pos) for f in fo), -min(cheb(q, f.pos) for f in fo)))
        s.walk(h, q, prev, fo); h.moved = True
    def target(s, pool=None):
        if pool is None:
            pool = s.alive_foes(); a = getattr(s, 'actor', None)
            if a is not None and getattr(a, 'side', None) == 'h' and a.name != 'Hilda' and not s.B.open and not OPT.get('nosight'):
                seen = [f for f in pool if s.B.sees(a.pos, f.pos)]
                if seen: pool = seen
        c = getattr(s, 'chal', None)
        if c is not None and c['kind'] == 'beat' and not c.get('done') and not c.get('over'):
            mark = [f for f in pool if f.num == c['foe']]
            if mark: return mark[0]
        if c is not None and c['kind'] == 'reach' and c.get('clear') and not c.get('done') and getattr(getattr(s, 'actor', None), 'name', None) == c.get('runner'):
            inway = [f for f in pool if f.pos in c['squares']]
            if inway: return min(inway, key=lambda f: f.hp)
        if OPT.get('sleeperslast'): return min(pool, key=lambda f: (f.asleep, f.hp, f.num)) if pool else None
        if OPT.get('incapsafe'):   # 26 Dec (L1): heroes leave sleeping or dazed followers alone till last; the leader is still hit first
            return min(pool, key=lambda f: (0 if (f.asleep and f.hp <= 7) else (2 if (f.asleep or f.incap) and f.num != 1 else 1), 0 if f.num == 1 else 1, f.hp, f.num)) if pool else None
        if OPT.get('leaderfirst') or not OPT.get('nofocus'): return min(pool, key=lambda f: (0 if (f.asleep and f.hp <= 7) else (2 if f.asleep else 1), 0 if f.num == 1 else 1, f.hp, f.num)) if pool else None
        return min(pool, key=lambda f: (0 if (f.asleep and f.hp <= 7) else (2 if f.asleep else 1), f.hp, f.num)) if pool else None
    def adj_foes(s, h): return [f for f in s.alive_foes() if s.B.adjacent(h.pos, f.pos)]
    def hero_melee(s, h, f, adv=0):
        stats = s.L[h.name]['w'] if h.name != 'Sereth' else (4, 1, 4, 2)
        b, n, sd, fl = stats
        if f.asleep and not OPT.get('oldsleep'): adv = 1
        r = s.roll(b, f.ac, adv, bless=s.bless and h.name in ('Hilda', 'Pip', 'Tamsin'), halfling=h.name == 'Pip')
        if r and f.asleep and OPT.get('autocrit'): r = 2
        if r:
            dm = d(n * r, sd) + fl + (d(r, 6) if h.name == 'Tamsin' and s.mark is f else 0)
            s.hurt_foe(f, dm)
    def potion(s, h):
        if s.pots[h.name] and h.hp * (2 if OPT.get('pothalf') else 3) < h.max and (OPT.get('potmany') or h.name not in s.healed):   # potmany (30 Dec): real heroes drink a second potion in the same fight; pothalf (30 Dec): real tables drink at about half
            s.pots[h.name] -= 1; s.heal(h, d(2, 4) + 2); return True
        return False
    def heal(s, h, n):
        if getattr(h, 'out', False): return
        if h.down:
            h.down = False; h.stable = False; h.hp = 1 if s.mode == 'Easy' else min(h.max, n); s.stand_up(h)
        else: h.hp = min(h.max, h.hp + n)
        s.healed.add(h.name)
    def tank_move(s, h):
        # Hilda steps into the front line: a square next to a foe, between the foes and her friends, next to as many foes as possible
        foes = [f for f in s.alive_foes() if not f.asleep and not f.incap] or s.alive_foes()
        if not foes: return False
        dist, prev = s.B.paths(h.pos, s.hero_pass() - {h.pos})
        friends = [x.pos for x in s.standing() if x is not h]
        best = None
        for p in dist:
            if dist[p] > h.speed or p in s.occupied(): continue
            adj = sum(1 for f in foes if s.B.adjacent(p, f.pos))
            if not adj: continue
            front = sum(min(cheb(p, f.pos) for f in foes) <= min(cheb(q, f.pos) for f in foes) for q in friends)
            lead = any(f.num == 1 and s.B.adjacent(p, f.pos) for f in foes)
            key = (adj, front, lead, -dist[p])
            if best is None or key > best[0]: best = (key, p)
        if not best: return False
        s.walk(h, best[1], prev, s.alive_foes()); h.moved = True; return True
    def move_to_engage(s, h, prefer):
        dist, prev = s.B.paths(h.pos, s.hero_pass() - {h.pos})
        for f in prefer:
            spots = [(dist[p], p) for p in dist if dist[p] <= h.speed and s.B.adjacent(p, f.pos) and p not in s.occupied()]
            if spots:
                pick = min(spots, key=lambda t: (t[0], (t[1][0] - h.pos[0]) ** 2 + (t[1][1] - h.pos[1]) ** 2)) if OPT.get('straight') else min(spots)
                s.walk(h, pick[1], prev, s.alive_foes()); h.moved = True; return True
        return False
    def act_Hilda(s, h):
        bonus = False
        if h.hp * 2 < h.max and 'wind' not in s.used:
            s.winds += 1
            if s.winds >= (2 if (s.sp and s.level >= 4) else 1): s.used.add('wind')      # Second breath: twice a mission
            s.heal(h, d(1, 10) + (s.level if s.sp else 2)); bonus = True
        if not bonus: s.potion(h)
        adj = s.adj_foes(h)
        if not adj:
            friends = [x for x in s.standing() if x is not h]
            near_friend = sorted([f for f in s.alive_foes() if any(s.B.adjacent(f.pos, x.pos) for x in friends)], key=lambda f: (f.hp, f.num))
            others = sorted(s.alive_foes(), key=lambda f: (cheb(f.pos, h.pos), f.hp))
            if OPT.get('hold') and (s.st.get('rounds', 1) <= 1 or OPT.get('hold') == 2) and others and cheb(others[0].pos, h.pos) <= 6:
                # hold (30 Dec): real tables keep their line in round 1 and let the foes come: Hilda throws a handaxe instead of stepping out
                tt = s.target([f for f in others if cheb(f.pos, h.pos) <= 6])
                if tt:
                    hit, n_, die, mod = L_w = s.L['Hilda']['w']; r = d(1, 20)
                    if r == 20 or (r != 1 and r + hit >= tt.ac): s.hurt_foe(tt, d(2 if r == 20 else 1, 6) + mod)
                return
            if OPT.get('hold'): s.move_to_engage(h, near_friend + others)
            elif not OPT.get('notank') and s.tank_move(h): pass
            elif not OPT.get('nofocus'):
                lead = [f for f in s.alive_foes() if f.num == 1 and not f.asleep and not f.incap]
                s.move_to_engage(h, lead + near_friend + others)
            else:
                s.move_to_engage(h, near_friend + others)
            if h.down: return
            adj = s.adj_foes(h)
        if not adj: return
        swings = 1
        if s.L['surge'] and 'surge' not in s.used and len(adj) >= 2 and not s.hold_back(): s.used.add('surge'); swings = 2
        for _ in range(swings):
            t = s.target(s.adj_foes(h))
            if t:
                s.hero_melee(h, t)
                if s.sp and s.level >= 2 and not t.alive and ('cleave%d' % s.fightno) not in s.used:     # Cleave: swing on into a foe next to her
                    t2 = s.target(s.adj_foes(h))
                    if t2: s.used.add('cleave%d' % s.fightno); s.hero_melee(h, t2)
    def act_Tamsin(s, h):
        if OPT.get('rescue') and s.rescue(h): return
        bonus_used = s.potion(h)
        old = OPT.get('oldtamsin')
        if old and not bonus_used and s.first['Tamsin'] and s.marks > 0 and s.fightno <= 2:
            s.marks -= 1; s.hm = True; s.mark = s.target(); bonus_used = True
        elif not old and not bonus_used and not s.hm and s.first['Tamsin'] and (s.marks > 0 or s.slots.get('Tamsin', 0) > 0):
            # 24 Dec: Hunter's Mark from a free use, else a slot; it lasts an hour, so it carries into the next fight
            if s.marks > 0: s.marks -= 1
            else: s.slots['Tamsin'] -= 1
            s.hm = True; s.hm_keep = True; s.mark = s.target(); bonus_used = True
        elif not bonus_used and s.hm and (s.mark is None or not s.mark.alive) and s.alive_foes():
            s.mark = s.target(); bonus_used = True
        adj = s.adj_foes(h)
        if adj and old:
            t = s.target(adj); s.hero_melee(h, t); return
        adv = 1 if ((OPT.get('steadyaim') or (s.sp and not getattr(h, 'moved', False))) and s.level >= 2 and not bonus_used) else 0     # Steady aim is a pick few parties take
        if adj: adv -= 1     # 24 Dec: real Tamsins keep shooting with a foe next to them, at disadvantage
        t = s.target()
        if not t: return
        b, n, sd, fl = s.L['Tamsin']['bow']
        if t.asleep and not OPT.get('oldsleep'): adv = min(1, adv + 1)
        r = s.roll(b - 0 + s.up(h.pos, t.pos), t.ac + s.cover(h.pos, t.pos), adv, bless=s.bless)
        if r: s.hurt_foe(t, d(n * r, sd) + fl + (d(r, 6) if s.mark is t else 0))
        if r and s.sp and s.level >= 4 and t.alive and t.range <= 1 and ('pin%d' % s.fightno) not in s.used and not any(s.B.adjacent(t.pos, x.pos) for x in s.standing()):
            s.used.add('pin%d' % s.fightno); t.pinned = True       # Pinning shot: it can't move on its next turn
    def act_Pip(s, h):
        down = [x for x in s.H.values() if x.down and not getattr(x, 'out', False)]
        low = [x for x in s.standing() if x.hp * (4 if OPT.get('hwlate') else 3 if OPT.get('pipthird') else 2) < x.max]
        bonus_spell = False
        if (down or low) and s.slots['Pip'] > 0:
            x = down[0] if down else min(low, key=lambda x: x.hp / x.max)
            if cheb(x.pos, h.pos) <= 12: STATS['pipHW'] = STATS.get('pipHW', 0) + 1; s.slots['Pip'] -= 1; s.heal(x, d(2, 4) + s.wis + (2 if s.level >= 3 and not OPT.get('nolife') else 0)); bonus_spell = True
        if not bonus_spell and not OPT.get('oldpip') and s.slots['Pip'] <= 0 and (down or [x for x in s.standing() if x.hp * (2 if OPT.get('pipearly') else 3) < x.max]):
            # 24 Dec: with no slots left, real Pips heal in the fight with Divine Spark (1d8+3) or the Healer feat (1d6+4, once a hero)
            pool = down or [x for x in s.standing() if x.hp * (2 if OPT.get('pipearly') else 3) < x.max]
            x = min(pool, key=lambda x: (not x.down, x.hp / x.max))
            if s.L['spark'] and 'spark' not in s.used and cheb(x.pos, h.pos) <= 6:
                s.used.add('spark'); s.heal(x, d(1, 8) + s.wis); return
            if x is not h and x.name not in s.healer and cheb(x.pos, h.pos) <= 5:
                s.healer.add(x.name); s.heal(x, d(1, 6) + 4); return
        if not bonus_spell and s.level >= 3 and not OPT.get('nol3') and s.alive_foes():
            if s.sw:
                t0 = s.target(); r = s.roll(2 + s.wis, t0.ac) if t0 else 0
                if r: s.hurt_foe(t0, d(r, 8) + s.wis)
                bonus_spell = True
            elif s.slots['Pip'] > 1 and not s.first['Pip']:
                STATS['pipSW'] = STATS.get('pipSW', 0) + 1; s.slots['Pip'] -= 1; s.sw = True; bonus_spell = True
                t0 = s.target(); r = s.roll(2 + s.wis, t0.ac) if t0 else 0
                if r: s.hurt_foe(t0, d(r, 8) + s.wis)
        if not bonus_spell: s.potion(h)
        free_b = s.sp and s.level >= 2 and 'freebless' not in s.used
        if s.first['Pip'] and not bonus_spell and (s.slots['Pip'] > 0 or free_b):
            STATS['pipBless'] = STATS.get('pipBless', 0) + 1
            if free_b: s.used.add('freebless')
            else: s.slots['Pip'] -= 1
            s.bless = True; return
        if not bonus_spell:
            l3 = s.level >= 3 and not OPT.get('nolife')
            # Level 3 Pips at real tables cast Healing Touch on a friend under half (Life Domain: 2 more), walking up to them first
            vlow = [x for x in s.standing() if x is not h and ((x.hp * 2 < x.max and cheb(x.pos, h.pos) <= 6) if (l3 or OPT.get('pipearly')) else (x.hp * 3 < x.max and cheb(x.pos, h.pos) <= 2))]
            if vlow and s.slots['Pip'] > 0:
                STATS['pipCure'] = STATS.get('pipCure', 0) + 1; s.slots['Pip'] -= 1; s.heal(min(vlow, key=lambda x: x.hp / x.max), d(2, 8) + s.wis + (2 if l3 else 0)); return
        t = s.target([f for f in s.alive_foes() if cheb(f.pos, h.pos) <= s.L['Pip']['frange']])
        if not t: return
        if s.L['spark'] and 'spark' not in s.used and (s.climax if OPT.get('save') else s.fightno == 1) and cheb(t.pos, h.pos) <= 6 and t.hp >= 4 and not bonus_spell:
            s.used.add('spark'); s.hurt_foe(t, d(1, 8) + s.wis); return
        n, sd, fl = s.L['Pip']['flame']
        if (t.asleep and not OPT.get('oldsleep')) or R.randint(1, 20) + t.save + s.cover(h.pos, t.pos) < s.L['Pip'].get('fdc', s.dc): s.hurt_foe(t, d(n, sd) + fl)
    def act_Sereth(s, h):
        misty = False
        if s.level >= 3 and not OPT.get('nol3') and s.slots['Sereth'] > 0 and ('misty%d' % s.fightno) not in s.used and s.awake_adj(h.pos, s.alive_foes()):
            occ = s.occupied(); fo = s.alive_foes()
            spots = [c for c in s.B.sq if c not in occ and cheb(c, h.pos) <= 6 and all(cheb(c, f.pos) > 2 for f in fo)]
            if spots:
                s.used.add('misty%d' % s.fightno); s.slots['Sereth'] -= 1; h.pos = min(spots, key=lambda c: cheb(c, h.pos)); misty = True
        if not misty and not OPT.get('oldcarry') and not OPT.get('nostep') and s.awake_adj(h.pos, s.alive_foes()):
            # 24 Dec (fixed 25 Dec): the players' script steps Sereth away before she casts. Only if there is a square she can
            # walk to (6 squares, real paths) that is next to no foe; each awake foe next to her then gets a free swing.
            fo = s.alive_foes(); dist, _ = s.B.paths(h.pos, s.hero_pass() - {h.pos}); occ = s.occupied()
            cx = sum(f.pos[0] for f in fo) / len(fo); cy = sum(f.pos[1] for f in fo) / len(fo)
            away = lambda c: (c[0] - cx) ** 2 + (c[1] - cy) ** 2
            # only back, away from the foes: never up a side lane into their half of the room
            spots = [c for c, dd in dist.items() if dd <= 6 and c not in occ and all(cheb(c, f.pos) > 1 for f in fo) and away(c) >= away(h.pos)]
            if spots:
                to = min(spots, key=lambda c: (-min(cheb(c, f.pos) for f in fo), dist[c]))
                for f in [f for f in fo if s.B.adjacent(h.pos, f.pos) and not getattr(f, 'asleep', False) and not getattr(f, 'incap', False)]:
                    s.foe_attack(f, h)
                    if h.down or h.hp <= 0: return
                h.pos = to
        if not misty: s.potion(h)
        if ('sleep%d' % s.fightno) not in s.used and ('sleep' not in s.used or not OPT.get('sleeponce')) and s.slots['Sereth'] > 0 and not OPT.get('nosleep'):
            best = None; hs = [x.pos for x in s.H.values()]
            if OPT.get('oldsleep'):
                for c in s.B.sq:
                    if cheb(c, h.pos) > 18 or any(cheb(c, p) <= 1 for p in hs): continue
                    got = [f for f in s.alive_foes() if cheb(f.pos, c) <= 1 and not f.incap and not f.asleep]
                    if len(got) >= 3 and (best is None or len(got) > len(best)): best = got
            else:   # DM 10.40: 4 squares round a corner, within 12 squares, creatures of the caster's choice
                for c in s.B.sq:
                    blk = [c, (c[0] + 1, c[1]), (c[0], c[1] + 1), (c[0] + 1, c[1] + 1)]
                    if min(cheb(q, h.pos) for q in blk) > 12: continue
                    got = [f for f in s.alive_foes() if f.pos in blk and not f.incap and not f.asleep]
                    if len(got) >= 2 and (best is None or (len(got), any(f.num == 1 for f in got)) > (len(best), any(f.num == 1 for f in best))): best = got
            if best and s.hold_back() and len(best) < 3: best = None
            if best:
                s.used.add('sleep'); s.used.add('sleep%d' % s.fightno); s.slots['Sereth'] -= 1; s.sleep_conc = True
                STATS['casts'] = STATS.get('casts', 0) + 1; STATS['targets'] = STATS.get('targets', 0) + len(best)
                for f in best:
                    if R.randint(1, 20) + f.save < s.dc: f.incap = True; f.fresh = True; STATS['caught'] = STATS.get('caught', 0) + 1
                STATS['fight%d' % s.fightno] = STATS.get('fight%d' % s.fightno, 0) + 1
                return
        if s.sp and s.level >= 2 and s.slots['Sereth'] > 0 and ('burn%d' % s.fightno) not in s.used and not OPT.get('noburn') and getattr(s, 'burn', None) and not (getattr(s, 'burn', None) == 'scroll' and 'burnscroll' in s.used):     # noburn (30 Dec, off): real Sereths rarely cast Burning Hands on a cluster (1 fight in 11 repeats); they Sleep or hit one foe
            fo = [f for f in s.alive_foes() if cheb(f.pos, h.pos) <= 3 and not f.asleep]; best = []
            for t in fo:
                vx, vy = t.pos[0] - h.pos[0], t.pos[1] - h.pos[1]
                cone = [f for f in fo if (f.pos[0] - h.pos[0]) * vx + (f.pos[1] - h.pos[1]) * vy > 0 and ((f.pos[0] - h.pos[0]) * vx + (f.pos[1] - h.pos[1]) * vy) ** 2 >= 0.5 * ((f.pos[0] - h.pos[0]) ** 2 + (f.pos[1] - h.pos[1]) ** 2) * (vx * vx + vy * vy)]
                if len(cone) > len(best): best = cone
            if len(best) >= 3 or (len(best) >= 2 and s.slots['Sereth'] > 2):
                s.used.add('burn%d' % s.fightno)
                if getattr(s, 'burn', None) == 'scroll': s.used.add('burnscroll')      # a scroll: once, and no slot
                else: s.slots['Sereth'] -= 1
                for f in best:
                    dm = d(3, 6)
                    if R.randint(1, 20) + f.save >= s.dc: dm //= 2
                    s.hurt_foe(f, dm)
                return
        big = [f for f in s.alive_foes() if f.hp >= 12 and not f.asleep and not f.incap]
        if s.level >= 3 and not OPT.get('nol3') and s.slots['Sereth'] > 1 and big and ('ray%d' % s.fightno) not in s.used:
            s.used.add('ray%d' % s.fightno); s.slots['Sereth'] -= 1
            t0 = s.target(big); b0 = s.L['Sereth']['bolt'][0]
            adv0 = -1 if s.awake_adj(h.pos, s.alive_foes()) else 0
            for _ in range(3):
                if not t0 or not t0.alive: t0 = s.target(big) or s.target()
                if not t0: break
                r = s.roll(b0 + s.up(h.pos, t0.pos), t0.ac + s.cover(h.pos, t0.pos), adv0, bless=s.bless and s.wide)
                if r: s.hurt_foe(t0, d(2 * r, 6))
            return
        fin = [f for f in s.alive_foes() if f.hp <= 6]
        if s.slots['Sereth'] > 0 and fin:
            s.slots['Sereth'] -= 1
            for _ in range(3):
                t = s.target()
                if t: s.hurt_foe(t, d(1, 4) + 1)
            return
        t = s.target()
        if t:
            b, n, sd, fl = s.L['Sereth']['bolt']
            adv = (-1 if s.awake_adj(h.pos, s.alive_foes()) else 0) + (1 if t.asleep and not OPT.get('oldsleep') else 0)
            r = s.roll(b + s.up(h.pos, t.pos), t.ac + s.cover(h.pos, t.pos), max(-1, min(1, adv)), bless=s.bless and s.wide)
            if r: s.hurt_foe(t, d(n * r, sd) + fl)
    # ------------------------------------------------------------------ between fights
    # DM 10.40 traps: n traps passed on the way to this fight, each doing dmg (a follower's hit) to one hero.
    PASSIVE = {1: dict(Hilda=11, Pip=13, Tamsin=14, Sereth=11), 2: dict(Hilda=11, Pip=13, Tamsin=14, Sereth=11), 3: dict(Hilda=11, Pip=13, Tamsin=14, Sereth=11)}
    DEXSAVE = dict(Hilda=1, Pip=1, Tamsin=5, Sereth=2)
    def traps(s, n=0, dmg=(1, 6, 2), spot=14, save=11):
        # DM 10.42 traps: found only by an active check; each trap counts as a flat 25% of the most it can do, to one hero.
        # 24 Dec (carry-over fix): in play about half the traps were found and never went off; one that goes off asks a DEX save
        # (no damage on a pass) and rolls its damage. It still never drops a hero on its own.
        if OPT.get('notraps'): return
        for _ in range(n):
            alive = [x for x in s.H.values() if x.hp > 0]
            if not alive: return
            h = R.choice(alive)
            if OPT.get('oldcarry'):
                dd = round(0.25 * (dmg[0] * dmg[1] + dmg[2]))
            else:
                if R.random() < 0.5: continue
                if d(1, 20) + s.DEXSAVE.get(h.name, 0) >= save: continue
                dd = d(dmg[0], dmg[1]) + dmg[2]
            h.hp = max(1, h.hp - dd)     # a trap alone never drops a hero in the simulator
            s.log.append(('trap', h.name, dd))
    def hazards(s, hz):
        # each: dict(p=chance the party meets it, save=difficulty, ability='con' or 'dex', dmg=(n, sides, flat), each=True for every hero)
        for z in hz:
            if R.random() >= z.get('p', 1): continue
            dc = z['save'] - (2 if s.mode == 'Easy' else 0) + (2 if s.mode == 'Hard' else 0)
            who = [x for x in s.H.values() if x.hp > 0] if z.get('each', True) else [R.choice([x for x in s.H.values() if x.hp > 0])]
            for h in who:
                bonus = getattr(h, 'cons', 0) if z.get('ability', 'con') == 'con' else s.DEXSAVE.get(h.name, 0)
                if R.randint(1, 20) + bonus >= dc: continue
                dd = d(z['dmg'][0], z['dmg'][1]) + z['dmg'][2]; h.hp = max(1, h.hp - dd); s.log.append(('hazard', h.name, dd))
    def rescue(s, h):
        # 24 Dec: in real play Tamsin gets a downed friend up with a Goodberry (level 2+) or Healing Touch (a slot), moving next to them first.
        down = [x for x in s.H.values() if x.down and not getattr(x, 'out', False) and x is not h]
        if not down or h.down: return False
        if not hasattr(s, 'berries'): s.berries = 10 if s.level >= 2 else 0
        x = min(down, key=lambda x: cheb(x.pos, h.pos))
        if cheb(x.pos, h.pos) > 7: return False
        if s.berries > 0: n = 1; s.berries -= 1
        elif s.slots.get('Tamsin', 0) > 0: n = d(1, 8) + 3; s.slots['Tamsin'] -= 1
        else: return False
        if cheb(x.pos, h.pos) > 1:
            occ = s.occupied()
            spots = [c for c in s.B.sq if c not in occ and s.B.sq[c] not in BLOCK and cheb(c, x.pos) == 1 and cheb(c, h.pos) <= 6]
            if not spots: return False
            h.pos = min(spots, key=lambda c: cheb(c, h.pos))
        s.heal(x, n); return True
    def patch_up(s):
        for x in s.H.values():
            if x.hp * 2 < x.max and x.name != 'Pip' and x.name not in s.healer and not getattr(x, 'out', False) and not getattr(s.H['Pip'], 'out', False):
                s.healer.add(x.name); x.hp = min(x.max, x.hp + d(1, 6) + 4)
        if not OPT.get('oldcarry'):
            # 24 Dec (carry-over fix): what real parties do between fights. Tamsin's Goodberries (10 a mission from level 2,
            # 1 hit point each, eaten by whoever is lowest), Divine Spark on the most hurt hero if it is still unused and the
            # party has fought at least once, and potions at half hit points rather than a third.
            if 'Tamsin' in s.H and s.level >= 2:
                if not hasattr(s, 'berries'): s.berries = 10
                while s.berries > (2 if OPT.get('rescue') else 0):
                    low = [x for x in s.H.values() if x.hp > 0 and x.hp < x.max]
                    if not low: break
                    x = min(low, key=lambda x: x.hp / x.max); x.hp += 1; s.berries -= 1
            if s.fightno >= 1 and s.L.get('spark') and 'spark' not in s.used:
                low = [x for x in s.H.values() if x.hp * 2 < x.max]
                if low: s.used.add('spark'); x = min(low, key=lambda x: x.hp / x.max); x.hp = min(x.max, x.hp + d(1, 8) + s.wis)
        if s.sp and 'Pip' in s.H and not getattr(s.H['Pip'], 'out', False):
            low = lambda: [x for x in s.H.values() if x.hp * 3 < x.max and not getattr(x, 'out', False)]
            if s.level >= 3 and 'mending' not in s.used and low():
                s.used.add('mending')
                for x in s.H.values():
                    if not getattr(x, 'out', False): x.hp = min(x.max, max(x.hp, 0) + d(1, 8))
            if s.level >= 4 and 'prayer' not in s.used and low() and s.slots['Pip'] > 2:
                s.used.add('prayer'); s.slots['Pip'] -= 1
                for x in s.H.values():
                    if not getattr(x, 'out', False): x.hp = min(x.max, max(x.hp, 0) + d(2, 8) + s.wis + 3)
        lim = 3 if OPT.get('oldcarry') else 2
        for x in s.H.values():
            if x.hp * lim < x.max and s.pots[x.name]: s.pots[x.name] -= 1; x.hp = min(x.max, x.hp + d(2, 4) + 2)
        if 'Sereth' in s.H and s.L['arcane'] and not s.arcane and s.slots['Sereth'] < s.L['Sereth']['slots']: s.arcane = True; s.slots['Sereth'] += 1

def pantry_lab(faces):
    b1 = Board([('Owl', 1, 1), ('Hawk', 6, 1)], faces, doors=[((5, 3), (6, 3))])
    at1 = {'Owl': (1, 1), 'Hawk': (6, 1)}
    b2 = Board([('Wren', 1, 1)], faces)
    at2 = {'Wren': (1, 1)}
    n1 = lambda r: b1.name(at1, r); n2 = lambda r: b2.name(at2, r)
    F1 = [(dict(name='Old Gnash', hp=33, attacks=2, dmg=(2, 4, 1)), n1('Hawk C3'))] + \
         [(dict(name='rat', hp=14, dmg=(2, 4, 1)), n1(q)) for q in ('Hawk B2', 'Hawk D2', 'Hawk A3')]
    F2 = [(dict(name='Sister Gloam', hp=35, attacks=2, dmg=(2, 4, 0)), n2('Wren C3'))] + \
         [(dict(name='follower', hp=12, dmg=(2, 4, 0)), n2(q)) for q in ('Wren B3', 'Wren D3', 'Wren B4', 'Wren D4', 'Wren A3')]
    H1 = [n1(q) for q in ('Hawk C5', 'Hawk B5', 'Hawk D5', 'Hawk A5')]
    H2 = [n2(q) for q in ('Wren C1', 'Wren B1', 'Wren D1', 'Wren A1')]
    return [(b1, H1, F1), (b2, H2, F2)]

def spread(b, hs, fs):
    # heroes caught mid-search or mid-talk: each within 3 squares of their written square, on free squares
    taken = {q for _, q in fs}; out = []
    for q in hs:
        opts = [p for p in b.sq if cheb(p, q) <= 3 and p not in taken and p not in out and b.sq[p] not in BLOCK and not any(cheb(p, f) <= 1 for f in taken)]
        p = R.choice(opts) if opts else q
        out.append(p)
    return out

def run(fights, n=3000, mode='Easy', seed=1, level=2, heroes_n=4):
    R.seed(seed); rows = []
    for _ in range(n):
        m = Mission(mode, level, heroes_n); out = []
        for i, fx in enumerate(fights):
            b, hs, fs = fx[:3]
            if m.failed: break
            extra = dict(fx[3]) if len(fx) > 3 and fx[3] else {}
            haz = extra.pop('hazards', None); chal = extra.pop('challenge', None)
            var = extra.pop('variants', None); kind = extra.pop('kind', None); asleep = extra.pop('asleep', False)
            if var and not OPT.get('onestart'):
                x = R.random(); acc = 0
                for w, vb, vh, vf, vc in var:
                    acc += w
                    if x < acc: b, hs, fs = vb, vh, vf; chal = vc if vc is not None else chal; break
            if kind in ('talk', 'spread') and not OPT.get('onestart') and R.random() < (1 / 3 if kind == 'talk' else 1 / 2):
                hs = spread(b, hs, fs)
            m.prestrike = bool(asleep) and not OPT.get('noprestrike')
            if OPT.get('oldorder'):
                if i: m.patch_up()
                if extra: m.traps(**extra)
            else:
                if extra: m.traps(**extra)
                if haz: m.hazards(haz)
                m.patch_up()
            m.chal = dict(chal) if chal and not OPT.get('nochal') else None
            out.append(m.fight(b, hs, fs))
            if m.chal is not None: out[-1]['chal_failed'] = not m.chal.get('done')
        rows.append(dict(f=out, capped=sum(min(2, v) for v in m.dropcount.values()), failed=m.failed, php=sum(h.max for h in m.H.values())))
    return rows

def summary(rows, php=69):
    if rows and isinstance(rows[0], dict) and 'php' in rows[0]: php = rows[0]['php']
    rows = [r['f'] for r in rows if len(r['f']) == len(max((x['f'] for x in rows), key=len))]
    k = len(rows[0]); res = []
    for i in range(k):
        t = sorted(r[i]['taken'] / php for r in rows); n = len(t)
        rd = sorted(r[i]['rounds'] for r in rows)
        res.append(dict(hp=sum(t) / n, lo=t[int(.1 * n)], hi=t[int(.9 * n)], drop=sum(1 for r in rows if r[i]['drops']) / n,
                        drops=sum(r[i]['drops'] for r in rows) / n, wipe=sum(1 for r in rows if r[i]['wipes']) / n,
                        r50=rd[n // 2], r10=rd[int(.1 * n)], r90=rd[int(.9 * n)], contact=sum(r[i]['contact'] or 0 for r in rows) / n))
    return res

if __name__ == '__main__':
    faces = load_tiles(sys.argv[1] if len(sys.argv) > 1 else __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', '..', 'kits', 'kit-10.md'))
    for i, s in enumerate(summary(run(pantry_lab(faces), 3000)), 1):
        print(f"F{i}: hit points lost {s['hp']:.0%} (8 in 10 runs between {s['lo']:.0%} and {s['hi']:.0%}) | a hero drops {s['drop']:.0%} "
              f"(drops per fight {s['drops']:.2f}) | whole party down {s['wipe']:.0%} | rounds {s['r50']} ({s['r10']}-{s['r90']}) | first contact round {s['contact']:.1f}")
