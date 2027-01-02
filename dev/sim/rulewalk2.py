"""Rules walk (2 Jan 2027; Joe: "make sure the simulator is bullet proof"). Not a replay: no dice are rolled and no habit is used.
Each recorded fight is walked turn by turn with the engine's board kept in step with the record (every unit on the square the record says,
on the hit points the record says). At every real attack roll the engine is asked what it would have needed there, and that is set against
what the table did:
  - the number needed (armour class, attack bonus, cover, height) against the real die and the real hit or miss;
  - advantage or disadvantage the engine would give against the dice the table rolled;
  - reach: was the attacker beside its target, and could it have walked there in one move, by the engine's board;
  - damage: inside what the engine's weapon can do.
Every mismatch is either an engine fault or the table breaking a rule; the list says which attack, which square, which number.
Does not check: who was chosen (that is the habit check), saves, conditions the record does not carry turn by turn (asleep, hidden, blessed is tracked roughly).
    cd dev/sim; PYTHONPATH=. CAL=cal2.json CUR=curves2.json python3 rulewalk.py ../tests/l1-records/*.jsonl        (hero level 1, the Dragon)
    RMAP=ridge RSTEP=1.3 ... python3 rulewalk.py ../tests/l2-records/ridge-*data.jsonl                              (hero level 2, through replay_l2)"""
import sys, os, re, json, collections
ARGS = sys.argv[1:]
L2 = bool(os.environ.get('RMAP'))
if L2:
    import replay_l2 as RP; B = RP.B
else:
    import replay_best as RP; B = RP.B
VERB = os.environ.get('VERB')
def start(e, su):
    """The fight's start exactly as the replay sets it up (its own code up to the play loop: hit points, armour class, slots, spent abilities, kit, the recorded turn order).
    Until 2 Jan 11:50 the walks built their own thinner start (no turn order, no spent Action Surge or Channel Divinity), so fromround.py read harder than replay_l2.py from the same record."""
    import inspect
    if not hasattr(RP, '_start_fn'):
        src = inspect.getsource(RP.one); cut = src.index('    while not s.over:'); src = src[:cut].replace('def one(', 'def _start_fn(', 1)
        last = [l for l in src.rstrip().split('\n')][-1]
        if last.strip().startswith('by') or last.strip().startswith('byround'): src = '\n'.join(src.rstrip().split('\n')[:-1]) + '\n'
        src += '    return s\n'; ns = RP.__dict__; exec(src, ns); RP._start_fn = ns['_start_fn']
    fi = su[0]; return RP._start_fn(e, su, 1), RP.NAMEFN[fi]
def kind_of(who, a):
    a = a.lower()
    if any(w in a for w in ('sacred flame', 'mockery', 'whisper', 'sleep', 'burning hands', 'magic missile', 'bless', 'healing', 'potion', 'second wind', 'rally', 'inspiration (', 'mark (', 'dodge', 'dash', 'disengage', 'help', 'hide', 'flash powder', 'caltrop', 'smoke', 'shove', 'grapple', 'save', 'spark', 'charm', 'intimidat', 'turn undead', 'faerie', 'hold person')): return None
    if 'fire bolt' in a or 'ray' in a: return ('spell', True)
    if 'thrown' in a or 'throw' in a or 'hurl' in a: return ('throw', True)
    if 'longbow' in a and who == 'Hilda': return ('longbow', True)
    if ('bow' in a or 'shoot' in a or 'arrow' in a) and 'crossbow' not in a: return ('bow', True)
    if 'crossbow' in a: return ('xbow' if who != 'Brannoc' else 'bow', True)
    if 'off-hand' in a or 'off hand' in a: return ('off', False)
    if 'punch' in a or 'fist' in a or 'unarmed' in a: return ('punch', False)
    if any(w in a for w in ('hammer', 'mace', 'rapier', 'sword', 'dagger', 'axe', 'staff', 'blade', 'spiritual')): return ('melee', False)
    return ('?', False)
