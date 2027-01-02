"""Hero level 1 fights with every move written as data, and two kinds of simulated player (31 Dec 2026).

  table play: a fixed, sensible habit for each hero (the stand-in for how tables choose; NOT yet fitted to recorded choices).
  best play:  on each hero's turn, try every move that hero holds, play the rest of the mission ahead K times for each
              (table play from there on), and take the move with the best average result.

Best play is for judging moves, picks and kit against each other. It must never be used to size foes: see dev/GUIDE.md 7.7.
Own engine (not mapsim.Mission): six heroes with the real hero level 1 sheets, Board geometry from mapsim.
Rules sources: v12/kit-10.md (cards), v12/heroes/*.md (sheets), v12/lantern.md (turns, free swings, conditions as SRD 5.2).
1 Jan 2027 (Joe, 31 Dec): the goal is the mission's result first (win, partial, lose), then survival, then kit.
In: death saves (lantern.md, Going down), traps on the way and hazards, between-fight healing plans, the vault's box.
Still left out (say so in every report): cover, difficult ground, height, Fate tokens, searching and talk outside a fight.
"""
import random, sys, os, json, collections
import mapsim as M
R = random.Random(1)
def d(n, s): return sum(R.randint(1, s) for _ in range(n))
cheb = M.cheb

# ---------------------------------------------------------------- the sheets (v12/heroes/*.md, hero level 1)
SHEET = {
 'Hilda':   dict(hp=12, ac=18, move=5, init=1, sv=dict(str=5, dex=1, con=4, wis=1), slots=0),
 'Pip':     dict(hp=10, ac=17, move=5, init=1, sv=dict(str=1, dex=1, con=2, wis=5), slots=2),
 'Tamsin':  dict(hp=12, ac=14, move=6, init=3, sv=dict(str=3, dex=5, con=2, wis=2), slots=2),
 'Sereth':  dict(hp=7,  ac=12, move=6, init=2, sv=dict(str=-1, dex=2, con=1, wis=2), slots=2),
 'Brannoc': dict(hp=10, ac=13, move=6, init=2, sv=dict(str=-1, dex=4, con=2, wis=1), slots=0),
 'Corin':   dict(hp=9,  ac=13, move=6, init=2, sv=dict(str=-1, dex=4, con=1, wis=0), slots=2)}
DC = dict(Pip=13, Sereth=13, Corin=13, Tamsin=12)
# picks and kit a party may hold: name -> set of flags. Flags known to the engine:
#  Hilda: axes (loadout B), savage, rally, tough, fleet, masterwork, shield1 (reinforced shield)
#  Pip: symbol (blessed holy symbol), tough, fleet, masterwork, firebolt (Magic initiate)
#  Tamsin: blades (loadout B), barbed, masterwork, studded, tough
#  Sereth: magearmor (cast before the mission, one slot), burn (Burning Hands known), wand (focusing), robes (fine), tough, lucky
#  Brannoc: bow (loadout B), crossbow, masterwork, studded, tough
#  Corin: rally, lute (fine lute), masterwork, studded, tough
# Hero level 2 (1 Jan 2027; stage-levelup.md section 3 and 6, heroes/*.md Part 2, Joe's rulings in CLASHES 186 to 202). LEVEL=1 leaves every number as it was.
LEVEL = int(os.environ.get('LEVEL', 1))
L2HP = dict(Hilda=8, Brannoc=7, Pip=7, Sereth=5, Tamsin=8, Corin=6)
# Automatic at hero level 2: Action Surge (Hilda), Cunning Action (Brannoc: quick hide, quick disengage; quick dash is not built), Channel Divinity (Pip: Divine Spark
# to heal or harm, Turn Undead), a third level 1 slot (Pip, Sereth, Corin), Archer's eye (Tamsin, plus 2 to hit with bows), Faerie Fire (Corin), Goodberry (Tamsin: flag goodberry
# = cast before the mission for one slot, four berries). Scholar and Jack of all trades change no fight.
# Pick flags: Hilda hardy cleave shieldwall battlecry hammerblow secondbreath watchful taunt thrower (irongrip: nothing to do, no foe disarms or is grabbed here);
#  Brannoc dirtytrick vanish ambusher knifethrower slippery lucky poisoner fleet; Pip extraslot mending shieldfaith hardy blessedstrikes freebless sanctuary fleet radiant;
#  Sereth extraslot empowered potent recovery burn blink hardy warding; Tamsin hardy steadyaim pinning ambusher fleet lucky markmaster watchful (trapsetter: lay the snare with BTF trap_laid);
#  Corin extraslot inspiring mockingwit songofrest fleet hardy lucky. Picks that only change story or skill checks are not flags.
# Hero level 3 (2 Jan 2027; stage-levelup.md sections 3 and 6, kit-10.md spell cards, campaign.md rare kit). LEVEL=3. Built from the written rule; nothing here has
# been through AI-to-AI yet, and the habits are GUESSED. Automatic: hit points again; Champion (Hilda: critical on 19 or 20); Sneak Attack 2d6; Life Domain (Pip's
# healing spells heal 2 more, 3 with a level 2 slot); level 1 slots Pip 4, Sereth 4, Corin 4, Tamsin 3; two level 2 slots for Pip, Sereth and Corin (s.s2; lantern.md:
# a level 1 spell takes a level 2 slot only when no level 1 slot is left, and does nothing more for it); Spiritual Weapon; Misty Step; Scorching Ray; Evoker (friends
# are safe in Burning Hands); Hunter (Tamsin: once a turn, 1d8 more on a foe already hurt); Healing Touch for Tamsin; Cutting words (Corin: asked when the 1d6 could
# turn a hit, lantern.md Any reaction). Flags: Pip aid (cast before the mission: three heroes 5 more hit points); Corin holdperson, invisibility (on the first
# hand-to-hand hero before the first fight); rare kit plus1 (main weapon), shield1 (Hilda, Pip), ring (armour class and saves), plate (Hilda), mmwand (Sereth, three
# charges). Waiting on Joe's rulings (dev/sim/L3-RULINGS.md): Thief's quick use, Hold Person on leaders, what a level 2 slot does for a level 1 spell.
class U:
    def __init__(s, **k): s.__dict__.update(k)
    def copy(s):
        u = U.__new__(U); u.__dict__ = dict(s.__dict__); return u

FOE_PICK = os.environ.get('FOE_PICK', 'dice')      # 'dice': a foe choosing between equally near heroes rolls for it; 'weakest': it takes the one with fewest hit points
FIGHTS = []      # [(board, hero squares, [(spec, square)])], set by load()
EXTRA = []       # per fight: dict(traps=n, hazards=[...], challenge=dict(squares, deadline) or None)
PRICE = dict(s2scroll=10, mmscroll=5, bhscroll=5, potion=5, greater=13, flash=3, fire=3, oil=1, caltrops=1, smoke=2, resist=6, heroism=8, breath=10, invis=5, revival=13, holy=3)      # kit-10.md, One-use cards, Price
# One-use cards each hero sets out with, from the recorded hero level 1 sheets (new-heroes game for Hilda, Pip, Brannoc, Corin; CAMP2 and
# the 31 Dec fight cards for Tamsin and Sereth). A flag 'kit:a,b' on a hero replaces it; 'nokit' empties it. Caltrops, smoke and antitoxin are not modelled.
KIT = dict(Hilda=['flash'], Pip=['potion', 'potion'], Brannoc=['greater'], Corin=[], Tamsin=['potion', 'oil'], Sereth=['fire'])
DEXHIT = dict(Hilda=3, Pip=3, Tamsin=5, Sereth=4, Brannoc=4, Corin=4)
STEALTH = dict(Hilda=1, Pip=1, Tamsin=5, Sereth=2, Brannoc=6, Corin=2)      # heroes/*.md: Stealth where trained, else dexterity (Hilda and Pip roll it in heavy armour: lantern.md gives no penalty at these hero levels)      # a thrown flask: attack with dexterity
REFINE = not os.environ.get('NOREFINE')
SIG = float(os.environ.get('SIG', 1.5))      # how many standard errors better a move must be to replace the table habit
HEAL_PLANS = ('table', 'keep', 'slots', 'potions', 'none')
# Before the fight (lantern.md, A fight with its own tables): settings by fight number, all off unless given. BTF='{"0": {"first_strike": 1}}'.
# Keys: first_spell, first_strike, asleep, trap_laid, hide_first, choose_ground, ambush.
BTF = json.loads(os.environ.get('BTF', '{}'))
# ADD (1 Jan, the effects a map can add, by fight index): ranged = how many followers shoot (the second, fourth, sixth placed, as the hero level 1 maps have it),
# range = their range in squares; late = [[round, n]] the last n followers placed come in that round instead of standing there at the start;
# more = [[round, n]] n further followers come in that round (round 1: there from the start); goal = the deadline round of a reach-and-act goal, beside the
# leader's first square, or with goal_turns = k on the squares k moves from the heroes' start and farthest from the foes (Joe, 1 Jan: measure the distance, not the leader);
# cap = n: only n foes are in the fight at once and the rest step in one for one as foes fall (Joe, 1 Jan: what a choke point does to a crowd).
ADD = json.loads(os.environ.get('ADD', '{}'))
MAPNAME = os.environ.get('MAP', 'dragon')      # 'dragon' or 'thornwick': the two maps played at hero level 1
def load(step=1, heroes=4, rating=1000, optional=False, traits=False, page=False):
    """optional: the third fight is loaded too (fight by fight work only: a mission would play it as a third fight).
    traits: the followers keep their map's own kind (which shoot and how far, Pack hunter), at this hero level's numbers (Joe, 1 Jan).
    page: size each fight as the map's rating page does, with the map's own factors for main, climax and optional (cal2.json, key map@hero level).
    Off, every fight is the plain anchor size, which is smaller than most pages print (found 1 Jan: the Mine at hero level 2 came out with two beetles for the page's five)."""
    import importlib, plainmap as P, calib as C
    D = importlib.import_module(MAPNAME)
    G = P.G_for(D.MAP, 1.0)
    if page:
        cal = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cal2.json')))[f'{MAPNAME}@{step}'][str(heroes)]
        c1, c2 = cal[0], cal[1]; c3 = cal[2] if len(cal) > 2 else 1.0
        G['anchor'] = lambda level, role, hs: {'main': P.ANCH_ALL[level][0] * c1, 'climax': P.ANCH_ALL[level][1] * c2, 'optional': (P.ANCH_ALL[level][0] + P.ANCH_ALL[level][1]) / 2 * c3}[role] * hs
    fs, info = P.build(D.MAP, G, step, heroes, rating); ids = ['F1', 'F2']
    if traits:
        fs = []
        for fid in ('F1', 'F2'):
            F = D.MAP[fid]; parts, extra = C.path_row(G, fid, step, heroes, rating)
            fs.append((F['board'], F['heroes'][:heroes], C.foes_from(parts, extra, F['foes'], F['minion'][0], F.get('leader_range', 1), F.get('minion_kind'))))
    if optional and 'F3' in D.MAP:
        F = D.MAP['F3']; parts, extra = C.path_row(G, 'F3', step, heroes, rating)
        fs.append((F['board'], F['heroes'][:heroes], C.foes_from(parts, extra, F['foes'], F['leader'], F.get('leader_range', 1))))
        info.append(f"F3 {G['text'](parts)}"); ids.append('F3')
    FIGHTS[:] = fs
    EXTRA[:] = [dict(traps=D.MAP[f].get('traps', 0), hazards=D.MAP[f].get('hazards', []), challenge=D.MAP[f].get('challenge'), sleeps=D.MAP[f].get('asleep', False)) for f in ids]
    if MAPNAME == 'dragon':
        EXTRA[1]['board_traps'] = [D.n2('Newt C1')]      # Silas's tripwire at the foot of the ladder (A5): on the north-wall way to the box. Sprung in round 1 in 8 of 8 recorded vault fights
        if len(EXTRA) > 2 and hasattr(D, 'n3'): EXTRA[2]['cover'] = {D.n3('Bat D4')}      # the cave's fight table: "Cover and height: the boulder, Bat D4"
        # Traps a party actually passes (the Dragon map's areas, read 1 Jan): before F1 only the ledger tower on the records chest (the rake is in the
        # barn doorway, off the road); before F2 the loose rock, and only on the goat track. So one each, not the two each that sized the old pages.
        EXTRA[0]['traps'] = 1; EXTRA[1]['traps'] = 1
    else:
        for X in EXTRA: X['traps'] = min(1, X['traps'])      # same reading for the Mill until its areas are read: one trap on the route before each fight
    return info