def kept(t):
    d = [x for x in (t.get('d20') or []) if isinstance(x, int)]; a = str(t.get('action', '')).lower() + ' ' + str(t.get('result', '')).lower()
    if not d: return None, 0
    if len(d) == 1: return d[0], 0
    if any(w in a for w in ('two ', 'both', 'swings', 'first at', 'second at', 'three ')): return None, 9      # several blows on one line: which die belongs to which is not recorded
    if 'disadvantage' in a: return min(d), -1
    if 'advantage' in a or 'keep the higher' in a or 'sleeper' in a or 'sleeping' in a or 'hidden' in a: return max(d), 1
    return None, 9      # two dice and the record does not say which way
LUCK = collections.defaultdict(lambda: [0, 0.0, 0, 0.0]); LUCK2 = collections.defaultdict(lambda: [0, 0.0, 0, 0.0]); OUT = collections.Counter(); LIST = collections.defaultdict(list); IMP = collections.defaultdict(lambda: [0, 21, 0])   # (max miss, min hit, n)
def note(cls, e, t, txt):
    OUT[cls] += 1; LIST[cls].append(f"{e['_id']} r{t.get('round')} {t.get('who')} -> {t.get('target')} | {str(t.get('action'))[:44]} | {txt}")
def walk(e, su):
    s, nf = start(e, su); party = {h.name: h for h in s.H}; foes = sorted(e['foes'], key=lambda f: not f.get('leader', False)); tok = {f.get('token'): s.F[i] for i, f in enumerate(foes) if i < len(s.F)}
    blessed = set()
    for h, r in zip(s.H, e['heroes']):
        h.hp = min(h.max, int(r.get('hp') or h.max))
        if r.get('ac') and int(r['ac']) != h.ac: OUT['set-up: the hero\'s armour class differs'] += 1; LIST['set-up: the hero\'s armour class differs'].append(f"{e['_id']} {h.name}: record {r['ac']}, engine {h.ac}"); h.ac = int(r['ac'])
        if r.get('max') and int(r['max']) != h.max: OUT['set-up: the hero\'s hit points differ'] += 1; LIST['set-up: the hero\'s hit points differ'].append(f"{e['_id']} {h.name}: record {r['max']}, engine {h.max}")
    def sq(name):
        try: return nf(name)
        except Exception: return None
    for ti_, t in enumerate(e.get('turns', [])):
        who = t.get('who'); u = party.get(who) or tok.get(who); tg = party.get(t.get('target')) or tok.get(t.get('target')); a = str(t.get('action', '')); al = a.lower(); free = t.get('kind') == 'free_swing'
        if u is None: OUT['turns by a unit the walk cannot place'] += 1; continue
        fr, to = sq(t.get('from')) if t.get('from') else None, sq(t.get('to')) if t.get('to') else None
        if t.get('from') and fr is None or t.get('to') and to is None: OUT['turns with a square off the engine\'s board'] += 1
        if fr is not None and not free:
            if fr != u.pos and t.get('round', 1) > 0: OUT['the record moved a unit between its turns (pushes, swaps, slips)'] += 1
            u.pos = fr
        hit = t.get('hit'); k, adv = kept(t)
        if 'bless' in al and u.side == 'h' and hit is None: blessed = {n for n in party if n in str(t.get('result', '')) or n in str(t.get('target', ''))}
        isatt = hit is not None and tg is not None and tg.side != u.side and (u.side == 'f' or kind_of(who, a) is not None)
        # reach, before the move is applied: can the engine walk it in one move?
        if to is not None and fr is not None and to != fr and not free:
            OUT['moves checked'] += 1
            try:
                dist, _ = s.paths(u); c = dist.get(to)
                allow = u.move * (2 if 'dash' in al or 'double' in al else 1)
                if c is None: note('move: the engine has no path there', e, t, f"{t.get('from')} to {t.get('to')}")
                elif c > allow: note('move: farther than the engine allows in one move', e, t, f"{t.get('from')} to {t.get('to')}: cost {c}, move {u.move}")
            except Exception as x: OUT['move check failed'] += 1
        if to is not None and not free: u.pos = to
        if isatt and k is not None:
            if u.side == 'h':
                kd, rng = kind_of(who, a); OUT['hero attack rolls checked'] += 1
                bonus = 5 if kd == 'spell' else s.wstats(u, kd if kd != '?' else 'melee')[0]
                cov = s.cover(u.pos, tg.pos) if rng else 0; hgt = s.height(u.pos, tg.pos) if rng else 0; need = tg.ac + cov - bonus - hgt
                slack = (4 if who in blessed else 0) + (6 if 'inspir' in al or 'bardic' in al else 0)
                sd_ = e.get('_stated', {}).get(ti_)
                if sd_ and kd != '?':
                    N_ = sd_[2]; base = tg.ac - bonus - hgt; bl = who in blessed or 'bless' in sd_[3].lower(); key_ = ('shot' if rng else 'hand to hand', 'cover +%d' % cov if cov else 'open', 'Bless up' if bl else 'no Bless')
                    ST[key_][N_ - base] += 1
                    if len(STX[key_ + (N_ - base,)]) < 4: STX[key_ + (N_ - base,)].append(f"{e['_id']} r{t.get('round')} {who} {kd} at {t.get('target')} ({tg.name}): Lantern {N_}, engine open {base}" + (f", with cover {base + cov}" if cov else '') + f" | {t.get('to')}")
                    ST[('by hero', who + ' ' + kd, 'Bless up' if bl else 'no Bless')][N_ - base] += 1
                if not rng and not s.adj(u.pos, tg.pos): note('reach: a hand-to-hand blow from a square not beside the foe', e, t, f"{t.get('to')} at {B.cheb(u.pos, tg.pos)} squares")
                eadv = -1 if rng and any(g.alive and g.hp > 0 and s.adj(u.pos, g.pos) for g in s.F) else 0
                if adv != 9 and eadv < 0: OUT['shots with a foe beside the shooter (engine: disadvantage)'] += 1; OUT['  of those, the table rolled with disadvantage'] += adv < 0
                if adv != 9:
                    if eadv < 0 and adv >= 0: note('dice: the engine gives disadvantage (a foe beside the shooter), the table rolled without', e, t, f"d20 {t.get('d20')}")
                    if adv < 0 and eadv >= 0 and not rng: note('dice: the table rolled with disadvantage, the engine sees no reason', e, t, f"d20 {t.get('d20')}")
                if k is not None and adv in (-1, 0, 1) and not ('inspir' in al or 'bardic' in al):
                    p1 = (sum(min(19, max(1, 21 - (need - b_))) for b_ in (1, 2, 3, 4)) / 80) if who in blessed else min(19, max(1, 21 - need)) / 20; p_ = p1 if adv == 0 else 1 - (1 - p1) ** 2 if adv > 0 else p1 * p1; L2 = LUCK2['heroes: ' + ('spell attack' if kd == 'spell' else 'weapon')]; L2[0] += 1; L2[1] += p_; L2[2] += bool(hit); L2[3] += p_ * (1 - p_)
                if k not in (1, 20):
                    key = (f"{who} {kd}", tg.name if tg.num else 'leader', f"cover +{cov}" if cov else 'open'); I = IMP[key]; I[2] += 1; I.append(need)
                    if hit: I[1] = min(I[1], k)
                    else: I[0] = max(I[0], k)
                    if adv == 0 and not slack: p_ = min(19, max(1, 21 - need)) / 20; LUCK['heroes'][0] += 1; LUCK['heroes'][1] += p_; LUCK['heroes'][2] += bool(hit); LUCK['heroes'][3] += p_ * (1 - p_)
                    if hit and k + slack < need: note('number: the table hit, the engine says miss', e, t, f"die {k}, engine needs {need} (armour class {tg.ac}, cover +{cov}, bonus +{bonus}{', height +2' if hgt else ''})")
                    if not hit and k >= need: note('number: the table missed, the engine says hit', e, t, f"die {k}, engine needs {need} (armour class {tg.ac}, cover +{cov}, bonus +{bonus})")
                dm = t.get('damage') or 0
                if hit and dm and kd not in ('spell', '?'):
                    b, n, sd, f = s.wstats(u, kd); mx = (n * sd + f) + (6 if who == 'Brannoc' else 0) + (6 if who == 'Tamsin' else 0) + (8 if who == 'Hilda' else 0); crit = 20 in (t.get('d20') or [])
                    if dm > (mx + n * sd + 6 if crit else mx) + 6: note('damage: more than the engine\'s weapon can do', e, t, f"{dm} damage, engine's most {mx}{' (critical)' if crit else ''}")
                    if dm < n + f: note('damage: less than the engine\'s weapon can do', e, t, f"{dm} damage, engine's least {n + f}")
            else:
                OUT['foe attack rolls checked'] += 1; rng = getattr(u, 'rng', 0) and not s.adj(u.pos, tg.pos)
                if not rng and not s.adj(u.pos, tg.pos): note('reach: a foe\'s hand-to-hand blow from a square not beside the hero', e, t, f"{t.get('to')} at {B.cheb(u.pos, tg.pos)} squares" + ('' if getattr(u, 'rng', 0) else ' (the engine has this foe as hand to hand only)'))
                cov = s.cover(u.pos, tg.pos) if rng else 0; hgt = s.height(u.pos, tg.pos) if rng else 0; need = tg.ac + cov - u.hit - hgt
                if k is not None and adv in (-1, 0, 1):
                    p1 = min(19, max(1, 21 - need)) / 20; pc = 0.05 if adv == 0 else 1 - 0.95 ** 2 if adv > 0 else 0.0025; p_ = p1 if adv == 0 else 1 - (1 - p1) ** 2 if adv > 0 else p1 * p1
                    dhit = k == 20 or (k != 1 and k >= need); L2 = LUCK2['foes: hits by the dice (before Shield)']; L2[0] += 1; L2[1] += p_; L2[2] += dhit; L2[3] += p_ * (1 - p_)
                    if 'shield' not in str(t.get('result', '')).lower() and 'cutting' not in str(t.get('result', '')).lower():
                        n_, sd_, f_ = u.dmg; mean = n_ * (sd_ + 1) / 2 + f_; L3 = LUCK2['foes: damage (hit, critical and damage dice)']; L3[0] += 1; L3[1] += p_ * mean + pc * n_ * (sd_ + 1) / 2; L3[2] += min(t.get('damage') or 0, 999)
                        if hit: L4 = LUCK2['foes: damage dice on hits']; L4[0] += 1; L4[1] += mean + (n_ * (sd_ + 1) / 2 if k == 20 else 0); L4[2] += t.get('damage') or 0
                if k not in (1, 20) and 'shield' not in str(t.get('result', '')).lower() and 'cutting' not in str(t.get('result', '')).lower():
                    key = (u.name if u.num else 'leader', t.get('target'), f"cover +{cov}" if cov else 'open'); I = IMP[key]; I[2] += 1; I.append(need)
                    if hit: I[1] = min(I[1], k)
                    else: I[0] = max(I[0], k)
                    if adv == 0: p_ = min(19, max(1, 21 - need)) / 20; kk_ = 'foes, round 1' if t.get('round') == 1 else 'foes, later rounds'; LUCK[kk_][0] += 1; LUCK[kk_][1] += p_; LUCK[kk_][2] += bool(hit); LUCK[kk_][3] += p_ * (1 - p_)
                    if hit and k < need: note('number: the foe hit, the engine says miss', e, t, f"die {k}, engine needs {need} (armour class {tg.ac}, cover +{cov}, foe's bonus +{u.hit})")
                    if not hit and k >= need: note('number: the foe missed, the engine says hit', e, t, f"die {k}, engine needs {need} (armour class {tg.ac}, cover +{cov}, foe's bonus +{u.hit})")
        # keep hit points in step
        dm = t.get('damage') or 0; hl = t.get('healing') or 0
        if tg is not None and dm:
            tg.hp -= dm
            if tg.side == 'f' and tg.hp <= 0: tg.alive = False
            if tg.side == 'h' and tg.hp <= 0: tg.hp = 0; tg.down = True
        if tg is not None and hl and tg.side == 'h': tg.hp = min(tg.max, tg.hp + hl); tg.down = False
def stated(path, e):
    """The number Lantern asked for on each of the heroes' attack rolls, from the transcript beside the record: {turn index: (number, the ROLL line, two dice?)}."""
    tp = path.replace('-data.jsonl', '-transcript.md')
    if not os.path.exists(tp): return {}
    txt = open(tp, encoding='utf8').read(); parts = re.split(r'(?m)^# Adventure (\d+)\s*$', txt); sec = None
    for i in range(1, len(parts) - 1, 2):
        if int(parts[i]) == int(e.get('adventure_no') or -1): sec = parts[i + 1]
    if sec is None: return {}
    rolls = []
    for m in re.finditer(r'(?m)^ROLL (\w+) \(player rolls\) \| ([^|]*) \| ([^|]*) \| (\d+) or more hits', sec):
        tk = re.search(r'\bM\d+\b', m.group(2)); row = (m.group(1), tk.group(0) if tk else None, int(m.group(4)), m.group(0), 'two' in m.group(3).lower(), m.start())
        if rolls and rolls[-1][:4] == row[:4] and m.start() - rolls[-1][5] < 1500: continue      # the same line shown twice
        rolls.append(row)
    out = {}; used = set(); party = {h['name'] for h in e['heroes']}; pos = 0
    for i, t in enumerate(e.get('turns', [])):
        if t.get('who') not in party or t.get('hit') is None or not str(t.get('target')).startswith('M') or not (t.get('d20') or []): continue
        for j in range(pos, len(rolls)):
            if j not in used and rolls[j][0] == t['who'] and rolls[j][1] == t['target']: out[i] = rolls[j]; used.add(j); pos = max(pos, j - 6); break
    e['_rolls'] = len(rolls); return out