class State:
    def clone(s):
        c = State.__new__(State); c.__dict__ = dict(s.__dict__)
        c.H = [h.copy() for h in s.H]; c.F = [f.copy() for f in s.F]
        c.slots = dict(s.slots); c.s2 = dict(s.s2); c.via2 = set(s.via2); c.kit = {k: list(v) for k, v in s.kit.items()}; c.used = set(s.used); c.order = list(s.order); c.bless = set(s.bless); c.stats = dict(s.stats); c.caltrops = set(s.caltrops); c.breath = dict(s.breath); c.tally = dict(s.tally)
        c.log = None; return c
    def __init__(s, party, flags=None):
        s.flags = {k: set(v) for k, v in (flags or {}).items()}; s.H = []
        for nm in party:
            S = SHEET[nm]; fl = s.flags.get(nm, set()); hp = S['hp'] + (3 if 'tough' in fl else 0) + ((L2HP[nm] + (1 if 'tough' in fl else 0)) * min(LEVEL - 1, 2) if LEVEL >= 2 else 0) + (4 if 'hardy' in fl else 0); ac = S['ac']
            if nm == 'Hilda': ac = 16 if 'axes' in fl else 18 + ('shield1' in fl)
            if nm == 'Sereth': ac = (15 if 'magearmor' in fl else 12) + ('robes' in fl)
            if 'studded' in fl: ac += 1
            if nm == 'Hilda' and 'plate' in fl and 'axes' not in fl: ac += 2      # plate 18 for chain mail 16
            if nm == 'Pip' and 'shield1' in fl: ac += 1
            if 'ring' in fl: ac += 1; S = dict(S, sv={k: v + 1 for k, v in S['sv'].items()})
            s.H.append(U(name=nm, side='h', hp=hp, max=hp, ac=ac, move=S['move'] + ('fleet' in fl), init=S['init'] + (2 if 'alert' in fl else 0), amb='ambusher' in fl, sv=S['sv'],
                         down=False, out=False, stable=False, fails=0, succ=0, pos=None, react=True, conc=None, temp=0, dodge=False, insp=False, shield=False,
                         acdrop=0, helped=False, resist=False, heroic=False, invis=False, hidden=False))
        s.slots = {h.name: SHEET[h.name]['slots'] - (1 if 'magearmor' in s.flags.get(h.name, ()) else 0) + (1 if LEVEL >= 2 and h.name in ('Pip', 'Sereth', 'Corin') else 0) + (1 if LEVEL >= 3 and h.name in ('Pip', 'Sereth', 'Corin', 'Tamsin') else 0) + (1 if 'extraslot' in s.flags.get(h.name, ()) else 0) for h in s.H}
        s.berries = 0
        s.s2 = {h.name: 2 if LEVEL >= 3 and h.name in ('Pip', 'Sereth', 'Corin') else 0 for h in s.H}; s.via2 = set(); s.wand = 3 if 'mmwand' in s.flags.get('Sereth', ()) else 0
        if LEVEL >= 3 and 'aid' in s.flags.get('Pip', ()) and s.s2.get('Pip'):      # Aid before the mission: the three with the fewest hit points
            s.s2['Pip'] -= 1
            for x in sorted(s.H, key=lambda x: x.max)[:3]: x.max += 5; x.hp += 5
        if LEVEL >= 3 and 'invisibility' in s.flags.get('Corin', ()) and s.s2.get('Corin'):
            s.s2['Corin'] -= 1; t = [x for x in s.H if x.name in ('Brannoc', 'Hilda')]
            if t: t[0].invis = True
        if LEVEL >= 2 and 'goodberry' in s.flags.get('Tamsin', ()) and 'Tamsin' in s.slots: s.slots['Tamsin'] -= 1; s.berries = 4
        s.used = set(); s.kit = {}; s.caltrops = set(); s.smoke = None; s.breath = {}; s.tally = {}; s.arr = ()
        for h in s.H:
            fl = s.flags.get(h.name, set()); k = list(KIT[h.name])
            if 'nokit' in fl or os.environ.get('NOKIT'): k = []
            for f in fl:
                if f.startswith('kit:'): k = [x for x in f[4:].split(',') if x]
            s.kit[h.name] = k
        s.fi = -1; s.F = []; s.order = []; s.ti = 0; s.round = 0; s.over = True; s.bless = set(); s.lost = False
        s.stats = dict(drops=0, hp=0, rounds=0, wipes=0, out=0, burnt=0, kit=0, trap=0, fatt=0, fturn=0, peak=0, peakn=0); s.receipt = None; s.lastadv = 0; s.log = collections.Counter(); s.avail = collections.Counter(); s.regret = collections.Counter()
    def fl(s, h, f): return f in s.flags.get(h.name, ())
    def npot(s): return sum(1 for nm, k in s.kit.items() for x in k if x in ('potion', 'greater') and not s.hero(nm).out)
    def spend(s, h, card): s.kit[h.name].remove(card); s.stats['kit'] += PRICE[card]
    def hero(s, nm): return next((h for h in s.H if h.name == nm), None)
    def B(s): return FIGHTS[s.fi][0]
    def foes(s): return [f for f in s.F if f.alive]
    def up(s): return [h for h in s.H if not h.down]
    def occ(s): return {h.pos for h in s.H} | {f.pos for f in s.foes()}
    def adj(s, a, b): return s.B().adjacent(a, b)
    def awake(s, f): return f.alive and not f.asleep and not f.incap
    # ------------------------------------------------------------ fights
    def start_fight(s):
        s.fi += 1; b, hsq, foes = FIGHTS[s.fi]; s.F = []
        for i, (sp, sq) in enumerate(foes):
            s.F.append(U(name=sp['name'], num=i, side='f', hp=sp['hp'], max=sp['hp'], ac=sp.get('ac', 12), hit=sp.get('hit', 4), dmg=sp['dmg'], att=sp.get('attacks', 1),
                         move=sp.get('speed', 6), save=sp.get('save', 1), pos=sq, alive=True, react=True, asleep=False, incap=False, fresh=False,
                         mock=False, blind=False, held=False, oiled=False, burning=False, charmed=False, marked=False, ensn=False, disarmed=False, undead=sp.get('undead', False)))
        A = ADD.get(str(s.fi), {}); s.arr = (); s.tally = {}
        for f, (sp, _) in zip(s.F, foes):      # the map's own kinds, when load() was asked for them; ADD plain = 1 plays them all hand to hand
            f.rng = sp.get('range', 1) if sp.get('range', 1) > 2 and not A.get('plain') else 0; f.pack = bool(sp.get('pack')) and not A.get('plain')
        wave = []
        for rnd, n in A.get('late', []):      # held back: the same foes, later
            back = [f for f in s.F if f.num > 0 and f.alive][-n:] if n else []
            for f in back: f.alive = False; f.hp = 0; wave.append((rnd, f.num))
        nxt = len(s.F)
        for rnd, n in A.get('more', []):      # further foes: more of the same follower
            for k in range(n):
                sp = foes[1 + (nxt - 1) % (len(foes) - 1)][0] if len(foes) > 1 else foes[0][0]      # the map's own follower kinds, in turn
                s.F.append(U(name=sp['name'], num=nxt, side='f', hp=0, max=sp['hp'], ac=sp.get('ac', 12), hit=sp.get('hit', 4), dmg=sp['dmg'], att=sp.get('attacks', 1),
                             move=sp.get('speed', 6), save=sp.get('save', 1), pos=foes[1 + k % max(1, len(foes) - 1)][1] if len(foes) > 1 else foes[0][1], alive=False, react=True, asleep=False, incap=False, fresh=False,
                             mock=False, blind=False, held=False, oiled=False, burning=False, charmed=False, marked=False, ensn=False, disarmed=False, undead=False, rng=0 if A.get('plain') or sp.get('range', 1) <= 2 else sp['range'], pack=bool(sp.get('pack')) and not A.get('plain')))
                wave.append((rnd, nxt)); nxt += 1
        fol = [f for f in s.F if f.num > 0]
        for f in (fol if A.get('allshoot') else fol[1::2])[:A.get('ranged', 0)]: f.rng = A.get('range', 8)
        for f in s.F: f.prone = False; f.pinned = False; f.taunt = False; f.glow = False; f.turned = 0
        for h in s.H: h.sfaith = False; h.sanct = False; h.cry = False; h.steady = False; h.slipafter = False
        s.cap = A.get('cap', 0)
        if s.cap:
            wave = [w for w in wave if w[1] < s.cap]
            for f in s.F[s.cap:]: f.alive = False; f.hp = 0; wave.append((99, f.num))
        s.arr = tuple(sorted(wave))
        for h, sq in zip(s.H, hsq):
            h.pos = sq; h.react = True; h.conc = None; h.temp = 0; h.dodge = False; h.shield = False
            h.acdrop = 0; h.helped = False; h.resist = False; h.heroic = False; h.invis = False; h.hidden = False
            if h.down and not h.out: h.down = False; h.stable = False; h.fails = h.succ = 0; h.hp = 1      # anyone down gets up on 1 after a fight; out cold stays out
        s.used = {u for u in s.used if not u.startswith('fight:')}; s.bless = set(); s.caltrops = set(); s.smoke = None
        X = EXTRA[s.fi] if s.fi < len(EXTRA) else {}
        if os.environ.get('NOTRAPS'): X = dict(X, traps=0, hazards=[])
        if os.environ.get('NOBOX'): X = dict(X, challenge=None)
        s.walk_in(X)
        ch = X.get('challenge')
        if A.get('goal'):
            lp = foes[0][1]; sqs = [q for q in b.sq if cheb(q, lp) == 1 and b.sq[q] not in M.BLOCK and q not in {x[1] for x in foes}]
            if A.get('goal_turns'):
                k = A['goal_turns']; dm = {}
                for q0 in hsq:
                    for q, v in b.paths(q0, set())[0].items(): dm[q] = min(dm.get(q, 99), v)
                taken = set(hsq) | {x[1] for x in foes}
                ring = [q for q, v in dm.items() if 6 * (k - 1) < v <= 6 * k and q not in taken]
                sqs = sorted(ring, key=lambda q: (-min(cheb(q, x[1]) for x in foes), q))[:2]
                if not ring: raise ValueError(f'no square {k} moves from the heroes on this fight: the tiles are too small')
            ch = dict(kind='reach', squares=sqs or [lp], deadline=A['goal'])
        s.receipt = False if ch else None; s.box = ch; s.btraps = set(X.get('board_traps', []))
        gl, gf = R.randint(1, 20), R.randint(1, 20)          # Lantern: one roll for the leader, one for the followers
        o = [((max(R.randint(1, 20), R.randint(1, 20)) if h.amb else R.randint(1, 20)) + h.init, R.random(), ('h', i)) for i, h in enumerate(s.H)] + [((gl if f.num == 0 else gf), R.random(), ('f', f.num)) for f in s.F]      # foes still to come hold their place in the order and do nothing until they are in
        o.sort(key=lambda t: (-t[0], t[1])); s.order = [t[2] for t in o]; s.ti = 0; s.round = 1; s.over = False
        s.hide_sq = set(X.get('hide_sq', ())); s.snare = False
        if s.arr: s.arrive(1)
        bf = dict(X.get('before', {})); bf.update(BTF.get(str(s.fi), {}))
        if bf: s.before(bf)
    def before(s, b):
        """What the fight's Before the fight table allows, played as a table would (the habit; best play is not asked here)."""
        F = s.F
        if b.get('choose_ground'):      # fighters on the start squares nearest the foes, casters farthest
            sq = sorted([h.pos for h in s.H], key=lambda q: min(cheb(q, f.pos) for f in F))
            rank = dict(Hilda=0, Brannoc=1, Pip=2, Corin=3, Tamsin=4, Sereth=5)
            if 'blades' in s.flags.get('Tamsin', ()): rank['Tamsin'] = 1
            if s.flags.get('Brannoc', set()) & {'bow', 'crossbow'}: rank['Brannoc'] = 4
            for h, q in zip(sorted(s.H, key=lambda h: rank[h.name]), sq): h.pos = q
        if b.get('asleep'): F[0].asleep = True; F[0].nat = True      # the leader sleeps until hurt, or until the end of round 1
        if b.get('hide_first'):
            for h in s.up():
                if STEALTH[h.name] >= 5: h.hidden = s.d20() + STEALTH[h.name] >= 12
        if b.get('trap_laid'): s.snare = True      # the first foe to move: dexterity save 13 or held until it spends an action
        if b.get('first_spell'):      # each hero may cast one spell before initiative: the two that last the fight
            p = s.hero('Pip'); t = s.hero('Tamsin')
            if p and not p.down and s.slots['Pip'] >= 2:
                s.slots['Pip'] -= 1; p.conc = ('bless',); s.bless = {x.name for x in sorted(s.up(), key=lambda x: (x.name in ('Pip', 'Corin'), x.name == 'Pip'))[:3]}; s.count('Pip: Bless')
            if t and not t.down and any(k not in s.used for k in ('fe1', 'fe2')):
                s.used.add('fe1' if 'fe1' not in s.used else 'fe2'); t.conc = ('mark', F[0].num); F[0].marked = True; s.count("Tamsin: Hunter's Mark")
        if b.get('first_strike'):      # one hero's whole option before initiative, unseen, so with advantage
            pref = dict(Brannoc=0, Tamsin=1, Hilda=2, Sereth=3, Corin=4, Pip=5); up = s.up()
            if up:
                h = min(up, key=lambda h: pref[h.name]); h.hidden = True; o = table_pick(s, h)
                if o: do(s, h, o)
        if b.get('ambush'):      # foes strike first: each acts once before initiative
            for f in list(F):
                if f.alive and s.up(): s.foe_turn(f)
        s.check_over()
    def walk_in(s, X):
        """Traps and hazards on the way to this fight (mapsim, 24 Dec): about half the traps are found; one that goes off asks a
        dexterity save, difficulty 11, and does a follower's hit. Neither ever drops a hero."""
        dmg = s.F[-1].dmg if s.F else (1, 6, 1)
        for _ in range(X.get('traps', 0)):
            alive = [h for h in s.H if not h.down]
            if not alive: return
            h = R.choice(alive)
            if R.random() < 0.5 or s.hsave(h, 'dex', 11): continue
            n = min(h.hp - 1, d(dmg[0], dmg[1]) + dmg[2]); h.hp -= n; s.stats['hp'] += n; s.stats['trap'] += n
        for z in X.get('hazards', []):
            if R.random() >= z.get('p', 1): continue
            for h in [h for h in s.H if not h.down]:
                if s.hsave(h, 'con' if z.get('ability', 'con') == 'con' else 'dex', z['save']): continue
                n = min(h.hp - 1, d(*z['dmg'][:2]) + z['dmg'][2]); h.hp -= n; s.stats['hp'] += n; s.stats['trap'] += n
    def death_save(s, h):
        """lantern.md, Going down, Challenge mode."""
        if h.stable or h.out: return
        if os.environ.get('NODS'): return
        r = R.randint(1, 20)
        if r == 20: h.down = False; h.hp = 1; h.fails = h.succ = 0; return
        if r == 1: h.fails += 2
        elif r >= 10: h.succ += 1
        else: h.fails += 1
        if h.fails >= 3: h.out = True; s.stats['out'] += 1
        elif h.succ >= 3: h.stable = True
    def hsave(s, h, ab, dc):
        """A hero's save: Halfling luck for Pip, Bless and a potion of heroism add 1d4 each (kit-10.md S6, card 27)."""
        return s.d20(0, h.name == 'Pip') + h.sv[ab] + (d(1, 4) if h.name in s.bless else 0) + (d(1, 4) if h.heroic else 0) >= dc
    def line(s, a, b):
        n = 4 * cheb(a, b); cells = set()
        for i in range(1, n):
            t = i / n; c = (int(round(a[0] + (b[0] - a[0]) * t)), int(round(a[1] + (b[1] - a[1]) * t)))
            if c != a and c != b: cells.add(c)
        return cells
    def cover(s, a, b):
        """lantern.md, attack table: half cover plus 2, three-quarters plus 5, from the printed squares the shot passes (mapsim, 17 Dec). Creatures give none: the page does not say so."""
        if os.environ.get('NOCOVER') or cheb(a, b) <= 1: return 0
        # 2 Jan 2027: cover comes only from the squares the fight's own "On the squares" table names (lantern.md, Fights: "use those and no others").
        # Until now every printed rock, bush and wall square in the line gave it (carried over from mapsim, 17 Dec). The table never plays that: at the Ridge
        # Lantern asked for the plain number on 12 of 16 shots that crossed such a square, and the Ridge's and the Dragon's fight tables name none ("Cover and height: None").
        # It had the engine's Tamsin and Sereth hitting 58% where the table hits 87%. PRINTEDCOVER=1 gives the old way. A fight's named squares: EXTRA[fi]['cover'].
        if not os.environ.get('PRINTEDCOVER'):
            named = EXTRA[s.fi].get('cover') if 0 <= s.fi < len(EXTRA) else None
            return 2 if named and any(c in named for c in s.line(a, b)) else 0
        best = 0
        for c in s.line(a, b):
            ch = s.B().sq.get(c, '.')
            if ch in 'PBsTO': best = max(best, 5)
            elif ch in '=baxfo': best = max(best, 2)
        return best
    def height(s, a, b): return 0 if os.environ.get('NOHEIGHT') else 2 if s.B().sq.get(a) in M.RAISED and s.B().sq.get(b) not in M.RAISED else 0
    def in_smoke(s, a, b):
        if not s.smoke: return False
        q = s.smoke[0]; return a in q or b in q or any(c in q for c in s.line(a, b))
    def push(s, f, h):
        """Shove a foe one square straight away from the hero, if that square is free (Shield bash, Tavern brawler). A push draws no free swings."""
        sg = lambda v: (v > 0) - (v < 0); q = (f.pos[0] + sg(f.pos[0] - h.pos[0]), f.pos[1] + sg(f.pos[1] - h.pos[1]))
        if f.alive and q != f.pos and q not in s.occ() and s.B().step_ok(f.pos, q): f.pos = q
        return True
    def slip(s, h):
        """Disengage: the whole move, to the reachable free square farthest from the nearest foe, with no free swings."""
        dist, _ = s.paths(h); occ = s.occ() - {h.pos}; F = s.foes()
        if not F: return
        c = [(-min(cheb(p, f.pos) for f in F), dist[p], p) for p in dist if dist[p] <= h.move and p not in occ]
        if c: h.pos = min(c)[2]
    def unit(s, ref): return s.H[ref[1]] if ref[0] == 'h' else s.F[ref[1]]
    def arrive(s, upto, limit=99):
        """Foes due by this round come in on their first squares, or the nearest free one."""
        due = [x for x in s.arr if x[0] <= upto][:limit]; s.arr = tuple(x for x in s.arr if x not in due)
        for _, num in due:
            f = s.F[num]; occ = s.occ()
            if f.pos in occ:
                free = [q for q in s.B().sq if s.B().sq[q] not in M.BLOCK and q not in occ]
                if not free: continue
                f.pos = min(free, key=lambda q: (cheb(q, f.pos), q))
            f.alive = True; f.hp = f.max; f.came = s.round
    def check_over(s):
        if getattr(s, 'cap', 0) and s.arr and len(s.foes()) < s.cap: s.arrive(99, s.cap - len(s.foes()))      # a place at the front is free: the next one steps in
        if not s.foes() and s.arr: s.arrive(s.arr[0][0])      # the last foe down brings the next lot at once
        if not s.foes(): s.over = True
        elif not s.up(): s.over = True; s.lost = True; s.stats['wipes'] += 1
        return s.over
    def advance(s):
        s.ti += 1
        if s.ti >= len(s.order):
            s.ti = 0; s.round += 1; s.stats['rounds'] += 1
            for u in s.H + s.F: u.react = True
            if s.arr: s.arrive(s.round)
            if s.tally: s.stats['peak'] += max(len(v) for v in s.tally.values()); s.stats['peakn'] += 1; s.tally = {}
            for f in s.F:
                if getattr(f, 'nat', False): f.nat = False; f.asleep = False
            if s.box and s.receipt is False and s.round > s.box['deadline']: s.receipt = None; s.stats['burnt'] += 1      # the receipt burns: a partial at best
            if s.round > 30: s.over = True
    def play(s, policy, mission=True):
        """Run on from the current point: to the end of this fight, or of the mission."""
        while True:
            if s.over:
                if s.lost or not mission or s.fi + 1 >= len(FIGHTS): return s
                bp = getattr(policy, 'between_plan', None); s.between(bp(s) if bp else 'table'); s.start_fight()
            u = s.unit(s.order[s.ti])
            if u.side == 'f':
                if u.alive: s.foe_turn(u)
            elif u.down: s.death_save(u)
            else:
                u.dodge = False; u.shield = False; u.acdrop = 0; u.tpos = u.pos; u.steady = False
                if u.name == 'Hilda':
                    for x in s.H: x.cry = False
                policy(s, u)
                if s.smoke and s.smoke[1] == u.name: s.smoke = None if s.smoke[2] else (s.smoke[0], u.name, True)      # a smoke pellet lasts to the end of the thrower's next turn
            if not s.check_over(): s.advance()
    def between(s, plan='table'):
        """The walk between fights. Plans (best play chooses by looking ahead; table play uses 'table'):
        table: a potion under half, then Healing Touch under a third, keeping one slot (what recorded tables did).
        slots: slots first on anyone under half, down to none; a potion only for someone still under a third.
        potions: potions for anyone under half; no slots.   none: nothing."""
        live = lambda: sorted([h for h in s.H if not h.out], key=lambda h: h.hp / h.max)
        p = s.hero('Pip'); p = p if p and not p.out else None
        def potion(h):      # between fights anyone may hand a potion over: the plain ones first
            for kind, dice in (('potion', (2, 4, 2)), ('greater', (4, 4, 4))):
                for nm in s.kit:
                    if kind in s.kit[nm] and not s.hero(nm).out:
                        s.kit[nm].remove(kind); s.stats['kit'] += PRICE[kind]; s.heal(h, d(dice[0], dice[1]) + dice[2]); return
        def cure(h): s.slots['Pip'] -= 1; s.heal(h, d(2, 8) + 3)
        hi = s.hero('Hilda')
        if plan != 'none':      # hero level 2 picks used outside a fight: Prayer of mending, Song of rest, Arcane recovery, and the berries
            miss = sum(x.max - x.hp for x in s.H if not x.out)
            for who, flag, die in (('Pip', 'mending', 8), ('Corin', 'songofrest', 6)):
                c = s.hero(who)
                if c and not c.out and s.fl(c, flag) and flag not in s.used and miss >= 3 * len(s.H):
                    s.used.add(flag)
                    for x in s.H:
                        if not x.out: s.heal(x, d(1, die)) if x.down else setattr(x, 'hp', min(x.max, x.hp + d(1, die)))
            se = s.hero('Sereth')
            if se and not se.out and s.fl(se, 'recovery') and 'recovery' not in s.used and s.slots['Sereth'] < SHEET['Sereth']['slots'] + min(LEVEL - 1, 2): s.used.add('recovery'); s.slots['Sereth'] += 1
            ta = s.hero('Tamsin')
            while s.berries and ta and not ta.out:
                x = max([y for y in s.H if not y.out], key=lambda y: y.max - y.hp)
                if x.max - x.hp < 3: break
                s.berries -= 1; s.heal(x, d(1, 4) + 1)
        if plan != 'none':      # Healer (stage-heroes.md): the kit heals 1d6 plus 4, once per friend per mission, and costs nothing
            for hl in s.H:
                if hl.out or hl.down or not s.fl(hl, 'healer'): continue
                for x in live():
                    if x is not hl and x.max - x.hp >= 4 and 'healer:' + hl.name + x.name not in s.used: s.used.add('healer:' + hl.name + x.name); s.heal(x, d(1, 6) + 4)
        if plan != 'none' and hi and not hi.out and ('secondwind' not in s.used or (s.fl(hi, 'secondbreath') and 'secondwind2' not in s.used)) and hi.hp * 2 < hi.max: s.used.add('secondwind2' if 'secondwind' in s.used else 'secondwind'); s.heal(hi, d(1, 10) + LEVEL)
        co = s.hero('Corin'); co = co if co and not co.out else None
        def spell(h):       # Pip's Healing Touch first, then Corin's Healing Word
            if p and s.slots['Pip'] > 0: s.slots['Pip'] -= 1; s.heal(h, d(2, 8) + 3); return True
            if co and s.slots['Corin'] > 0: s.slots['Corin'] -= 1; s.heal(h, d(2, 4) + 3); return True
            return False
        if plan == 'table':
            # What the recorded hero level 1 tables did (CAMP2, the new-heroes game, fine-kit; 1 Jan): they heal with spell slots after
            # a fight until nobody is missing 5 or more, keeping none back, and did not drink a potion between fights in any record.
            for _ in range(6):
                h = max([x for x in s.H if not x.out], key=lambda x: x.max - x.hp, default=None)
                if h is None or h.max - h.hp < 5 or not spell(h): break
            for h in live():
                if s.npot() and h.hp * 3 < h.max: potion(h)
        elif plan == 'keep':      # the 31 Dec habit, kept as a plan: a potion under half, then Healing Touch under a third, keeping one slot
            for h in live():
                if s.npot() and h.hp * 2 < h.max: potion(h)
            for h in live():
                if p and s.slots['Pip'] > 1 and h.hp * 3 < h.max: cure(h)
        elif plan == 'slots':
            for h in live():
                if p and s.slots['Pip'] > 0 and h.hp * 2 < h.max: cure(h)
            for h in live():
                if s.npot() and h.hp * 3 < h.max: potion(h)
        elif plan == 'potions':
            for h in live():
                if s.npot() and h.hp * 2 < h.max: potion(h)
    # ------------------------------------------------------------ dice and damage
    def has2(s, nm): return LEVEL >= 3 and (s.s2.get(nm, 0) > 0 or (nm in s.via2 and s.slots.get(nm, 0) > 0))
    def use2(s, nm):
        if s.s2.get(nm, 0) > 0: s.s2[nm] -= 1
        else: s.slots[nm] -= 1; s.via2.discard(nm)
    def topup(s, nm):      # no level 1 slot left: the next level 1 spell takes a level 2 slot
        if LEVEL >= 3 and s.slots.get(nm) == 0:
            s.via2.discard(nm)
            if s.s2.get(nm, 0) > 0: s.s2[nm] -= 1; s.slots[nm] = 1; s.via2.add(nm)
    def ld(s, nm): return 0 if LEVEL < 3 or nm != 'Pip' else 3 if nm in s.via2 else 2      # Life Domain
    def d20(s, adv=0, halfling=False):
        a, b = R.randint(1, 20), R.randint(1, 20); r = max(a, b) if adv > 0 else min(a, b) if adv < 0 else a
        if halfling and r == 1: r = R.randint(1, 20)
        return r
    def attack(s, h, f, bonus, ranged=False, adv=0):
        """A hero's attack roll: 0 miss, 1 hit, 2 critical."""
        if f.asleep or f.incap or f.held or f.blind or getattr(f, 'para', False): adv += 1
        if h.helped: adv += 1; h.helped = False
        if getattr(h, 'cry', False): adv += 1; h.cry = False      # Battle cry: advantage on the next attack before Hilda's next turn
        if getattr(f, 'glow', False): adv += 1      # Faerie Fire
        if getattr(f, 'prone', False): adv += -1 if ranged and not s.adj(h.pos, f.pos) else 1      # knocked flat (SRD): advantage from beside it, disadvantage from farther off
        if h.hidden or h.invis: adv += 1; h.hidden = False; h.invis = False      # unseen: advantage, and the attack gives him away
        if ranged and any(s.awake(g) and s.adj(h.pos, g.pos) for g in s.foes()): adv -= 1
        if s.in_smoke(h.pos, f.pos) and not s.fl(h, 'clearvision'): adv -= 1
        s.lastadv = adv; r = s.d20(adv, h.name == 'Pip')
        if r == 1 and s.fl(h, 'lucky') and 'lucky:' + h.name not in s.used: s.used.add('lucky:' + h.name); r = max(r, R.randint(1, 20))
        if r == 1: return 0
        if r == 20 or (r == 19 and LEVEL >= 3 and h.name == 'Hilda' and not os.environ.get('NOCHAMPION')): return 2      # Champion
        ac = f.ac + (s.cover(h.pos, f.pos) if ranged else 0)
        tot = r + bonus + (s.height(h.pos, f.pos) if ranged else 0) + (d(1, 4) if h.name in s.bless else 0) + (d(1, 4) if h.heroic else 0)
        if tot < ac and h.insp and tot + 6 >= ac: h.insp = False; tot += d(1, 6)      # Bardic Inspiration: spent on a near miss
        if tot < ac and s.fl(h, 'lucky') and 'lucky:' + h.name not in s.used:          # Lucky (any holder): once a mission, a second go, keep the better
            s.used.add('lucky:' + h.name); r2 = R.randint(1, 20)
            if r2 == 20: return 2
            tot = max(tot, tot - r + r2)
        return 1 if tot >= ac else 0
    def hurt_foe(s, f, n, fire=False, by=None):
        if not f.alive or n <= 0: return
        if fire and f.oiled: n += 5; f.oiled = False
        f.hp -= n; f.asleep = False; f.incap = False; f.charmed = False; f.turned = 0
        if getattr(f, 'para', False) and not os.environ.get('OLDHOLD'):      # Hold Person ends when the held creature takes damage
            f.para = False
            for h in s.H:
                if h.conc == ('hold', f.num): h.conc = None
        if f.hp <= 0:
            f.alive = False
            for h in s.H:
                if h.conc in (('mark', f.num), ('ensn', f.num)): h.conc = ('mark', None) if h.conc[0] == 'mark' else None
    def hurt_hero(s, h, n):
        if h.down or n <= 0: return
        t = min(h.temp, n); h.temp -= t; n -= t
        took = min(n, h.hp); h.hp -= took; s.stats['hp'] += took
        if h.hp <= 0:
            h.down = True; s.stats['drops'] += 1; s.stats['down ' + h.name] = s.stats.get('down ' + h.name, 0) + 1; s.drop_conc(h)
        elif h.conc and s.d20() + h.sv['con'] + (d(1, 4) if h.name in s.bless else 0) < max(10, n // 2): s.drop_conc(h)
    def drop_conc(s, h):
        c = h.conc; h.conc = None
        if not c: return
        if c[0] == 'bless': s.bless = set()
        if c[0] == 'invis': h.invis = False
        if c[0] == 'ensn':
            for f in s.F: f.held = False; f.ensn = False
        if c[0] == 'sleep':
            for f in s.F: f.asleep = False; f.incap = False
        if c[0] == 'mark':
            for f in s.F: f.marked = False
        if c[0] == 'ff':
            for f in s.F: f.glow = False
        if c[0] == 'hold':
            for f in s.F: f.para = False
    def heal(s, h, n):
        if h.out: return
        h.fails = h.succ = 0; h.stable = False
        if h.down: h.down = False; h.hp = min(h.max, n)
        else: h.hp = min(h.max, h.hp + n)
    def fsave(s, f, dc, adv=0): return s.d20(adv) + f.save >= dc
    # ------------------------------------------------------------ movement
    def free_swings(s, mover, frm, to):
        if mover.side == 'h':
            for f in s.foes():
                if f.react and s.awake(f) and not f.held and s.adj(f.pos, frm) and not s.adj(f.pos, to) and not (f.charmed and mover.name == 'Corin'):
                    f.react = False; s.foe_hit(f, mover)
        else:
            for h in s.up():
                if h.react and s.adj(h.pos, frm) and not s.adj(h.pos, to):
                    h.react = False
                    if s.melee(h, mover, bonus_action=False, reaction=True) and s.fl(h, 'watchful'): return True      # Watchful: the foe stops dead
    def walk(s, u, dest, prev):
        path = []; c = dest
        while c != u.pos: path.append(c); c = prev[c]
        for nxt in reversed(path):
            if u.side == 'f' and getattr(s, 'snare', False):
                s.snare = False
                if not s.fsave(u, 13): u.snared = True; return False      # held by the snare: it cannot move (Joe, 1 Jan: movement only; it still attacks what it can reach)
            frm = u.pos
            if s.free_swings(u, frm, nxt): return False
            u.pos = nxt
            if nxt in s.caltrops:      # card 21: dexterity save 13 or 1 damage and the move stops
                if u.side == 'f':
                    if u.alive and not s.fsave(u, 13): s.hurt_foe(u, 1); return False
                elif not u.down and not s.hsave(u, 'dex', 13): s.hurt_hero(u, 1); return False
            if u.side == 'h' and nxt in getattr(s, 'btraps', ()):      # a trap on the fight's own squares: the move stops there (lantern.md, A move stops); dexterity save or a follower's hit, never a fall
                s.btraps.discard(nxt)
                n = d(1, 6) + 1      # recorded (8 vault fights): a dexterity save against 10, half on a pass; the mover keeps the action
                if s.hsave(u, 'dex', 11): n = 0 if (s.fl(u, 'slippery') and 'slippery' not in s.used and not s.used.add('slippery')) else n // 2      # 11: recorded Brannocs (dexterity save +4) were asked for 7 or more, 13 times of 14
                n = min(u.hp - 1, n); u.hp -= n; s.stats['hp'] += n; s.stats['trap'] += n
                return False
            if (u.side == 'f' and not u.alive) or (u.side == 'h' and u.down): return False
        return True
    def paths(s, u):
        blocked = ({f.pos for f in s.foes()} if u.side == 'h' else {h.pos for h in s.up()}) - {u.pos}
        if LEVEL >= 3 and getattr(u, 'name', None) == 'Brannoc' and not os.environ.get('NOTHIEF'):      # Thief (hero level 3): climbing costs him nothing extra
            b = s.B(); b.freeclimb = True
            try: return b.paths(u.pos, blocked)
            finally: b.freeclimb = False
        return s.B().paths(u.pos, blocked)
    def go_adjacent(s, u, t, move=None):
        """Walk to a free square next to t (or as near as the move allows). True if next to it at the end."""
        if s.adj(u.pos, t.pos): return True
        move = u.move if move is None else move; dist, prev = s.paths(u); occ = s.occ() - {u.pos}
        spots = [(dist[p], p) for p in dist if dist[p] <= move and p not in occ and s.adj(p, t.pos)]
        if spots: return s.walk(u, min(spots)[1], prev) and s.adj(u.pos, t.pos)
        near = [(cheb(p, t.pos), dist[p], p) for p in dist if dist[p] <= move and p not in occ]
        if near and min(near)[0] < cheb(u.pos, t.pos): s.walk(u, min(near)[2], prev)
        return False
    def get_sight(s, h, f, rng):
        """Step, if needed, to a square that sees f within range, away from foes if possible. True if he can target it."""
        ok = lambda p: cheb(p, f.pos) <= rng and s.B().sees(p, f.pos)
        if ok(h.pos): return True
        dist, prev = s.paths(h); occ = s.occ() - {h.pos}
        spots = [(any(s.adj(p, g.pos) for g in s.foes()), dist[p], p) for p in dist if dist[p] <= h.move and p not in occ and ok(p)]
        if not spots:
            near = [(cheb(p, f.pos), dist[p], p) for p in dist if dist[p] <= h.move and p not in occ]
            if near: s.walk(h, min(near)[2], prev)
            return False
        return s.walk(h, min(spots)[2], prev)
    # ------------------------------------------------------------ foes (lantern.md: nearest hero it can reach, all its attacks)
    def foe_hit(s, f, h, ranged=False):
        adv = 0; s.stats['fatt'] += 1; s.tally[h.name] = s.tally.get(h.name, frozenset()) | {f.num}; wall = 2 if getattr(h, 'sfaith', False) else 0
        hi = s.hero('Hilda')
        if hi and hi is not h and not hi.down and hi.react and s.fl(hi, 'shieldwall') and 'fight:wall' not in s.used and s.adj(hi.pos, h.pos): s.used.add('fight:wall'); hi.react = False; wall += 2; s.count('Hilda: Shield wall')
        if ranged and any(s.adj(f.pos, x.pos) for x in s.up()): adv -= 1      # shooting with a hero beside it, as a hero does with a foe beside him
        if getattr(f, 'pack', False) and any(g is not f and s.awake(g) and s.adj(g.pos, h.pos) for g in s.foes()): adv += 1      # lantern.md, What changes a roll: a Pack hunter, while another foe that is not incapacitated is beside the same hero, has advantage
        if h.dodge: adv -= 1
        if f.held: adv -= 1
        if f.mock: adv -= 1; f.mock = False
        if f.blind: adv -= 1
        if h.invis or s.in_smoke(f.pos, h.pos): adv -= 1
        r = s.d20(adv)
        if r == 1: return
        crit = r == 20; ac = h.ac - h.acdrop + wall + (5 if h.shield else 0) + (s.cover(f.pos, h.pos) if ranged else 0); hit = f.hit + (s.height(f.pos, h.pos) if ranged else 0)
        if not crit and r + hit < ac: return
        if LEVEL >= 3 and not crit and r + hit - 6 < ac and not os.environ.get('NOCUTTING'):      # Cutting words: asked when the 1d6 could turn the hit (lantern.md, Any reaction); his reaction and one Bardic Inspiration
            co = next((x for x in s.up() if x.name == 'Corin' and x.react and cheb(x.pos, f.pos) <= 12), None)
            ks = [k for k in (('bi1', 'bi2', 'bi3', 'bi4') if co and s.fl(co, 'inspiring') else ('bi1', 'bi2', 'bi3')) if k not in s.used] if co else []
            if ks and (h.hp <= 10 or h is co or len(ks) > 1):
                s.used.add(ks[0]); co.react = False; s.count('Corin: Cutting words')
                if r + hit - d(1, 6) < ac: return
        free = h.name == 'Sereth' and s.fl(h, 'warding') and 'warding' not in s.used
        if not crit and h.name == 'Sereth' and not h.shield and h.react and (s.slots['Sereth'] > 0 or free) and r + hit < ac + 5:
            if free: s.used.add('warding')
            else: s.slots['Sereth'] -= 1
            h.shield = True; h.react = False; s.count('Sereth: Shield'); return
        n, sd, fl = f.dmg; dm = d(n * (2 if crit else 1), sd) + fl
        s.hurt_hero(h, dm // 2 if h.resist else dm)      # a potion of resistance halves the foes' weapon damage for the fight (card 26)
    def foe_turn(s, f):
        try: s.foe_turn2(f)
        finally: f.blind = False      # blinded until the end of its next turn
    def foe_turn2(s, f):
        if f.burning: s.hurt_foe(f, d(1, 4), fire=True)
        if f.ensn and f.alive: s.hurt_foe(f, d(1, 6))
        if not f.alive: return
        if getattr(f, 'para', False):      # Hold Person: no turn. Joe, 2 Jan 17:36 (clash 209): no save again; held while Corin concentrates or until it takes damage. OLDHOLD=1: a save each turn
            if os.environ.get('OLDHOLD') and s.fsave(f, DC['Corin']):
                f.para = False
                for x in s.H:
                    if x.conc == ('hold', f.num): x.conc = None
            return
        if f.incap or f.asleep:
            # Sleep as the card has it (kit-10.md S13; corrected 1 Jan): incapacitated for its next turn, and at the END of that turn it saves
            # again or falls asleep. Before this the engine took a second turn off it even when that save passed, which made Sleep too strong.
            if f.incap:
                f.incap = False; f.fresh = False
                if not s.fsave(f, DC['Sereth']):
                    f.asleep = True
                    if s.log is not None: s.log['sleep: fell asleep'] += 1
            return
        snared = getattr(f, 'snared', False)
        if snared and not (f.rng or any(s.adj(f.pos, h.pos) for h in s.up())): f.snared = False; return      # nobody in reach: its action to get out of the snare
        if getattr(f, 'turned', 0): f.turned -= 1; return      # Turn Undead: it loses its next two turns, or until a hero harms it
        wasprone = getattr(f, 'prone', False); f.prone = False; pinned = getattr(f, 'pinned', False) or snared; f.pinned = False      # it stands up for half its move; a pinned foe cannot move this turn
        ts = [h for h in s.up() if not (f.charmed and h.name == 'Corin')]
        if not ts: return
        ts = [h for h in ts if not (h.hidden or h.invis)] or ts      # a foe goes for a hero it can see while there is one
        if any(getattr(h, 'sanct', False) for h in ts):      # Sanctuary: a wisdom save, difficulty 13, to attack that friend at all
            ts = [h for h in ts if not h.sanct or s.fsave(f, 13)]
            if not ts: return
        s.stats['fturn'] += f.att
        if f.rng:      # the maps' nature lines: it shoots the nearest hero it can see, every turn; it only moves to get a shot
            ok = lambda p, h: cheb(p, h.pos) <= f.rng and s.B().sees(p, h.pos)
            # lantern.md, foe natures, Marked Ranged: "With a hero beside it at the start of its turn, it first steps back out of reach (that hero gets a free swing),
            # then shoots. If it cannot step away, it shoots at disadvantage." Found 2 Jan 2027 (20:40): the engine never stepped back; it stood and shot at disadvantage.
            # Recorded: 3.3 hero free swings a fight at the Ridge's first fight with the new heroes (16.8 hit points off the hurlers), 0.0 here.
            # NOSTEPBACK=1 for the old way. Hero level 1 keeps the old way until Joe says (its habits and rating pages were fitted without it); STEPBACKL1=1 turns it on there.
            if (LEVEL >= 2 or os.environ.get('STEPBACKL1')) and not os.environ.get('NOSTEPBACK') and not f.held and not pinned and any(s.adj(f.pos, x.pos) for x in s.up()):
                dist, prev = s.paths(f); occ = s.occ() - {f.pos}; up_ = s.up()
                spots = [(dist[p], p) for p in dist if 0 < dist[p] <= f.move and p not in occ and not any(s.adj(p, x.pos) for x in up_) and any(ok(p, h) for h in ts)]
                if spots: s.walk(f, min(spots)[1], prev)
                if not f.alive: return
            if not any(ok(f.pos, h) for h in ts) and not f.held and not pinned:
                dist, prev = s.paths(f); occ = s.occ() - {f.pos}
                spots = [(dist[p], p) for p in dist if dist[p] <= f.move and p not in occ and any(ok(p, h) for h in ts)]
                if spots: s.walk(f, min(spots)[1], prev)
                else:
                    near = [(min(cheb(p, h.pos) for h in ts), dist[p], p) for p in dist if dist[p] <= f.move and p not in occ]
                    if near: s.walk(f, min(near)[2], prev)
            if not f.alive: return
            for _ in range(f.att):
                see = [h for h in ts if not h.down and ok(f.pos, h)]
                if not see: break
                s.foe_hit(f, min(see, key=lambda h: (cheb(f.pos, h.pos), R.random() if FOE_PICK == 'dice' else h.hp, h.name)), ranged=True)
            return
        if f.held:
            near = [h for h in ts if s.adj(f.pos, h.pos)]
            if not near:                                        # nobody in reach: its action to tear free (strength check, SRD)
                if s.d20() + f.save >= DC['Tamsin']:
                    f.held = False; f.ensn = False
                    for h in s.H:
                        if h.conc == ('ensn', f.num): h.conc = None
                return
            ts = near
        elif f.burning and not any(s.adj(f.pos, h.pos) for h in ts): f.burning = False; return     # puts the fire out when nobody is on it
        dist, _ = s.paths(f)
        def reach(h): return min([dist[p] for p in dist if s.adj(p, h.pos)] or [99])
        t = min(ts, key=lambda h: (0 if s.adj(f.pos, h.pos) else 1, reach(h), R.random() if FOE_PICK == 'dice' else h.hp, h.name))
        if getattr(f, 'taunt', False):      # Taunt: it attacks Hilda on its next turn if it can reach her (clash 189)
            f.taunt = False; hi = s.hero('Hilda')
            if hi in ts and (s.adj(f.pos, hi.pos) or reach(hi) <= (f.move // 2 if wasprone else f.move)): t = hi
             # Lantern rolls a die between equally near heroes (seen in every DICE line, 31 Dec)
        if not s.adj(f.pos, t.pos) and not f.held and not pinned: s.go_adjacent(f, t, f.move // 2 if wasprone else None)
        if not f.alive or not s.adj(f.pos, t.pos): return
        natt = f.att - (1 if f.disarmed else 0); f.disarmed = False      # picking the weapon up costs one attack (lantern.md, Disarm)
        for _ in range(natt):
            if t.down:
                more = [h for h in ts if not h.down and s.adj(f.pos, h.pos)]
                if not more: break
                t = min(more, key=lambda h: R.random() if FOE_PICK == 'dice' else h.hp)
            s.foe_hit(f, t)
    # ------------------------------------------------------------ hero moves
    def count(s, label):
        if s.log is not None: s.log[label] += 1
    def wstats(s, h, kind):
        fl = s.flags.get(h.name, set()); mw = 1 if 'masterwork' in fl else 0
        T = {('Hilda', 'melee'): (5 + mw, 1, 6 if 'axes' in fl else 8, 3), ('Hilda', 'throw'): (5, 1, 6, 3), ('Pip', 'melee'): (3 + mw, 1, 6, 1),
             ('Tamsin', 'bow'): (5 + mw + (2 if LEVEL >= 2 else 0), 1, 8, 3 + ('barbed' in fl)), ('Tamsin', 'melee'): (5 + ('mwblades' in fl), 1, 6, 3), ('Sereth', 'melee'): (4, 1, 4, 2),
             ('Brannoc', 'off'): (4 + mw, 1, 4, 2), ('Hilda', 'longbow'): (3, 1, 8, 1), ('Hilda', 'punch'): (5, 1, 4, 3), ('Pip', 'xbow'): (3, 1, 8, 1), ('Sereth', 'xbow'): (4, 1, 8, 2), ('Corin', 'xbow'): (4, 1, 8, 2),
             ('Brannoc', 'melee'): (4 + mw, 1, 8 if 'rapier' in fl else 6, 2), ('Corin', 'throw'): (4, 1, 4, 2), ('Brannoc', 'bow'): (4, 1, 8 if 'crossbow' in fl else 6, 2), ('Brannoc', 'throw'): (4, 1, 4, 2),
             ('Corin', 'melee'): (4 + mw, 1, 8, 2)}
        w = T.get((h.name, kind)) or T[(h.name, 'melee')]
        if 'plus1' in fl and kind in ('melee', 'bow'):      # rare kit: a plus 1 weapon, the hero's main one. Joe, 2 Jan (clash 211): a weapon holds one step, so plus 1 replaces masterwork's plus 1 to hit. OLDLADDER=1: they add
            had = mw if (h.name, kind) in (('Hilda', 'melee'), ('Pip', 'melee'), ('Tamsin', 'bow'), ('Brannoc', 'melee'), ('Corin', 'melee')) and not os.environ.get('OLDLADDER') else 0
            return (w[0] + 1 - had, w[1], w[2], w[3] + 1)
        return w
    def stopped_action(s, h):
        """What recorded heroes did when a trap stopped their move: a cantrip or a shot, a blow at a foe beside them, else Dodge."""
        F = s.foes()
        if not F: return
        near = [f for f in F if s.adj(h.pos, f.pos)]; t = min(near or F, key=lambda f: (f.hp, f.num))
        if h.name == 'Pip' and s.B().sees(h.pos, t.pos): s.save_spell(h, t, 1, 8, 0, 12)
        elif h.name == 'Corin' and s.B().sees(h.pos, t.pos): (lambda r: r[0] and setattr(t, 'mock', True))(s.save_spell(h, t, 1, 6, 0, 12))
        elif h.name == 'Sereth' and s.B().sees(h.pos, t.pos): (lambda r: r and s.hurt_foe(t, d(r, 10), fire=True))(s.attack(h, t, 5, True))
        elif h.name == 'Tamsin' and 'blades' not in s.flags.get('Tamsin', ()) and s.B().sees(h.pos, t.pos): s.strike(h, t, s.wstats(h, 'bow'), ranged=True)
        elif near: s.strike(h, t, s.wstats(h, 'melee'))
        else: h.dodge = True
    def sneak(s, h, f): return h.name == 'Brannoc' and s.lastadv >= 0 and ('sneak', s.round, s.ti) != getattr(h, 'sneaked', None) and (any(x is not h and s.adj(x.pos, f.pos) for x in s.up()) or f.asleep or f.incap or f.held or f.blind)
    def strike(s, h, f, stats, ranged=False, offhand=False, fire=False):
        b, n, sd, fl = stats; r = s.attack(h, f, b, ranged)
        if not r: return False
        dm = d(n * r, sd) + (0 if offhand else fl)
        if s.fl(h, 'savage') and 'fight:savage' not in s.used and not ranged: s.used.add('fight:savage'); dm = max(dm, d(n * r, sd) + (0 if offhand else fl))
        if f.marked and h.name == 'Tamsin': dm += d(r, 6)
        if s.sneak(h, f): h.sneaked = ('sneak', s.round, s.ti); dm += d(r * (2 if LEVEL >= 3 else 1), 6)
        if h.name == 'Tamsin' and LEVEL >= 3 and f.hp < f.max and getattr(h, 'hunt', None) != (s.round, s.ti) and not os.environ.get('NOHUNTER'): h.hunt = (s.round, s.ti); dm += d(r, 8)      # Hunter
        if getattr(h, 'steady', False):      # Steady aim: 2 more damage if she has not moved this turn
            h.steady = False
            if h.pos == getattr(h, 'tpos', None): dm += 2
        if getattr(h, 'poison', False) and not ranged: h.poison = False; dm += d(r, 6)      # Poisoner: the next hit; a miss leaves it on (clash 190)
        if h.name == 'Pip' and not ranged and s.fl(h, 'blessedstrikes') and 'fight:bstrike' not in s.used: s.used.add('fight:bstrike'); dm += d(r, 8)
        if h.name == 'Hilda' and not ranged and s.fl(h, 'hammerblow') and 'fight:hblow' not in s.used and f.num != 0 and f.hp > dm: s.used.add('fight:hblow'); f.prone = True; s.count('Hilda: Hammer blow')      # never a leader or boss (clash 188)
        if h.name == 'Tamsin' and ranged and s.fl(h, 'pinning') and 'fight:pin' not in s.used and f.hp > dm: s.used.add('fight:pin'); f.pinned = True; s.count('Tamsin: Pinning shot')
        if h.conc == ('ensn', None):                           # Ensnaring Strike rides on her next hit
            if s.d20() + f.save >= DC['Tamsin']: h.conc = None
            else: h.conc = ('ensn', f.num); f.held = True; f.ensn = True
        s.hurt_foe(f, dm, fire=fire)
        if h.name == 'Hilda' and not f.alive and not ranged and s.fl(h, 'cleave') and 'fight:cleave' not in s.used:      # Cleave: once a fight, straight on into another foe next to her
            nx = [g for g in s.foes() if s.adj(h.pos, g.pos)]
            if nx: s.used.add('fight:cleave'); s.count('Hilda: Cleave'); s.strike(h, min(nx, key=lambda g: (g.hp, g.num)), stats)
        return True
    def melee(s, h, f, bonus_action=False, reaction=False, kind='melee'):
        if not reaction and not s.go_adjacent(h, f): return False
        if h.down or not f.alive: return False
        return s.strike(h, f, s.wstats(h, 'off' if bonus_action else kind), offhand=bonus_action)
    def shoot(s, h, f, kind='bow', rng=30):
        if not s.get_sight(h, f, rng) or h.down: return False
        return s.strike(h, f, s.wstats(h, kind), ranged=True)
    def save_spell(s, h, f, n, sd, flat=0, rng=12, half=False, adv=0):
        """A save-or-suffer spell on one foe. Returns (it failed, cast at all)."""
        if not s.get_sight(h, f, rng) or h.down: return False, False
        if s.fsave(f, DC[h.name], adv):
            if half: s.hurt_foe(f, (d(n, sd) + flat) // 2)
            return False, True
        s.hurt_foe(f, d(n, sd) + flat); return True, True
    def sleep_block(s, h):
        """The best 2 by 2 block for Sleep: most awake foes, no heroes, a corner within 12 squares."""
        best = None
        for f in s.foes():
            for dx in (-1, 0):
                for dy in (-1, 0):
                    blk = {(f.pos[0] + dx + i, f.pos[1] + dy + j) for i in (0, 1) for j in (0, 1)}
                    if any(x.pos in blk for x in s.up()): continue
                    if min(cheb(h.pos, q) for q in blk) > 12: continue
                    got = [g for g in s.foes() if g.pos in blk and s.awake(g)]
                    if best is None or len(got) > len(best): best = got
        return best or []
    def flash_point(s, h):
        """Flash powder (card 23): the point within 4 squares that catches most awake foes within 2 squares of it and no hero."""
        best = []
        for q in s.B().sq:
            if cheb(q, h.pos) > 4: continue
            if any(cheb(x.pos, q) <= 2 for x in s.up()): continue
            got = [f for f in s.foes() if s.awake(f) and not f.blind and cheb(f.pos, q) <= 2]
            if len(got) > len(best): best = got
        return best
    def cone(s, h):
        """Burning Hands: the foes in the best 3-square cone from his square (a quarter-plane, cheb 3), and the friends caught in it."""
        best = ([], [])
        for sx, sy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            def inc(p):
                dx, dy = p[0] - h.pos[0], p[1] - h.pos[1]; a, b = (dx * sx + dy * sy), abs(dx * sy) + abs(dy * sx)
                return 1 <= a <= 3 and b <= a - 1 + (a > 1) * 0 and b <= 1
            fs = [f for f in s.foes() if inc(f.pos)]; hs = [x for x in s.up() if x is not h and inc(x.pos)]
            if LEVEL >= 3: hs = []      # Evoker: his friends are safe in his area spells
            if len(fs) - 2 * len(hs) > len(best[0]) - 2 * len(best[1]): best = (fs, hs)
        return best

# ---------------------------------------------------------------- every move a hero holds, as (label, function)
def options(s, h):
    """All full turns open to this hero now: an action, with or without each bonus action that goes with it."""
    F = s.foes(); nm = h.name; fl = s.flags.get(nm, set()); A = []; Bn = [(None, None)]; s.topup(nm)
    hurt = [x for x in s.H if x.down or x.max - x.hp >= 5]
    def tag(f): return 'leader' if f.num == 0 else 'follower'
    def per_foe(label, fn):
        for f in F:
            A.append((f'{nm}: {label}', (lambda f=f: fn(f))))
    if nm == 'Hilda':
        per_foe('axe' if 'axes' in fl else 'hammer', lambda f: (s.melee(h, f), 'axes' in fl and f.alive and s.melee(h, f, True)))
        for f in F:
            if not s.adj(h.pos, f.pos) and cheb(h.pos, f.pos) <= 4 + h.move and ('fight:axe1' not in s.used or 'fight:axe2' not in s.used) and 'axes' not in fl:
                A.append((f'{nm}: thrown handaxe', lambda f=f: (s.used.add('fight:axe2' if 'fight:axe1' in s.used else 'fight:axe1'), s.get_sight(h, f, 4) and s.strike(h, f, s.wstats(h, 'throw'), ranged=True))))
        A.append((f'{nm}: Dodge', lambda: (F and s.go_adjacent(h, min(F, key=lambda f: cheb(h.pos, f.pos))), setattr(h, 'dodge', True))))
        if ('secondwind' not in s.used or ('secondbreath' in fl and 'secondwind2' not in s.used)) and h.max - h.hp >= 4: Bn.append(('Second Wind', lambda: (s.used.add('secondwind2' if 'secondwind' in s.used else 'secondwind'), s.heal(h, d(1, 10) + LEVEL))))
        if LEVEL >= 2 and 'surge' not in s.used:      # Action Surge: once a mission, a second action on her turn
            def surge(f):
                s.used.add('surge'); s.melee(h, f)
                g = f if f.alive else min(s.foes(), key=lambda x: (cheb(h.pos, x.pos), x.hp), default=None)
                if g and not h.down: s.melee(h, g)
            per_foe(('axe' if 'axes' in fl else 'hammer') + ' twice (Action Surge)', surge)
        if 'battlecry' in fl and 'fight:cry' not in s.used and any(x is not h and cheb(x.pos, h.pos) <= 6 for x in s.up()):
            Bn.append(('Battle cry', lambda: (s.used.add('fight:cry'), [setattr(x, 'cry', True) for x in s.up() if x is not h and cheb(x.pos, h.pos) <= 6])))
        if 'taunt' in fl and 'fight:taunt' not in s.used:
            tf = [f for f in F if cheb(f.pos, h.pos) <= 6 and s.awake(f)]
            if tf: Bn.append(('Taunt', lambda f=min(tf, key=lambda f: f.num): (s.used.add('fight:taunt'), setattr(f, 'taunt', True))))
    if nm == 'Pip':
        sym = 'symbol' in fl
        per_foe('Sacred Flame', lambda f: s.save_spell(h, f, 1, 10 if 'radiant' in fl else 8, 1 if sym else 0, 18 if sym else 12))
        if LEVEL >= 2 and 'channel' not in s.used:      # Channel Divinity, once a mission, an action: Divine Spark heals or harms 1d8 plus 3 within 6 squares; Turn Undead
            for x in hurt:
                if cheb(h.pos, x.pos) <= 6: A.append((f'{nm}: Divine Spark to heal', lambda x=x: (s.used.add('channel'), s.heal(x, d(1, 8) + 3))))
            def spark(f):
                if not s.get_sight(h, f, 6) or h.down: return
                s.used.add('channel'); dm = d(1, 8) + 3; s.hurt_foe(f, dm // 2 if s.d20() + f.save >= 13 else dm)
            per_foe('Divine Spark to harm', spark)
            und = [f for f in F if f.undead and cheb(f.pos, h.pos) <= 6]
            if und: A.append((f'{nm}: Turn Undead', lambda: (s.used.add('channel'), [setattr(f, 'turned', 2) for f in und if not s.fsave(f, 13)])))
        if 'shieldfaith' in fl and 'fight:sfaith' not in s.used:
            fr = [x for x in s.up() if x is not h and cheb(x.pos, h.pos) <= 12]
            if fr: Bn.append(('Shield of faith', lambda x=max(fr, key=lambda x: (sum(1 for f in F if s.adj(f.pos, x.pos)), -x.ac, x.name == 'Hilda')): (s.used.add('fight:sfaith'), setattr(x, 'sfaith', True))))
        if 'sanctuary' in fl and 'sanctuary' not in s.used:
            fr = [x for x in s.H if x is not h and not x.out and cheb(x.pos, h.pos) <= 6 and (x.down or x.hp * 3 <= x.max)]
            if fr: Bn.append(('Sanctuary', lambda x=min(fr, key=lambda x: x.hp): (s.used.add('sanctuary'), setattr(x, 'sanct', True))))
        per_foe('mace', lambda f: s.melee(h, f))
        if 'firebolt' in fl: per_foe('Fire Bolt', lambda f: s.get_sight(h, f, 24) and (lambda r: r and s.hurt_foe(f, d(r, 10), fire=True))(s.attack(h, f, 5, True)))
        freeb = 'freebless' in fl and 'freebless' not in s.used
        if (s.slots[nm] or freeb) and not s.bless:
            def bless():
                s.used.add('freebless') if freeb else s.slots.__setitem__(nm, s.slots[nm] - 1)
                s.drop_conc(h); h.conc = ('bless',)
                pick = sorted([x for x in s.up() if cheb(x.pos, h.pos) <= 6], key=lambda x: (x.name in ('Pip', 'Corin'), x.name == 'Pip'))[:3]; s.bless = {x.name for x in pick}
            A.append((f'{nm}: Bless', bless))
        for x in hurt:
            if s.slots[nm]: A.append((f'{nm}: Healing Touch', lambda x=x: s.go_adjacent(h, x) and (s.slots.__setitem__(nm, s.slots[nm] - 1), s.heal(x, d(2, 8) + 3 + s.ld(nm)))))
            if s.slots[nm] and cheb(h.pos, x.pos) <= 12:
                hw = (lambda x=x: (s.slots.__setitem__(nm, s.slots[nm] - 1), s.heal(x, d(2, 4) + 3 + s.ld(nm)))); hw.hname = x.name; Bn.append(('Healing Word', hw))
        if LEVEL >= 3 and F:      # Spiritual Weapon (S17): a bonus action and a level 2 slot, concentration; it strikes when cast and again each turn for a bonus action
            def swhit():
                c = [f for f in s.foes() if cheb(h.pos, f.pos) <= 16]
                if not c or h.down: return
                f = min(c, key=lambda f: (f.hp, f.num)); r = s.attack(h, f, 5)
                if r: s.hurt_foe(f, d(r, 8) + 3)
            if h.conc == ('sw',): Bn.append(('Spiritual Weapon strikes', swhit))
            elif s.has2(nm): Bn.append(('Spiritual Weapon', lambda: (s.use2(nm), s.drop_conc(h), setattr(h, 'conc', ('sw',)), swhit())))
        A.append((f'{nm}: Dodge', lambda: setattr(h, 'dodge', True)))
    if nm == 'Tamsin':
        if 'blades' in fl: per_foe('twin blades', lambda f: (s.melee(h, f), f.alive and not h.down and h.bonus_free and s.melee(h, f, True)))
        else: per_foe('longbow', lambda f: s.shoot(h, f))
        FE = ('fe1', 'fe2', 'fe3') if 'markmaster' in fl else ('fe1', 'fe2')
        free = sum(1 for k in FE if k not in s.used)
        for f in F:
            if not f.marked and (free or s.slots[nm] or h.conc == ('mark', None)):
                def mark(f=f):
                    if h.conc == ('mark', None): pass
                    elif any(k not in s.used for k in FE): s.used.add([k for k in FE if k not in s.used][0])
                    else: s.slots[nm] -= 1
                    s.drop_conc(h); h.conc = ('mark', f.num); f.marked = True
                mark.tnum = f.num; Bn.append(("Hunter's Mark", mark))
        if 'steadyaim' in fl and 'blades' not in fl: Bn.append(('Steady aim', lambda: setattr(h, 'steady', True)))
        if s.berries:      # Goodberry: a bonus action, 1d4 plus 1, herself or a friend beside her
            if h.max - h.hp >= 4: Bn.append(('goodberry', lambda: (setattr(s, 'berries', s.berries - 1), s.heal(h, d(1, 4) + 1))))
            for x in s.H:
                if x is not h and not x.out and s.adj(h.pos, x.pos) and (x.down or x.max - x.hp >= 5): Bn.append(('goodberry to a friend', lambda x=x: (setattr(s, 'berries', s.berries - 1), s.heal(x, d(1, 4) + 1))))
        if LEVEL >= 3 and s.slots[nm]:      # Healing Touch (S8), hers from hero level 3: 2d8 plus her spell modifier, a friend she can touch
            for x in hurt:
                if x.down: A.append((f'{nm}: Healing Touch', lambda x=x: s.go_adjacent(h, x) and (s.slots.__setitem__(nm, s.slots[nm] - 1), s.heal(x, d(2, 8) + DC[nm] - 10))))
        if s.slots[nm] and (h.conc is None or h.conc[0] != 'ensn'):
            Bn.append(('Ensnaring Strike', lambda: (s.slots.__setitem__(nm, s.slots[nm] - 1), s.drop_conc(h), setattr(h, 'conc', ('ensn', None)))))
    if nm == 'Sereth':
        w = (1 if 'wand' in fl else 0) + (2 if 'empowered' in fl else 0)
        def bolt(f):      # Empowered fire: 2 more; Potent cantrip: a miss still does half
            if not s.get_sight(h, f, 24): return
            r = s.attack(h, f, 5, True)
            if r: s.hurt_foe(f, d(r, 10) + w, fire=True)
            elif 'potent' in fl: s.hurt_foe(f, (d(1, 10) + w) // 2, fire=True)
        if 'empowered' in fl or 'potent' in fl: per_foe('Fire Bolt', bolt)
        else: per_foe('Fire Bolt', lambda f: s.get_sight(h, f, 24) and (lambda r: r and s.hurt_foe(f, d(r, 10) + w, fire=True))(s.attack(h, f, 5, True)))
        if 'blink' in fl and 'blink' not in s.used and any(s.adj(h.pos, f.pos) for f in F): Bn.append(('Blink step', lambda: (s.used.add('blink'), s.slip(h))))
        if s.has2(nm) and any(s.adj(h.pos, f.pos) for f in F): Bn.append(('Misty Step', lambda: (s.use2(nm), s.slip(h))))      # S15: a bonus action, no free swing on a teleport
        if s.has2(nm):      # Scorching Ray (S16): three rays, a spell attack each, 2d6 fire
            def rays(f):
                if not s.get_sight(h, f, 24): return
                s.use2(nm)
                for _ in range(3):
                    t = f if f.alive else min([g for g in s.foes() if s.B().sees(h.pos, g.pos)], key=lambda g: (g.hp, g.num), default=None)
                    if t is None: break
                    r = s.attack(h, t, 5, True)
                    if r: s.hurt_foe(t, d(2 * r, 6), fire=True)
            per_foe('Scorching Ray', rays)
        if LEVEL >= 3 and 's2scroll' in s.kit.get(nm, ()):      # a level 2 spell scroll (campaign.md, Fine kit; Joe, 2 Jan: one of his own level 2 cards): Scorching Ray once, no slot
            def sray(f):
                if not s.get_sight(h, f, 24): return
                s.spend(h, 's2scroll')
                for _ in range(3):
                    t = f if f.alive else min([g for g in s.foes() if s.B().sees(h.pos, g.pos)], key=lambda g: (g.hp, g.num), default=None)
                    if t is None: break
                    r = s.attack(h, t, 5, True)
                    if r: s.hurt_foe(t, d(2 * r, 6), fire=True)
            per_foe('scroll of Scorching Ray', sray)
        if s.wand: per_foe('wand of magic missiles', lambda f: s.get_sight(h, f, 24) and (setattr(s, 'wand', s.wand - 1), [s.hurt_foe(g, d(1, 4) + 1) for g in ([f] * 3 if f.hp > 7 or len(s.foes()) == 1 else [f, f] + [x for x in s.foes() if x is not f][:1])]))
        if s.slots[nm]:
            per_foe('Magic Missile', lambda f: s.get_sight(h, f, 24) and (s.slots.__setitem__(nm, s.slots[nm] - 1), [s.hurt_foe(g, d(1, 4) + 1) for g in ([f] * 3 if f.hp > 7 or len(s.foes()) == 1 else [f, f] + [x for x in s.foes() if x is not f][:1])]))
            if s.sleep_block(h):
                def sleep():
                    got = s.sleep_block(h); s.slots[nm] -= 1; s.drop_conc(h); h.conc = ('sleep',)
                    if s.log is not None: s.log['sleep: casts counted'] += 1; s.log['sleep: foes in the block'] += len(got)
                    for g in got:
                        if not s.fsave(g, DC[nm]):
                            g.incap = True; g.fresh = True
                            if s.log is not None: s.log['sleep: failed the first save'] += 1
                A.append((f'{nm}: Sleep', sleep))
            if 'burn' in fl and s.cone(h)[0]:
                def burn():
                    fs, hs = s.cone(h); s.slots[nm] -= 1
                    for g in fs: dm = d(3, 6); s.hurt_foe(g, dm // 2 if s.fsave(g, DC[nm]) else dm, fire=True)
                    for x in ([] if LEVEL >= 3 else hs): dm = d(3, 6); s.hurt_hero(x, dm // 2 if s.hsave(x, 'dex', DC[nm]) else dm)
                A.append((f'{nm}: Burning Hands', burn))
        A.append((f'{nm}: Dodge', lambda: setattr(h, 'dodge', True)))
    if nm == 'Brannoc':
        if 'bow' in fl or 'crossbow' in fl: per_foe('light crossbow' if 'crossbow' in fl else 'shortbow', lambda f: s.shoot(h, f, 'bow', 16))
        else:
            per_foe('shortsword and dagger', lambda f: (s.melee(h, f), 'rapier' not in fl and f.alive and not h.down and s.melee(h, f, True)))      # flag rapier: a found rapier in the main hand (1d8, not Light, so no off-hand strike), as the recorded new-heroes Brannoc carried
            if H3('brandrink') and (h.hp * 2 <= h.max or any(x.down and not x.out and s.adj(h.pos, x.pos) for x in s.H)) and any(k_ in s.kit.get(nm, ()) for k_ in ('potion', 'greater')):
                per_foe('one blade', lambda f: s.melee(h, f))      # H3: the main-hand blow alone, which leaves the bonus action for a potion (the off-hand blow is the bonus action)
            for f in F:      # the shortbow he carries in the blades loadout (card 4): recorded Brannocs shot it on 8 of 14 road turns after round 1. Stowing and drawing is let pass, as Lantern let it
                if not s.adj(h.pos, f.pos): A.append((f'{nm}: shortbow', lambda f=f: s.shoot(h, f, 'bow', 16)))
            if 'fight:dagger' not in s.used:
                for f in F:
                    if not s.adj(h.pos, f.pos): A.append((f'{nm}: thrown dagger', lambda f=f: (s.used.add('fight:dagger'), s.get_sight(h, f, 6 if 'knifethrower' in fl else 4) and s.strike(h, f, s.wstats(h, 'throw'), ranged=True))))
        if 'dirtytrick' in fl and 'fight:dirty' not in s.used:
            for f in F:
                if s.adj(h.pos, f.pos) and s.awake(f): A.append((f'{nm}: Dirty trick', lambda f=f: (s.used.add('fight:dirty'), s.d20() + f.save < 12 and setattr(f, 'blind', True))))
        if 'vanish' in fl and 'fight:vanish' not in s.used and not h.hidden: Bn.append(('Vanish', lambda: (s.used.add('fight:vanish'), setattr(h, 'hidden', True))))
        if 'poisoner' in fl and 'poisoner' not in s.used: Bn.append(('Poisoner', lambda: (s.used.add('poisoner'), setattr(h, 'poison', True))))
        if LEVEL >= 2:      # Cunning Action: a bonus action to hide (on a square that hides, Stealth 12) or to slip away after the blow
            if not h.hidden and h.pos in getattr(s, 'hide_sq', ()) and not any(s.adj(h.pos, f.pos) for f in F): Bn.append(('quick hide', lambda: setattr(h, 'hidden', s.d20() + STEALTH[nm] >= 12)))
            Bn.append(('quick disengage', lambda: setattr(h, 'slipafter', True)))
        A.append((f'{nm}: Dodge', lambda: setattr(h, 'dodge', True)))
    if nm == 'Corin':
        lute = 1 if 'lute' in fl else 0
        per_foe('Vicious Mockery', lambda f: (lambda r: r[0] and setattr(f, 'mock', True))(s.save_spell(h, f, 2 if 'mockingwit' in fl else 1, 6, lute, 12)))
        if LEVEL >= 2 and s.slots[nm] and F and not any(f.glow for f in F):      # Faerie Fire: a 4-square block, dexterity save or attacks against it have advantage; concentration
            blks = [frozenset((f.pos[0] + dx + i, f.pos[1] + dy + j) for i in (0, 1) for j in (0, 1)) for f in F for dx in (-1, 0) for dy in (-1, 0)]
            blk = max(blks, key=lambda b: (sum(1 for f in F if f.pos in b), sorted(b)))
            if any(cheb(h.pos, q) <= 12 for q in blk):
                A.append((f'{nm}: Faerie Fire', lambda: (s.slots.__setitem__(nm, s.slots[nm] - 1), s.drop_conc(h), setattr(h, 'conc', ('ff',)), [setattr(f, 'glow', True) for f in F if f.pos in blk and not s.fsave(f, DC[nm])])))
        per_foe('rapier', lambda f: s.melee(h, f))
        if 'fight:cdagger' not in s.used:      # his off-hand dagger, thrown (13 recorded uses)
            for f in F:
                if not s.adj(h.pos, f.pos): A.append((f'{nm}: thrown dagger', lambda f=f: (s.used.add('fight:cdagger'), s.get_sight(h, f, 4) and s.strike(h, f, s.wstats(h, 'throw'), ranged=True))))
        if s.slots[nm]:
            def whisper(f):
                failed, cast = s.save_spell(h, f, 3, 6, 0, 12, half=True)
                if cast: s.slots[nm] -= 1
                if failed and f.alive and f.react and not f.held:      # it runs at once, with its reaction; heroes it leaves get a free swing
                    f.react = False; dist, prev = s.paths(f); occ = s.occ() - {f.pos}
                    far = [(-cheb(p, h.pos), dist[p], p) for p in dist if dist[p] <= f.move and p not in occ]
                    if far and -min(far)[0] > cheb(f.pos, h.pos): s.walk(f, min(far)[2], prev)
            per_foe('Dissonant Whispers', whisper)
            # Charm Person: not a fight spell (Joe, 31 Dec, clash 173): no option here
        if 'holdperson' in fl and s.has2(nm):      # Hold Person (S51): wisdom save or paralysed, saving again at the end of each of its turns; concentration. Leaders: Joe's ruling awaited
            def hold(f):
                if not s.get_sight(h, f, 12): return
                if len(s.F) == 1 and not os.environ.get('OLDHOLD'): return      # never a boss (a fight of one creature)
                s.use2(nm); s.drop_conc(h)
                mod = 0 if os.environ.get('OLDHOLD') else 4 if f.num == 0 else -2      # a wisdom save: a follower at minus 2, a leader at plus 4 (about 65% and 35% held)
                if s.d20() + f.save + mod < DC[nm]: f.para = True; h.conc = ('hold', f.num)
            per_foe('Hold Person', hold)
        for x in hurt:
            if s.slots[nm] and cheb(h.pos, x.pos) <= 12:
                hw = (lambda x=x: (s.slots.__setitem__(nm, s.slots[nm] - 1), s.heal(x, d(2, 4) + 3))); hw.hname = x.name; Bn.append(('Healing Word', hw))
        insp = [k for k in (('bi1', 'bi2', 'bi3', 'bi4') if 'inspiring' in fl else ('bi1', 'bi2', 'bi3')) if k not in s.used]
        if insp:
            for x in s.up():
                if x is not h and not x.insp and x.name in ('Hilda', 'Tamsin', 'Brannoc', 'Sereth') and cheb(h.pos, x.pos) <= 12:
                    Bn.append(('Bardic Inspiration', lambda x=x, k=insp[0]: (s.used.add(k), setattr(x, 'insp', True))))
        A.append((f'{nm}: Dodge', lambda: setattr(h, 'dodge', True)))
    # ---- upgrades, picks and rules every hero can use (added 1 Jan: dev/sim/L1-COVERAGE.md)
    adjf = [f for f in F if s.adj(h.pos, f.pos)]
    if 'xbow' in fl and nm in ('Pip', 'Sereth', 'Corin'):      # light crossbow upgrade: two hands, so Pip's shield is down until his next turn
        per_foe('light crossbow', lambda f: (setattr(h, 'acdrop', 2 if nm == 'Pip' else 0), s.shoot(h, f, 'xbow', 16)))
    if nm == 'Hilda' and 'longbow' in fl and 'axes' not in fl:
        per_foe('longbow', lambda f: (setattr(h, 'acdrop', 2), s.shoot(h, f, 'longbow', 30)))
    if nm == 'Hilda' and 'balanced' in fl and 'axes' not in fl:      # balanced axes: throw 6 squares
        for f in F:
            if not s.adj(h.pos, f.pos) and 4 + h.move < cheb(h.pos, f.pos) <= 6 + h.move and ('fight:axe1' not in s.used or 'fight:axe2' not in s.used):
                A.append((f'{nm}: thrown handaxe', lambda f=f: (s.used.add('fight:axe2' if 'fight:axe1' in s.used else 'fight:axe1'), s.get_sight(h, f, 6) and s.strike(h, f, s.wstats(h, 'throw'), ranged=True))))
    if nm == 'Hilda' and 'bash' in fl and 'axes' not in fl and 'fight:bash' not in s.used:
        per_foe('hammer and Shield bash', lambda f: s.melee(h, f) and (s.used.add('fight:bash'), s.push(f, h)))
    if nm == 'Hilda' and 'brawler' in fl:
        per_foe('punch and shove', lambda f: s.melee(h, f, kind='punch') and s.push(f, h))
    if nm == 'Sereth':
        for f in adjf: A.append((f'{nm}: dagger', lambda f=f: s.melee(h, f)))
    if 'healer' in fl:      # Healer: the action, with the kit, once per friend per mission, 1d6 plus 4
        for x in s.H:
            if x is not h and not x.out and (x.down or x.max - x.hp >= 5) and 'healer:' + nm + x.name not in s.used:
                A.append((f'{nm}: Healer', lambda x=x: s.go_adjacent(h, x) and (s.used.add('healer:' + nm + x.name), s.heal(x, d(1, 6) + 4))))
    if adjf:
        pr = dict(Brannoc=0, Hilda=1, Tamsin=2, Corin=3, Pip=4, Sereth=5)
        fr = sorted([x for x in s.up() if x is not h and not x.helped], key=lambda x: pr[x.name])
        if fr: A.append((f'{nm}: Help', lambda x=fr[0]: setattr(x, 'helped', True)))      # lantern.md: a friend's next attack has advantage
        A.append((f'{nm}: Disengage', lambda: s.slip(h)))
        for f in adjf:
            if f.att >= 1 and not f.disarmed and s.awake(f):
                def disarm(f=f):      # lantern.md, Disarm: the target's check first, then the attack roll must beat it; no damage; picking up costs a foe one attack
                    if s.d20() + s.wstats(h, 'melee')[0] > s.d20() + f.save: f.disarmed = True
                A.append((f'{nm}: Disarm', disarm))
    if not (h.hidden or h.invis) and (h.pos in getattr(s, 'hide_sq', ()) or (s.smoke and h.pos in s.smoke[0])) and not adjf:      # lantern.md, Hiding: an action at hero level 1, Stealth 12, only on a square that hides
        A.append((f'{nm}: Hide', lambda: setattr(h, 'hidden', s.d20() + STEALTH[nm] >= 12)))
    if 'rally' in fl and 'fight:rally' not in s.used:      # Rally (Hilda, Corin): once a fight, a bonus action, a friend within 6 squares gains 1d4 plus 1 temporary hit points
        for x in s.up():
            if x.max - x.hp >= 1 and cheb(h.pos, x.pos) <= 6: Bn.append(('Rally', lambda x=x: (s.used.add('fight:rally'), setattr(x, 'temp', max(x.temp, d(1, 4) + 1)))))
    kit = s.kit[nm]
    for kind, dice in (('potion', (2, 4, 2)), ('greater', (4, 4, 4))):
        if kind in kit:
            lab = 'healing potion' if kind == 'potion' else 'greater healing potion'
            if h.max - h.hp >= 5: Bn.append((lab, lambda kind=kind, dice=dice: (s.spend(h, kind), s.heal(h, d(dice[0], dice[1]) + dice[2]))))
            for x in s.H:      # to a friend beside you, even one who is down (lantern.md, Turns)
                if x is not h and not x.out and s.adj(h.pos, x.pos) and (x.down or x.max - x.hp >= 6):
                    Bn.append((lab + ' to a friend', lambda x=x, kind=kind, dice=dice: (s.spend(h, kind), s.heal(x, d(dice[0], dice[1]) + dice[2]))))
    if 'heroism' in kit: Bn.append(('potion of heroism', lambda: (s.spend(h, 'heroism'), setattr(h, 'temp', max(h.temp, 10)), setattr(h, 'heroic', True))))
    if 'resist' in kit: Bn.append(('potion of resistance', lambda: (s.spend(h, 'resist'), setattr(h, 'resist', True))))
    if 'breath' in kit or s.breath.get(nm, 0) > 0:      # card 30: three times, a bonus action, a target within 6 squares, dexterity save 13, 4d6 fire, half on a pass
        near = [f for f in F if cheb(h.pos, f.pos) <= 6 and s.B().sees(h.pos, f.pos)]
        if near:
            def breathe(f=max(near, key=lambda f: f.hp)):
                if 'breath' in s.kit[nm]: s.spend(h, 'breath'); s.breath[nm] = 3
                s.breath[nm] -= 1; dm = d(4, 6); s.hurt_foe(f, dm // 2 if s.fsave(f, 13) else dm, fire=True)
            Bn.append(('fire breath', breathe))
    if 'caltrops' in kit and F:
        occ = s.occ(); sq = [q for q in s.B().sq if cheb(q, h.pos) == 1 and q not in occ and q not in s.caltrops and s.B().step_ok(h.pos, q)]
        if sq:
            nf = min(F, key=lambda f: cheb(f.pos, h.pos))
            A.append((f'{nm}: caltrops', lambda q=min(sq, key=lambda q: (cheb(q, nf.pos), q)): (s.spend(h, 'caltrops'), s.caltrops.add(q))))
    if 'smoke' in kit and F and not s.smoke:
        blks = [frozenset((h.pos[0] + dx + i, h.pos[1] + dy + j) for i in (0, 1) for j in (0, 1)) for dx in (-1, 0) for dy in (-1, 0)]
        blk = max(blks, key=lambda b: sum(1 for x in s.up() if x.pos in b) - sum(1 for f in F if f.pos in b))
        A.append((f'{nm}: smoke pellet', lambda: (s.spend(h, 'smoke'), setattr(s, 'smoke', (blk, nm, False)))))
    if 'invis' in kit and (nm == 'Sereth' or 'scrollreader' in fl):      # card 31: unseen until he attacks or casts; concentration
        A.append((f'{nm}: scroll of Invisibility', lambda: (s.spend(h, 'invis'), s.drop_conc(h), setattr(h, 'conc', ('invis',)), setattr(h, 'invis', True))))
    if 'mmscroll' in kit:      # Scroll of Magic Missile (a blank card in the 29 Dec campaign): an action, once, three darts of 1d4 plus 1, range 24; Sereth or a Scroll reader
        per_foe('scroll of Magic Missile', lambda f: s.get_sight(h, f, 24) and (s.spend(h, 'mmscroll'), [s.hurt_foe(g, d(1, 4) + 1) for g in ([f] * 3 if f.hp > 7 or len(s.foes()) == 1 else [f, f] + [x for x in s.foes() if x is not f][:1])]))
    if 'bhscroll' in kit and s.cone(h)[0]:      # Scroll of Burning Hands: an action, once, the cone, dexterity save 13, 3d6 fire, half on a pass
        def bhs():
            fs, hs = s.cone(h); s.spend(h, 'bhscroll')
            for g in fs: dm = d(3, 6); s.hurt_foe(g, dm // 2 if s.fsave(g, 13) else dm, fire=True)
            for x in hs: dm = d(3, 6); s.hurt_hero(x, dm // 2 if s.hsave(x, 'dex', 13) else dm)
        A.append((f'{nm}: scroll of Burning Hands', bhs))
    if 'revival' in kit:
        for x in s.H:
            if x.out: A.append((f'{nm}: Scroll of Revival', lambda x=x: s.go_adjacent(h, x) and (s.spend(h, 'revival'), setattr(x, 'out', False), setattr(x, 'down', False), setattr(x, 'hp', 1), setattr(x, 'fails', 0))))
    if 'holy' in kit:
        for f in F:
            if f.undead: A.append((f'{nm}: holy water', lambda f=f: s.get_sight(h, f, 4) and (s.spend(h, 'holy'), (lambda r: r and s.hurt_foe(f, d(2 * r, 6)))(s.attack(h, f, DEXHIT[nm], True)))))
    if 'flash' in kit and len(s.flash_point(h)) >= 1:
        def flash():
            got = s.flash_point(h); s.spend(h, 'flash')
            for f in got:
                if s.d20() + f.save < 12: f.blind = True
        A.append((f'{nm}: flash powder', flash))
    for card, lab in (('fire', "alchemist's fire"), ('oil', 'flask of oil')):
        if card in kit:
            for f in F:
                def throw(f=f, card=card):
                    if not s.get_sight(h, f, 4) or h.down: return
                    s.spend(h, card); r = s.attack(h, f, DEXHIT[nm], True)
                    if not r: return
                    if card == 'fire': s.hurt_foe(f, d(r, 4), fire=True); f.burning = f.alive
                    else: f.oiled = True
                A.append((f'{nm}: {lab}', throw))
    def box_open():      # a free objective square he can get to with his move and a Dash; blocked, he fights the foe in the way (mapsim, 27 Dec)
        occ = s.occ() - {h.pos}; dist, _ = s.paths(h)
        return h.pos in s.box['squares'] or any(q not in occ and dist.get(q, 99) <= 2 * h.move for q in s.box['squares'])
    if s.box and s.receipt is False and box_open():
        def grab():
            occ = s.occ() - {h.pos}; dist, prev = s.paths(h); sq = [q for q in s.box['squares'] if q not in occ and q in dist]
            if h.pos in s.box['squares']: s.receipt = True; return
            if not sq: return
            q = min(sq, key=lambda q: dist[q])
            if dist[q] <= h.move:
                if s.walk(h, q, prev) and not h.down: s.receipt = True       # the move, then the action
                elif not h.down: s.stopped_action(h)                         # stopped by a trap: the action is still his
            else:                                                            # too far: the move and a Dash towards it
                near = [(dist[q2] if False else abs(dist[p] - 0), p) for p in dist for q2 in (q,) if dist[p] <= 2 * h.move and p not in occ]
                best = min([p for _, p in near], key=lambda p: (cheb(p, q), dist[p]), default=None)
                if best is not None and cheb(best, q) < cheb(h.pos, q): s.walk(h, best, prev)
        A.append((f'{nm}: go for the receipt', grab))
    if LEVEL >= 3 and nm == 'Brannoc' and not os.environ.get('NOTHIEF'):      # Thief's quick use (Joe, 2 Jan, clash 208): a one-use card that neither attacks nor does damage, as a bonus action
        for al, af in list(A):
            if any(k in al for k in (': caltrops', ': smoke pellet', ': flash powder')): Bn.append((al.split(': ', 1)[1] + ' (quick use)', af))
    out = []
    for al, af in A:
        for bl, bf in Bn:
            if bl and bl.endswith(' (quick use)') and bl[:-12] in al: continue      # the same card cannot be both the action and the bonus action
            slot_action = any(k in al for k in ('Bless', 'Healing Touch', 'Magic Missile', 'Sleep', 'Burning Hands', 'Dissonant')) or (': Scorching Ray' in al or ': Hold Person' in al or ': Faerie Fire' in al)
            if bl in ('Spiritual Weapon', 'Misty Step') and slot_action: continue      # one slot spell a turn (lantern.md, Spell slots; clash 206): casting either is a slot spell; the weapon's later strikes are not
            if bl in ('Healing Word', 'Ensnaring Strike') and slot_action: continue          # one slot spell a turn (SRD 5.2)
            if bl == "Hunter's Mark" and slot_action: continue
            if bl and not (bl == 'Vanish' and LEVEL >= 2 and not os.environ.get('NOFREEVANISH')) and ('twin blades' in al or 'shortsword and dagger' in al or ('axe' in al and 'axes' in fl)): continue   # the off-hand strike is the bonus action. 2 Jan: Vanish is free on its card, not a bonus action, so it goes with both blades (29 second fights: Vanish 0.83 a fight at the table, 0.40 here); NOFREEVANISH=1 the old way
            out.append(((al,) + ((f'{nm}: {bl}',) if bl else ()), af, bf))
    return out
def do(s, h, opt):
    labels, af, bf = opt; h.bonus_free = bf is None; was = h.invis or h.hidden
    if bf: bf()
    if not h.down: af()
    if getattr(h, 'slipafter', False):
        h.slipafter = False
        if not h.down and any(s.adj(h.pos, f.pos) for f in s.foes()): s.slip(h)
    if getattr(h, 'sanct', False) and not any(w in labels[0] for w in ('Dodge', 'Disengage', 'Help', 'Hide')): h.sanct = False
    if was and not any(w in labels[0] for w in ('Dodge', 'Disengage', 'Help', 'Hide', 'caltrops', 'smoke', 'Healer')): h.invis = False; h.hidden = False      # attacking or casting gives him away
    for l in labels: s.count(l)

# ---------------------------------------------------------------- the two players
def table(s, h):
    o = table_pick(s, h)
    if o: do(s, h, o)
def H3(name):
    """Habits fitted on 2 Jan 2027 (evening) to all 63 recorded hero level 2 fights, walked turn by turn (dev/sim/RULEWALK-FINDINGS.md, "All moves").
    H3OFF=all turns them all off; H3OFF=rapier,vanish turns those off. Names: bash bless sereth branblade vanish brandrink disengage corin rally berry."""
    v = os.environ.get('H3OFF', '')
    return LEVEL >= 2 and v != 'all' and name not in v.split(',')
def TARGET_MODE(): return os.environ.get('TARGET') or 'reach'      # from 22:00 on 1 Jan the default at every hero level (Joe's yes); TARGET=weakest is the old way
def PAIR_MODE(): return os.environ.get('PAIR') != 'old'
NEARP_DEFAULT = 0.0
LEAD_DEFAULT = '1'
def table_pick(s, h, O=None):
    """Table play: one sensible habit per hero, partly fitted to the recorded Dragon fights (1 Jan). Returns the option, or None."""
    O = options(s, h) if O is None else O; F = s.foes()
    if not O: return None
    def has(o, *ws): return all(any(w in l for l in o[0]) for w in ws)
    def pick(*ws):
        c = [o for o in O if has(o, *ws)]; return c[0] if c else None
    # Leader first (the earlier engine's habit of 26 Dec, inventory piece 29, not carried into this engine until 2 Jan): sleepers last, then the leader, then the weakest.
    # LEADFIRST=0 gives the weakest-first pick this engine had.
    LEAD = LEVEL >= 2 and os.environ.get('LEADFIRST', LEAD_DEFAULT) not in ('0', '', 0)
    lk = (lambda f: 0 if f.num == 0 else 1) if LEAD else (lambda f: 0)
    tgt = min(F, key=lambda f: (f.asleep or f.incap, f.hp <= 0, lk(f), 0 if f.marked else 1, f.hp, f.num))
    # 2 Jan (habit walk): real shooters and casters pick the nearest foe more often than the weakest. NEARP: the chance the pick is the nearest (ties to the weakest).
    NEARP = float(os.environ.get('NEARP', NEARP_DEFAULT if LEVEL >= 2 else 0))
    if NEARP and R.random() < NEARP: tgt = min(F, key=lambda f: (f.asleep or f.incap, 0 if f.marked else 1, cheb(h.pos, f.pos), f.hp, f.num))
    ti = [i for i, f in enumerate(F) if f is tgt][0]
    # Who a hand-to-hand hero goes for (found 1 Jan on the twelve recorded hero level 2 Mine fights): the engine sent him at the weakest foe on the board, so with
    # six foes round a pit he walked off from the foe beside him, took its free swing and often arrived nowhere: about half of Hilda's and two thirds of Brannoc's
    # blade turns made no attack. Real players hit a foe beside them, else one they can reach this turn. TARGET=weakest gives the old way (the default at hero level 1,
    # where the 33 recorded fights were fitted with it); TARGET=reach is the default from hero level 2.
    tim = ti
    if TARGET_MODE() == 'reach':
        adjs = [f for f in F if s.adj(h.pos, f.pos)]
        if adjs: tm = min(adjs, key=lambda f: (f.asleep or f.incap, lk(f), 0 if f.marked else 1, f.hp, f.num))
        else:
            dist, _ = s.paths(h); occ = s.occ() - {h.pos}
            can = [f for f in F if any(dist.get(p, 99) <= h.move and p not in occ and s.adj(p, f.pos) for p in dist)]
            tm = min(can, key=lambda f: (f.asleep or f.incap, lk(f), f.hp, f.num)) if can else min(F, key=lambda f: (cheb(h.pos, f.pos), f.hp, f.num))
        tim = [i for i, f in enumerate(F) if f is tm][0]
    def at(word, bonus=None, melee=False):      # the option with this action on the chosen target (per_foe adds options in foe order)
        c = [o for o in O if word in o[0][0] and ((bonus is None and len(o[0]) == 1) or (bonus and len(o[0]) == 2 and bonus in o[0][1]))]
        n = len(F); k = tim if melee else ti
        if bonus and c and PAIR_MODE():
            # Found 1 Jan: with a bonus action that has its own target (Hunter's Mark on a foe, Healing Word on a friend) the old index took the first foe's
            # attack with the k-th bonus, so Tamsin marked one foe and shot another, and the heal went to whoever came first. Now: this foe's attack, the mark on
            # the same foe, the heal on the friend worst off. PAIR=old gives the old way.
            acts = []
            for o in c:
                if o[1] not in acts: acts.append(o[1])
            if len(acts) == n:
                mine = [o for o in c if o[1] is acts[k]]; want = F[k].num
                same = [o for o in mine if getattr(o[2], 'tnum', None) == want]
                if same: return same[0]
                heal = [o for o in mine if getattr(o[2], 'hname', None)]
                if heal: return min(heal, key=lambda o: (lambda x: (not x.down, x.hp / x.max))(s.hero(o[2].hname)))
                if any(getattr(o[2], 'tnum', None) is not None for o in mine): return None      # a mark on offer, but not for this foe
                return mine[0] if mine else None
        return c[k] if len(c) >= n and len(c) % n == 0 else (c[0] if c else None)
    nm = h.name; down = any((x.down and not x.out) or (not x.down and x.hp * 5 <= x.max * 2) for x in s.H); o = None
    if s.box and s.receipt is False and not os.environ.get('NORUN'):
        q0 = s.box['squares'][0]
        # Table habit, from the 8 recorded vault fights with a runner (1 Jan): in round 1 a hero other than Hilda sets off (Brannoc 5 times,
        # Pip, Corin), is stopped by the tripwire, and the receipt is taken in round 2 by whoever is nearest then, Hilda included.
        fit = [x for x in s.up() if x.hp * 2 >= x.max and (s.round > 1 or x.name != 'Hilda')]
        pref = dict(Brannoc=0, Corin=1, Pip=2, Tamsin=3, Sereth=4, Hilda=5)
        key = (lambda x: (pref[x.name],)) if s.round == 1 else (lambda x: (cheb(x.pos, q0), x.name))
        if fit and min(fit, key=key) is h and pick('go for the receipt'): return pick('go for the receipt')      # heal a friend who is down or at two fifths or less (new-heroes game, 30 Dec: both healers did)
    # One-use cards are not a table habit: one recorded use (flash powder, the new-heroes road fight) is too little to fit one, and as a fixed
    # round 1 habit it made table play worse (falls 1.98 to 2.29). Best play chooses them.
    # Habits fitted to the 33 recorded natural-play hero level 1 fights (dev/tests/l1-records, replay_best.py, 1 Jan). HABIT=old gives the 31 Dec habits.
    fit = os.environ.get('HABIT') != 'old'; rr = R.random()
    if nm == 'Hilda':
        o = at('a', 'Second Wind', melee=True) if h.hp * 2 <= h.max else None
        if not o and fit and LEVEL < 2 and rr < 0.38: o = pick('Dodge')      # (hero level 2: 0 Dodges in 7 recorded fights)  recorded Hildas Dodge on 28 of 91 turns with no Second Wind: she walks up and holds the line
        o = o or at('hammer', melee=True) or at('axe', melee=True)
    elif nm == 'Pip':
        if down: o = at('Sacred Flame', 'Healing Word')
        # 2 Jan (29 recorded second fights): Pip spends Divine Spark on a foe 0.24 times a fight with the old heroes and 0.58 with the new, mostly in rounds 1 and 2,
        # when nobody needs healing yet; this habit only ever healed with it. SPARKP is the chance on each such turn (0 for the old way).
        # H3 bless: 25 Blesses in 63 round 1 turns (40%) against 20% here; it now comes before Divine Spark and is cast 9 times in 10 when it can be
        if not o and s.round == 1 and s.slots['Pip'] >= 2 and len(F) >= 2 and not s.bless and not s.has2('Pip') and (not fit or rr < float(os.environ.get('BLESSP', (0.9 if H3('bless') else 0.55) if LEVEL >= 2 else 0.15))): o = pick('Bless')      # recorded: Bless in 4 of 33 fights
        if not o and LEVEL >= 2 and 'channel' not in s.used and s.round <= 2 and not any(x.hp * 2 <= x.max for x in s.H) and R.random() < float(os.environ.get('SPARKP', 0.3)): o = at('Divine Spark to harm')
        if not o and fit and LEVEL < 2 and 0.15 <= rr < 0.35: o = pick('Dodge')      # recorded Pips Dodge on about a fifth of turns
        if not o and LEVEL >= 2 and any(s.adj(h.pos, f.pos) for f in F) and rr < 0.7: o = at('mace', melee=True)      # hero level 2 records: the mace when a foe is on him (1.7 a fight against 2.7 Sacred Flames)
        if not o and fit and 'firebolt' in s.flags.get('Pip', ()) and rr > 0.75: o = at('Fire Bolt')
        o = o or at('Sacred Flame')
    elif nm == 'Tamsin':
        if not fit or LEVEL >= 2: o = at('longbow', "Hunter's Mark") or at('twin blades', "Hunter's Mark")      # hero level 2 records: she marks, and moves the mark, on nearly every turn (4.1 marked shots a fight to 1.9 plain)
        elif s.round == 1 and rr < 0.5: o = at('longbow', "Hunter's Mark") or at('twin blades', "Hunter's Mark")      # recorded: marked in round 1 in half the fights, rarely after
        elif s.round == 1 and rr < 0.75: o = at('longbow', 'Ensnaring Strike')
        o = o or at('longbow') or at('twin blades')
    elif nm == 'Sereth':
        if not fit and s.slots['Sereth'] and len(s.sleep_block(h)) >= 2 and s.round <= 2: o = pick('Sleep')      # recorded Sereths never cast Sleep in 12 fights: Fire Bolt, with Shield kept for a hit
        if not o and LEVEL >= 3 and 's2scroll' in s.kit.get('Sereth', ()) and s.round <= 2: o = at('scroll of Scorching Ray')      # GUESSED: as the other scroll, early
        if not o and 'mmscroll' in s.kit.get('Sereth', ()) and s.round <= 2: o = at('scroll of Magic Missile')      # recorded: the scroll in round 1 or 2, every fight he held it
        if not o and LEVEL >= 3 and s.has2('Sereth') and s.round <= 3 and not (s.round == 1 and len(s.sleep_block(h)) >= 2): o = at('Scorching Ray')      # GUESSED (hero level 3): the rays while a level 2 slot lasts, after Sleep's round
        if not o and s.wand and rr < 0.6: o = at('wand of magic missiles')
        if not o and LEVEL >= 2 and s.slots['Sereth']:      # hero level 2 records: Sleep in most fights (0.9 a fight), Magic Missile while slots last (1.7 a fight)
            if s.round == 1 and len(s.sleep_block(h)) >= 2 and rr < 0.8: o = pick('Sleep')
            elif H3('sereth') and s.round in (2, 3) and len(s.sleep_block(h)) >= 2 and rr < 0.2: o = pick('Sleep')      # recorded: 0.29 Sleeps in round 2 and 0.12 in round 3 of first fights
            elif rr < ((1.0 if s.round == 1 else 0.85 if s.round == 2 else 0.6) if H3('sereth') else 0.6): o = at('Magic Missile')      # recorded: never Fire Bolt in round 1 (0 of 34), 9% in round 2
        if H3('sereth'):
            # 163 recorded turns: the Burning Hands scroll in round 1 (6 of 34) or with a foe on her; with a foe on her and no slot, the dagger (29%) not Fire Bolt at disadvantage (14%);
            # alchemist's fire when the slots are gone (15% of those turns). None of these was ever played here.
            adjs = any(s.awake(f) and s.adj(h.pos, f.pos) for f in F); r3 = R.random()
            if 'bhscroll' in s.kit.get('Sereth', ()) and (s.round == 1 or adjs) and (not o or s.round > 1 or r3 < 0.5):
                fs_, hs_ = s.cone(h)
                if len(fs_) >= 2 and not hs_ and r3 < 0.6: o = pick('scroll of Burning Hands') or o
            if not o and not s.slots['Sereth'] and adjs and r3 < 0.4: o = at('dagger', melee=True)
            if not o and not s.slots['Sereth'] and not adjs and 'fire' in s.kit.get('Sereth', ()) and r3 < 0.25: o = at("alchemist's fire")
        o = o or at('Fire Bolt')
    elif nm == 'Brannoc':
        # Recorded Brannocs (23 road fights, 9 vault fights) never fell: they stab a foe a friend is already fighting, for Sneak Attack,
        # and do not walk up to a fresh foe alone.
        # 2 Jan (habit walk, 34 recorded hero level 2 fights): from hero level 2 the real Brannoc fights hand to hand (72 of 86 turns; 28 of 31 in the Ridge's first fight,
        # where this habit had the engine shooting on 13 of them and standing beside 0.55 foes against the table's 1.39). BRANBOWP sets the chance; 0.55 stays at hero level 1.
        if fit and s.round > 1 and s.fi == 0 and rr < float(os.environ.get('BRANBOWP', 0.55 if LEVEL < 2 else 0.15)) and not any(s.adj(h.pos, f.pos) for f in F):
            c = [x for x in O if 'shortbow' in x[0][0] and len(x[0]) == 1]; o = c[0] if c else None
        eng = [] if o else [f for f in F if any(x is not h and s.adj(x.pos, f.pos) for x in s.up())]
        if eng and TARGET_MODE() == 'reach':      # a foe a friend is on AND that he can hit this turn; else the foe he can hit
            dist, _ = s.paths(h); occ = s.occ() - {h.pos}; can = [f for f in F if s.adj(h.pos, f.pos) or any(dist.get(p, 99) <= h.move and p not in occ and s.adj(p, f.pos) for p in dist)]
            eng = [f for f in eng if f in can] or can
        if not o and not eng and H3('branblade') and R.random() < 0.5:      # recorded: with no foe beside him he still closes with the blade on 84% of turns (here 72%), thrown or bow 14% (here 28%)
            dist, _ = s.paths(h); occ = s.occ() - {h.pos}; eng = [f for f in F if s.adj(h.pos, f.pos) or any(dist.get(p, 99) <= h.move and p not in occ and s.adj(p, f.pos) for p in dist)]
        if eng:
            t2 = min(eng, key=lambda f: (f.hp, f.num)); i2 = [i for i, f in enumerate(F) if f is t2][0]
            c = [x for x in O if 'shortsword' in x[0][0] and len(x[0]) == 1]
            o = c[i2] if len(c) == len(F) else None
        if not o:
            c = [x for x in O if 'thrown dagger' in x[0][0]]
            o = c[0] if c else None
        o = o or at('shortbow') or at('light crossbow') or pick('Dodge') or at('shortsword', melee=True)
    elif nm == 'Corin':
        if down: o = at('Vicious Mockery', 'Healing Word')
        if not o and os.environ.get('FFHABIT') and s.round == 1 and s.slots['Corin'] and s.fi == 0:      # switch under test (2 Jan): Faerie Fire to open, as in 6 of 6 Ridge F1 fights and 1 of 6 Ridge F2
            c = [x for x in O if 'Faerie Fire' in x[0][0]]; o = c[0] if c else None
        if not o and LEVEL >= 3 and s.round == 1 and pick('Hold Person'):      # GUESSED: on the leader, round 1
            c = [x for x in O if 'Hold Person' in x[0][0] and len(x[0]) == 1]; o = c[0] if c else None
        if not o and fit and not H3('corin') and s.round == 1 and s.fi == 1 and s.slots['Corin'] and rr < 0.55:      # recorded: Dissonant Whispers at the leader to open the vault fight, 6 of 11
            c = [x for x in O if 'Dissonant' in x[0][0] and len(x[0]) == 1]; o = c[0] if c else None
        if H3('corin'):
            # 171 recorded turns: the rapier on 40% of turns with a foe on him (never here); Faerie Fire to open a first fight (7 of 17); Dissonant Whispers in rounds 1 to 3
            # (14%, 17%, 7% of turns); Bardic Inspiration mostly from round 3 (7% of turns before, about 20% after; here it was round 1 only).
            adjc = any(s.awake(f) and s.adj(h.pos, f.pos) for f in F); r3 = R.random(); r4 = R.random()
            if not o and s.round == 1 and s.fi == 0 and s.slots['Corin'] and r3 < 0.4:
                c = [x for x in O if 'Faerie Fire' in x[0][0] and len(x[0]) == 1]; o = c[0] if c else None
            if not o and s.round <= 3 and s.slots['Corin'] and 0.4 <= r3 < 0.55:
                c = [x for x in O if 'Dissonant' in x[0][0] and len(x[0]) == 1]; o = c[tim if len(c) == len(F) and adjc else ti if len(c) == len(F) else 0] if c else None
            if not o:
                melee_ = (adjc and r3 >= 0.58) or (not adjc and r3 >= 0.91);      # and he walks in with it on 9% of turns with no foe beside him
                word = 'rapier' if melee_ else 'Vicious Mockery'
                o = (at(word, 'Bardic Inspiration', melee=melee_) if r4 < (0.07 if s.round <= 2 else 0.2) else None) or at(word, melee=melee_)
        o = o or (at('Vicious Mockery', 'Bardic Inspiration') if s.round == 1 and (not fit or rr < 0.4) else None) or at('Vicious Mockery')
    o = o or O[0]
    # Hero level 2 and its picks: GUESSED habits (1 Jan), to be fitted to recorded play as the hero level 1 ones were. Each only adds to the turn already chosen.
    fl = s.flags.get(nm, set())
    def with_bonus(o, *names):      # the same action with one of these bonus actions, first name first
        if len(o[0]) != 1: return o
        for n in names:
            c = [x for x in O if x[1] is o[1] and len(x[0]) == 2 and n in x[0][1]]
            if c: return c[0]
        return o
    if nm == 'Hilda':
        if LEVEL >= 2 and 'surge' not in s.used and len(o[0]) == 1 and ('hammer' in o[0][0] or 'axe' in o[0][0]) and 'thrown' not in o[0][0]:
            c = [x for x in O if 'Action Surge' in x[0][0] and len(x[0]) == 1]; o = c[tim] if len(c) == len(F) and any(s.adj(h.pos, f.pos) for f in F) else o      # Action Surge: her first blow with a foe already on her (recorded: used in the first fight, early)
        if H3('bash') and s.round <= 2 and len(o[0]) == 1 and o[0][0].endswith('hammer'):
            if R.random() < 0.08: o = at('Shield bash', melee=True) or o      # recorded: 0.15 Shield bashes a fight, in rounds 1 and 2 (never here). Lantern offers it by name from 2 Jan 18:50, so expect more
        if s.round <= 2: o = with_bonus(o, 'Battle cry', 'Taunt')
    elif nm == 'Pip':
        if LEVEL >= 2 and down and len(o[0]) == 1 and pick('Divine Spark to heal'): o = pick('Divine Spark to heal')      # a friend down or low and no slot left for Healing Word
        if down: o = with_bonus(o, 'Sanctuary')
        if s.round == 1: o = with_bonus(o, 'Shield of faith')
        if LEVEL >= 3 and not down and len(o[0]) == 1: o = with_bonus(o, 'Spiritual Weapon')      # GUESSED (hero level 3): cast it on the first free bonus action, then strike with it every turn
    elif nm == 'Sereth': o = with_bonus(o, 'Blink step', 'Misty Step')
    elif nm == 'Tamsin':
        if H3('berry') and any(x.down and not x.out and s.adj(h.pos, x.pos) for x in s.H): o = with_bonus(o, 'goodberry to a friend')      # recorded: a berry to a fallen friend on 3 of 8 such turns
        if h.hp * 2 <= h.max: o = with_bonus(o, 'goodberry')
        if 'longbow' in o[0][0]: o = with_bonus(o, 'Steady aim')
    elif nm == 'Brannoc':
        if any(w in o[0][0] for w in ('shortsword', 'shortbow', 'crossbow', 'dagger')):
            if s.fi >= 1: o = with_bonus(o, 'Poisoner')
            if not H3('vanish'): o = with_bonus(o, 'Vanish')
            elif not (H3('brandrink') and (h.hp * 2 <= h.max or any(x.down and not x.out and s.adj(h.pos, x.pos) for x in s.H)) and any(k_ in s.kit.get(nm, ()) for k_ in ('potion', 'greater'))):
                # recorded (156 turns): Vanish on 39% of round 1 turns, 15% of round 2, about 4% after: 0.66 a fight, not every fight. And his bonus action goes on a potion
                # first when he is at half or less or a friend is down beside him (12 drinks in 12 turns at a quarter or less, 9 of them his own): Vanish used to take the bonus action every time
                if R.random() < (0.4 if s.round == 1 else 0.15 if s.round == 2 else 0.04): o = with_bonus(o, 'Vanish')
            if H3('disengage') and len(o[0]) == 1 and s.round >= 3 and any(s.adj(h.pos, f.pos) for f in F) and R.random() < 0.06: o = with_bonus(o, 'quick disengage')      # recorded: 6 uses in 29 fights, round 3 on
            if h.hp * 2 <= h.max and os.environ.get('QDHABIT'): o = with_bonus(o, 'quick disengage')      # 2 Jan: GUESSED on 1 Jan and wrong. The recorded Brannocs never slipped away after a blow (17 new-heroes fights, 0 uses); it took him off the foe and cost him the next turn's blade. QDHABIT=1 for the old way
    if nm == 'Brannoc' and H3('brandrink') and len(o[0]) == 1 and 'shortsword and dagger' in o[0][0]:
        # recorded: at a quarter of his hit points or less he drank on 9 of 12 turns, and still struck; between a quarter and a half, 5 of 35; a friend down beside him, 6 of 9 turns a potion
        fd_ = any(x.down and not x.out and s.adj(h.pos, x.pos) for x in s.H); one = [x for x in O if 'one blade' in x[0][0] and len(x[0]) == 1]; two = [x for x in O if 'shortsword and dagger' in x[0][0] and len(x[0]) == 1]
        if one and len(one) == len(two) and R.random() < (0.75 if h.hp * 4 <= h.max else 0.67 if fd_ else 0.15 if h.hp * 2 <= h.max else 0): o = one[[i_ for i_, x in enumerate(two) if x is o][0]] if any(x is o for x in two) else o
    if nm == 'Corin' and H3('rally') and s.round >= 3 and R.random() < 0.25: o = with_bonus(o, 'Rally')      # recorded: 0.62 Rallies a fight, from round 3 (never here)
    # Potions in the fight (hero level 2 records, 1 Jan: 2 to 5 drunk or handed over in every one of the five new-heroes fights, none by the engine).
    # Switch: NOPOTIONHABIT=1 turns it off. Hero level 1 tables did not drink in a fight, so it is off there.
    if LEVEL >= 2 and not os.environ.get('NOPOTIONHABIT'):
        if os.environ.get('OLDPOTION'):
            if any(x.down and not x.out and s.adj(h.pos, x.pos) for x in s.H): o = with_bonus(o, 'potion to a friend')
        elif len(o[0]) == 1:      # 2 Jan (29 second fights): 1.75 potions a fight handed to a friend by the new heroes against 0.73 here, and 90% of the fallen up again the same round.
            # So: to a friend beside you who is down, else one at a third of their hit points or less; the one in most need first (it used to take the first in hero order, and only the fallen)
            c = [x for x in O if x[1] is o[1] and len(x[0]) == 2 and 'potion to a friend' in x[0][1] and x[2].__defaults__ and (x[2].__defaults__[0].down or x[2].__defaults__[0].hp * 3 <= x[2].__defaults__[0].max)]
            if c: o = min(c, key=lambda x: (not x[2].__defaults__[0].down, x[2].__defaults__[0].hp))
        if h.hp * 2 <= h.max: o = with_bonus(o, 'healing potion')
    return o
def result(s):
    """The map's Exits table: lose if the party was beaten; partial if the receipt burned; else win."""
    return 'lose' if s.lost else 'partial' if s.stats['burnt'] else 'win'
def score(s):
    """Joe, 31 Dec: the mission's result first, then survival (nobody out cold, fewest falls), then kit. Hit points and rounds only break ties."""
    hp = sum(h.max for h in s.H)
    return -(100 * s.lost + 30 * (not s.lost and s.stats['burnt'] > 0) + 10 * s.stats['out'] + 3 * s.stats['drops'] + 0.2 * s.stats['kit'] + 0.3 * s.stats['hp'] / hp + 0.02 * s.stats['rounds'])
def make_best(K=8, ban=()):
    def best(s, h):
        O = [o for o in options(s, h) if not any(b in l for l in o[0] for b in ban)]
        if not O: return
        if len(O) == 1: return do(s, h, O[0])
        base = R.getrandbits(40); st = R.getstate(); hi = s.H.index(h)
        tp = table_pick(s, h, O); ti = next((i for i, o in enumerate(O) if o is tp), 0)
        def roll(i, k):      # the rest of the mission after option i, on dice stream k, table play from there on
            c = s.clone(); R.seed(base + k); ho = c.H[hi]
            O2 = [x for x in options(c, ho) if not any(b in l for l in x[0] for b in ban)]     # same state, so the same list in the same order
            do(c, ho, O2[i])
            if not c.check_over(): c.advance()
            c.play(table); return score(c)
        sc = [[roll(i, k) for k in range(K)] for i in range(len(O))]
        mean = lambda v: sum(v) / len(v)
        # Second look (1 Jan). With K small the best of many noisy averages is often a do-nothing move that got lucky (Tamsin threw her oil
        # flask on 15% of turns, in parties with no fire). So: the habit move and the three best challengers are played 2K more times, and a
        # challenger replaces the habit only if it is better by more than SIG standard errors of the paired difference, dice stream by dice stream.
        top = sorted([i for i in range(len(O)) if i != ti], key=lambda i: -mean(sc[i]))[:3]
        if REFINE:
            for i in [ti] + top: sc[i] += [roll(i, 1000 + k) for k in range(2 * K)]
        bi = ti; best_gain = 0.0
        for i in top:
            dfs = [a - b for a, b in zip(sc[i], sc[ti])]; m = mean(dfs); n = len(dfs)
            se = (sum((x - m) ** 2 for x in dfs) / max(1, n - 1) / n) ** 0.5
            if m > SIG * se and m > best_gain: bi = i; best_gain = m
        res = [mean(v) for v in sc]
        R.setstate(st)
        if s.log is not None:
            labs = set(l for o in O for l in o[0])
            for l in labs:
                s.avail[l] += 1
                without = max([res[i] for i, o in enumerate(O) if l not in o[0]] or [res[bi]])
                if l in O[bi][0]: s.regret[l] += res[bi] - without       # how much worse the best turn without this move would have been
        if s.log is not None and bi != ti: s.log['instead: ' + ' + '.join(x.split(': ')[1] for x in O[bi][0]) + '  <-  ' + ' + '.join(x.split(': ')[1] for x in O[ti][0]) + '  (' + h.name + ')'] += 1
        do(s, h, O[bi])
    def between_plan(s):
        base = R.getrandbits(40); st = R.getstate(); res = {}
        for plan in HEAL_PLANS:
            tot = 0.0
            for k in range(K):
                c = s.clone(); R.seed(base + k); c.between(plan); c.start_fight(); c.play(table); tot += score(c)
            res[plan] = tot / K
        R.setstate(st); pl = max(HEAL_PLANS, key=lambda q: res[q])
        if s.log is not None: s.log['between fights: ' + pl] += 1
        return pl
    best.between_plan = between_plan
    return best
def mission(party, flags=None, policy=table, seed=None):
    if seed is not None: R.seed(seed)
    s = State(party, flags); s.start_fight(); s.play(policy, mission=not os.environ.get('ONEFIGHT')); return s
def run(party, flags, n, policy_name='table', K=8, seed=1, ban=()):
    pol = table if policy_name == 'table' else make_best(K, ban)
    tot = collections.Counter(); log = collections.Counter(); av = collections.Counter(); rg = collections.Counter()
    for i in range(n):
        s = mission(party, flags, pol, seed * 100003 + i)
        tot['drops'] += s.stats['drops']; tot['hp'] += s.stats['hp']; tot['lost'] += s.lost; tot['rounds'] += s.stats['rounds']; tot['out'] += s.stats['out']; tot['partial'] += (not s.lost and s.stats['burnt'] > 0); tot['kit'] += s.stats['kit']; tot['trap'] += s.stats['trap']
        for k in ('fatt', 'fturn', 'peak', 'peakn'): tot[k] += s.stats[k]
        for k, v in s.stats.items():
            if k.startswith('down '): tot[k] += v
        log.update(s.log); av.update(s.avail); rg.update(s.regret)
    return dict(n=n, who={k[5:]: round(v / n, 2) for k, v in tot.items() if k.startswith('down ')}, drops=tot['drops'] / n, hp=tot['hp'] / n, lost=tot['lost'] / n, partial=tot['partial'] / n, out=tot['out'] / n, kit=tot['kit'] / n, trap=tot['trap'] / n, rounds=tot['rounds'] / n, engaged=tot['fatt'] / max(1, tot['fturn']), peak=tot['peak'] / max(1, tot['peakn']), log=dict(log), avail=dict(av), regret=dict(rg))
def _job(a): load(); return run(*a)
if __name__ == '__main__':
    import itertools, time
    from multiprocessing import Pool
    mode = os.environ.get('MODE', 'table'); n = int(os.environ.get('N', 2000)); K = int(os.environ.get('K', 8))
    print(load())
    ALL = ['Hilda', 'Pip', 'Tamsin', 'Sereth', 'Brannoc', 'Corin']
    parties = [list(p) for p in itertools.combinations(ALL, 4)]
    if os.environ.get('PARTY'): parties = [os.environ['PARTY'].split(',')]
    if os.environ.get('PSLICE'): a0, b0 = os.environ['PSLICE'].split(':'); parties = parties[int(a0):int(b0)]
    flags = json.loads(os.environ.get('FLAGS', '{}'))
    t = time.time()
    with Pool(2) as pool: res = pool.map(_job, [(p, flags, n, mode, K, 1) for p in parties])
    out = []
    for p, r in zip(parties, res):
        print(f"{'+'.join(x[:3] for x in p):16s} falls {r['drops']:.2f}  hit points lost {r['hp']:5.1f}  lost {r['lost']:.0%} partial {r['partial']:.0%}  out cold {r['out']:.2f}  kit used {r['kit']:.1f}  trap hp {r['trap']:.1f}  foes' attacks made {r['engaged']:.0%}  most foes on one hero {r['peak']:.1f}  rounds {r['rounds'] + 2:.1f}  who falls {r['who']}")
        out.append(dict(party=p, flags=flags, mode=mode, **r))
    if os.environ.get('OUT'): open(os.environ['OUT'], 'a').write(''.join(json.dumps(o) + '\n' for o in out))
    if len(parties) == 1:
        r = res[0]
        for l in sorted(r['log']): print(f"   {l:34s} used {r['log'][l] / n:5.2f} a mission" + (f", on offer {r['avail'].get(l, 0) / n:5.2f} turns, worth {r['regret'].get(l, 0) / n:+.3f}" if mode == 'best' else ''))
    print(round(time.time() - t, 1), 's')