ST = collections.defaultdict(collections.Counter); STX = collections.defaultdict(list)
if __name__ == '__main__':
    n = 0; skipped = 0
    for f in ARGS:
        for i, l in enumerate(open(f)):
            try: e = json.loads(l)
            except Exception: continue
            if not isinstance(e, dict) or e.get('type') != 'fight': continue
            if L2 and str(e.get('step')) != RP.RSTEP: continue
            e['_id'] = f"{os.path.basename(f)[:26]}#{e.get('adventure_no', i + 1)}"
            try: su = RP.setup(e)
            except Exception as x: su = None
            if su is None: skipped += 1; continue
            e['_stated'] = stated(f, e) if os.environ.get('TRANS') else {}; OUT['roll lines in the transcripts'] += e.get('_rolls', 0); OUT['  matched to a recorded attack'] += len(e['_stated'])
            try: walk(e, su); n += 1
            except Exception as x: skipped += 1; print('walk failed', e['_id'], repr(x)[:160])
    print(f'fights walked {n}, skipped {skipped}\n')
    for k in sorted(OUT, key=lambda k: (':' in k, k)): print(f'{OUT[k]:5}  {k}')
    print('\nThe number needed: what the table\'s dice imply against the engine\'s (highest die that missed, lowest that hit; 1s and 20s left out)\n| Attacker | Target | Where | Rolls | Highest miss | Lowest hit | Engine needs | |\n|---|---|---|---|---|---|---|---|')
    for key, I in sorted(IMP.items(), key=lambda kv: -kv[1][2]):
        needs = sorted(set(I[3:])); bad = any(I[0] >= nd for nd in needs) and any(I[1] < nd for nd in needs) or all(I[1] < nd for nd in needs) or all(I[0] >= nd for nd in needs)
        if I[2] >= 3: print(f"| {key[0]} | {key[1]} | {key[2]} | {I[2]} | {I[0] or '-'} | {I[1] if I[1] < 21 else '-'} | {', '.join(map(str, needs))} | {'DIFFERS' if bad else ''} |")
    print('\nDice luck: single-die rolls with no Bless or Bardic die, 1s and 20s left out (hits expected from the number needed, hits rolled)')
    print('LUCK2 ' + json.dumps({k_: v_ for k_, v_ in LUCK2.items()}))
    for k_, v_ in LUCK.items(): print(f'  {k_}: {v_[0]} rolls, expected {v_[1]:.1f} hits, rolled {v_[2]} ({(v_[2] - v_[1]) / max(1e-9, v_[3] ** 0.5):+.1f} standard deviations)')
    if ST:
        print("\nThe number Lantern asked for, less the engine's number with no cover (0: they agree; a plus figure: Lantern asked for more)")
        for k_ in sorted(ST, key=lambda k: (k[0] == 'by hero', k)):
            c_ = ST[k_]; print(f"  {' | '.join(k_):52} rolls {sum(c_.values()):3}: " + ', '.join(f'{d_:+d}: {v_}' for d_, v_ in sorted(c_.items())))
        if VERB:
            for k_, v_ in sorted(STX.items()):
                if k_[1] != 'open' or k_[3] not in (0,): print('   ', k_); [print('       ' + x) for x in v_[:3]]
    if VERB:
        for k, v in LIST.items():
            print(f'\n== {k} ({len(v)})')
            for x in v[:int(VERB)]: print('  ' + x)
