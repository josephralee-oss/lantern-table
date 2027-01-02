"""Habit walk (2 Jan 2027). The rules walk's partner. Each recorded fight is walked turn by turn with the engine's board in step with the record.
Before each real turn the engine is asked, on a copy of that exact board, what table play would do there; then the real turn is played so both stay in step.
Reports, hero by hero and for the foes: did it attack, whom, hand to hand or from range, where it ended, how exposed that square is, and what the shot had to go through.
Dice: the copy's turn is played K times (default 20) so "attacked" and "ended where" are averages, not one roll.
    PYTHONPATH=. CAL=cal2.json CUR=curves2.json python3 habitwalk.py ../tests/l1-records/*.jsonl
    RMAP=ridge RSTEP=1.3 ... python3 habitwalk.py ../tests/l2-records/ridge-*data.jsonl"""
import sys, os, re, json, collections
ARGS = sys.argv[1:]
import rulewalk as RW
B = RW.B; RP = RW.RP; K = int(os.environ.get('K', 20)); ONLY = os.environ.get('FIGHT')
LOG = []; SEED = [0]      # a fresh dice stream for every copy: a handful of fixed seeds gave every turn the same first rolls (found 2 Jan)
_att, _sav, _heal, _fh = B.State.attack, B.State.save_spell, B.State.heal, B.State.foe_hit
def att(s, h, f, bonus, ranged=False, adv=0): LOG.append(('att', h.name, f.num, ranged, s.cover(h.pos, f.pos) if ranged else 0, h.pos)); return _att(s, h, f, bonus, ranged, adv)
def sav(s, h, f, *a, **k): LOG.append(('att', h.name, f.num, True, 0, h.pos)); return _sav(s, h, f, *a, **k)
def heal(s, h, n): LOG.append(('heal', h.name)); return _heal(s, h, n)
def fh(s, f, h, ranged=False):
    hp = h.hp + getattr(h, 'temp', 0); r = _fh(s, f, h, ranged); lost = hp - (h.hp + getattr(h, 'temp', 0)); LOG.append(('fatt', f.num, h.name, ranged, lost)); return r
B.State.attack, B.State.save_spell, B.State.heal, B.State.foe_hit = att, sav, heal, fh
_do = B.do
def do(s, h, opt): LOG.append(('do', h.name, [l.split(': ', 1)[-1] for l in opt[0]])); return _do(s, h, opt)
B.do = do
NOATT = collections.defaultdict(collections.Counter); RNO = collections.defaultdict(collections.Counter)
SLOT = ('bless', 'healing word', 'healing touch', 'cure wounds', 'magic missile', 'sleep', 'ensnar', 'whisper', 'faerie', 'burning hands', 'shield (', 'thunder', 'mage armor')
H = collections.defaultdict(collections.Counter); PAIR = collections.defaultdict(collections.Counter); FO = collections.Counter()
def cat(a):
    c = RP.cat(a); return c
def walk(e, su, stop=None):
    s, nf = RW.start(e, su); party = {h.name: h for h in s.H}; foes = sorted(e['foes'], key=lambda f: not f.get('leader', False)); tok = {f.get('token'): s.F[i] for i, f in enumerate(foes) if i < len(s.F)}
    for h, r in zip(s.H, e['heroes']):
        h.hp = min(h.max, int(r.get('hp') or h.max))
        if r.get('ac'): h.ac = int(r['ac'])
        sl = r.get('slots') or {}
        if isinstance(sl, dict) and h.name in s.slots: s.slots[h.name] = int(sl.get('1', s.slots[h.name]) or 0)
        un = ' '.join(r.get('unused') or r.get('once_unused') or []).lower()
        if h.name == 'Hilda' and 'second wind' not in un: s.used.add('secondwind')
    def sq(name):
        try: return nf(name)
        except Exception: return None
    turns = e.get('turns', []); i = 0; seen = set()
    while i < len(turns):
        if stop and int(turns[i].get('round') or 1) >= stop: return s, party, tok      # the board as the table had it when that round began
        t = turns[i]; who = t.get('who'); u = party.get(who) or tok.get(who); key = (t.get('round'), who); i += 1
        if u is None: continue
        first = key not in seen and t.get('kind') != 'free_swing'; seen.add(key) if t.get('kind') != 'free_swing' else None
        whole = [x for x in turns if x.get('who') == who and x.get('round') == t.get('round') and x.get('kind') != 'free_swing']      # the unit's whole turn this round, whatever came between its lines
        grp = whole if first else []; line = t
        s.round = int(t.get('round') or 1); fr = sq(t.get('from')) if t.get('from') else None
        if t.get('kind') != 'free_swing' and fr is not None: u.pos = fr
        # ---- what the engine would do from here
        if first and not stop and (u.side == 'f' and u.alive or u.side == 'h' and not u.down):
            ref = ('h', s.H.index(u)) if u.side == 'h' else ('f', s.F.index(u))
            if ref in s.order: s.ti = s.order.index(ref)
            real_att = [x for x in grp if x.get('hit') is not None and (party.get(x.get('target')) or tok.get(x.get('target'))) is not None and (party.get(x.get('target')) or tok.get(x.get('target'))).side != u.side]
            to = sq(grp[-1].get('to')) if grp[-1].get('to') else None
            if u.side == 'h':
                rk = RW.kind_of(who, str(real_att[0].get('action'))) if real_att else None; rrng = (rk[1] if rk else True) if real_att else None
                rt = tok.get(real_att[0].get('target')) if real_att else None
                rc = cat(' + '.join(str(x.get('action')) for x in grp))
                n = H[who]; n['turns'] += 1; n['real attacked'] += bool(real_att)
                fh0 = {g.num: max(g.hp, 0) for g in s.F if g.alive}; rd = 0
                for x in whole:
                    g = tok.get(x.get('target'))
                    if g is not None and g.num in fh0 and (x.get('damage') or 0) > 0: dd_ = min(x['damage'], fh0[g.num]); fh0[g.num] -= dd_; rd += dd_
                n['real damage'] += rd
                def kindof(f):
                    al_ = [g for g in s.foes()]
                    return dict(beside=s.adj(u.pos, f.pos), leader=f.num == 0, weakest=f.hp == min(g.hp for g in al_), nearest=B.cheb(u.pos, f.pos) == min(B.cheb(u.pos, g.pos) for g in al_), asleep=bool(f.asleep or f.incap), marked=bool(f.marked))
                if rt is not None and rt.alive and len(s.foes()) > 1:
                    n['real targets counted'] += 1
                    for kk_, v_ in kindof(rt).items(): n['real target ' + kk_] += v_
                if real_att and rrng: n['real shots'] += 1; n['real shots through cover'] += (s.cover(to or u.pos, rt.pos) > 0) if rt else 0
                if to is not None: n['real: foes beside the end square'] += sum(1 for f in s.foes() if s.awake(f) and s.adj(to, f.pos)); n['real ends counted'] += 1
                ea = 0; esame = 0; ekind = 0; eend = 0; ecov = 0; eshots = 0; eadj = 0; elab = collections.Counter(); edist = 0
                for k in range(K):
                    c = s.clone(); SEED[0] += 1; B.R.seed(SEED[0] * 2654435761 % 2147483647); ch = c.H[ref[1]]; LOG.clear(); ch.dodge = False; ch.shield = False
                    hp0 = {g.num: max(g.hp, 0) for g in c.F if g.alive}
                    try: B.table(c, ch)
                    except Exception as x: n['engine turn failed'] += 1; continue
                    a = [x for x in LOG if x[0] == 'att' and x[1] == who]
                    n['engine damage'] += sum(v - max(g.hp, 0) for g in c.F for v in [hp0.get(g.num)] if v is not None) / K
                    ea += bool(a)
                    if a and len(s.foes()) > 1:
                        ef = next((g for g in s.F if g.num == a[0][2]), None)
                        if ef is not None and ef.alive:
                            n['engine targets counted'] += 1 / K
                            for kk_, v_ in kindof(ef).items(): n['engine target ' + kk_] += v_ / K
                    if a:
                        esame += rt is not None and a[0][2] == rt.num; ekind += rrng is not None and bool(a[0][3]) == bool(rrng)
                        if a[0][3]: eshots += 1; ecov += a[0][4] > 0
                    eend += to is not None and ch.pos == to; edist += B.cheb(ch.pos, to) if to is not None else 0
                    eadj += sum(1 for f in c.foes() if c.awake(f) and c.adj(ch.pos, f.pos))
                    lab = 'attack from range' if a and a[0][3] else 'attack hand to hand' if a else 'heal' if any(x[0] == 'heal' for x in LOG) else 'no attack'
                    elab[lab] += 1
                    if not a:
                        dd = [x for x in LOG if x[0] == 'do']; NOATT[who][re.sub(r'[ @#]*\d+$', '', dd[0][2][0]) if dd else 'nothing'] += 1 / K
                n['engine attacked'] += ea / K; n['engine shots'] += eshots / K; n['engine shots through cover'] += ecov / K; n['engine: foes beside the end square'] += eadj / K
                if real_att: n['both: real attacked'] += 1; n['engine same target'] += esame / K; n['engine same kind'] += ekind / K
                if to is not None: n['engine same end square'] += eend / K; n['squares apart'] += edist / K
                if not real_att: RNO[who][rc] += 1
                rl = ('attack from range' if rrng else 'attack hand to hand') if real_att else 'heal' if any((x.get('healing') or 0) > 0 for x in grp) else 'no attack'
                for lab, v in elab.items(): PAIR[who][(rl, lab)] += v / K
            else:
                rdm = sum(min(x.get('damage') or 0, max(party[x['target']].hp, 0)) for x in whole if x.get('target') in party); FO['real: damage'] += rdm; FO['real: damage, ' + ('leader' if u.num == 0 else 'followers')] += rdm; FO['turns, ' + ('leader' if u.num == 0 else 'followers')] += 1
                for x in real_att:
                    FO['real: target armour class'] += party[x['target']].ac; FO['real: rolls at disadvantage'] += 'disadvantage' in (str(x.get('action')) + str(x.get('result'))).lower(); FO['real: two dice'] += len(x.get('d20') or []) > 1
                    kk2, _ = RW.kept(x)
                    if kk2 is not None and kk2 not in (1, 20): FO['real: plain rolls'] += 1; FO['real: plain rolls that beat the armour class'] += kk2 + u.hit >= party[x['target']].ac; FO['real: plain hits'] += bool(x.get('hit'))
                    FO['real: rolls'] += 1; FO['real: hits'] += bool(x.get('hit')); FO['real: damage on hits'] += (x.get('damage') or 0) if x.get('hit') else 0
                FO['real: damage lines with no attack roll'] += sum((x.get('damage') or 0) for x in whole if x.get('target') in party and x.get('hit') is None)
                FO['foe turns'] += 1; FO['real: attacks made'] += sum(max(1, len([d for d in (x.get('d20') or []) if isinstance(d, int)])) if any(w in str(x.get('action')).lower() for w in ('two ', 'both', 'swings', 'first at', 'second at')) else 1 for x in real_att); FO['real: turns with an attack'] += bool(real_att); rt = real_att[0].get('target') if real_att else None
                ea = 0; en = 0; es = 0
                for k in range(max(1, K // 2)):
                    c = s.clone(); SEED[0] += 1; B.R.seed(SEED[0] * 2654435761 % 2147483647); cf = c.F[ref[1]]; LOG.clear()
                    hh0 = sum(max(x.hp, 0) for x in c.H)
                    try: c.foe_turn(cf)
                    except Exception as x: FO['engine foe turn failed'] += 1; continue
                    FO['engine: damage'] += (hh0 - sum(max(x.hp, 0) for x in c.H)) / max(1, K // 2); FO['engine: damage, ' + ('leader' if cf.num == 0 else 'followers')] += (hh0 - sum(max(x.hp, 0) for x in c.H)) / max(1, K // 2)
                    a = [x for x in LOG if x[0] == 'fatt' and x[1] == cf.num]; ea += bool(a)
                    FO['engine: target armour class'] += sum(c.hero(x[2]).ac for x in a) / max(1, K // 2)
                    FO['engine: hits'] += sum(1 for x in a if x[4] > 0) / max(1, K // 2); FO['engine: damage on hits'] += sum(x[4] for x in a if x[4] > 0) / max(1, K // 2); FO['engine: rolls'] += len(a) / max(1, K // 2)
                    FO['engine: other damage (not from an attack roll)'] += ((hh0 - sum(max(x.hp, 0) for x in c.H)) - sum(x[4] for x in a if x[4] > 0)) / max(1, K // 2); en += len(a); es += bool(a) and rt is not None and a[0][2] == rt
                kk = max(1, K // 2); FO['engine: attacks made'] += en / kk; FO['engine: turns with an attack'] += ea / kk
                if real_att: FO['both: real attacked'] += 1; FO['engine same target'] += es / kk
        # ---- now the real turn
        for x in [line]:
            al = str(x.get('action', '')).lower(); res = str(x.get('result', '')).lower(); tg = party.get(x.get('target')) or tok.get(x.get('target')); to = sq(x.get('to')) if x.get('to') else None
            if to is not None and x.get('kind') != 'free_swing': u.pos = to
            if u.side == 'h':
                m = re.search(r'slots? (?:left )?(\d)', res)
                if m and who in s.slots: s.slots[who] = int(m.group(1))
                elif who in s.slots and any(w in al for w in SLOT) and s.slots[who] > 0 and x.get('hit') is None and 'save' not in al: s.slots[who] -= 1
                if 'second wind' in al: s.used.add('secondwind')
                if 'action surge' in al: s.used.add('surge')
                if 'channel' in al or 'divine spark' in al or 'turn undead' in al: s.used.add('channel')
                if 'bless' in al and x.get('hit') is None: s.bless = {n_ for n_ in party if n_.lower() in res or n_ == x.get('target')}; u.conc = ('bless',)
                if 'mark' in al and tg is not None and tg.side == 'f':
                    for f in s.F: f.marked = False
                    tg.marked = True; u.conc = ('mark', tg.num)
            if tg is not None and tg.side == 'f' and ('asleep' in res or 'nods off' in res or 'falls asleep' in res) and not (x.get('damage') or 0): tg.asleep = True
            if u.side == 'f' and 'asleep' in res and 'save' in al: u.asleep = True
            dm = x.get('damage') or 0; hl = x.get('healing') or 0
            if tg is not None and dm:
                tg.hp -= dm
                if tg.side == 'f':
                    tg.asleep = False; tg.incap = False
                    if tg.hp <= 0: tg.alive = False
                elif tg.hp <= 0: tg.hp = 0; tg.down = True
            if tg is not None and hl and tg.side == 'h': tg.hp = min(tg.max, tg.hp + hl); tg.down = False
    return s, party, tok
if __name__ == '__main__':
    n = 0
    for f in ARGS:
        for i, l in enumerate(open(f)):
            try: e = json.loads(l)
            except Exception: continue
            if not isinstance(e, dict) or e.get('type') != 'fight': continue
            if RW.L2 and str(e.get('step')) != RP.RSTEP: continue
            if ONLY and e.get('fight') != ONLY: continue
            try: su = RP.setup(e)
            except Exception: su = None
            if su is None: continue
            e['_id'] = os.path.basename(f)
            try: walk(e, su); n += 1
            except Exception as x: print('walk failed', e['_id'], repr(x)[:200])
    print(f'fights walked {n}\n')
    pc = lambda a, b: f'{100 * a / b:.0f}%' if b else '-'
    print('| Hero | Turns | Attacked: real, engine | Same target | Same kind (range or hand) | Same end square | Squares apart | Foes beside the end square: real, engine | Shots through cover: real, engine |\n|---|---|---|---|---|---|---|---|---|')
    for w, c in H.items():
        print(f"| {w} | {c['turns']} | {pc(c['real attacked'], c['turns'])}, {pc(c['engine attacked'], c['turns'])} | {pc(c['engine same target'], c['both: real attacked'])} | {pc(c['engine same kind'], c['both: real attacked'])} | {pc(c['engine same end square'], c['real ends counted'])} | {c['squares apart'] / max(1, c['real ends counted']):.1f} | {c['real: foes beside the end square'] / max(1, c['real ends counted']):.2f}, {c['engine: foes beside the end square'] / max(1, c['turns']):.2f} | {pc(c['real shots through cover'], c['real shots'])}, {pc(c['engine shots through cover'], c['engine shots'])} |")
    print('\nDamage done in a turn, from the same board: real, engine (the engine averaged over its dice)\n| Hero | Turns | Real a turn | Engine a turn | Engine as a share of real |\n|---|---|---|---|---|')
    for w, c in H.items(): print(f"| {w} | {c['turns']} | {c['real damage'] / max(1, c['turns']):.2f} | {c['engine damage'] / max(1, c['turns']):.2f} | {pc(c['engine damage'], c['real damage'])} |")
    tr = sum(c['real damage'] for c in H.values()); te = sum(c['engine damage'] for c in H.values()); print(f'| All heroes | {sum(c["turns"] for c in H.values())} | | | {pc(te, tr)} |')
    for lab in ('leader', 'followers'): print(f"| Foes: {lab} | {FO['turns, ' + lab]} | {FO['real: damage, ' + lab] / max(1, FO['turns, ' + lab]):.2f} | {FO['engine: damage, ' + lab] / max(1, FO['turns, ' + lab]):.2f} | {pc(FO['engine: damage, ' + lab], FO['real: damage, ' + lab])} |")
    print('\nWho gets attacked, when there is a choice (share of attacks): real, engine\n| Hero | Attacks with a choice: real, engine | A foe already beside him | The leader | The weakest | The nearest | A sleeper | The marked foe |\n|---|---|---|---|---|---|---|---|')
    for w, c in H.items():
        r_, e_ = c['real targets counted'], c['engine targets counted']
        print(f"| {w} | {r_}, {e_:.0f} | " + ' | '.join(f"{pc(c['real target ' + k_], r_)}, {pc(c['engine target ' + k_], e_)}" for k_ in ('beside', 'leader', 'weakest', 'nearest', 'asleep', 'marked')) + ' |')
    print('\nWhat the table did -> what the engine would have done (turns)')
    for w, c in PAIR.items():
        print(f'  {w}: ' + '; '.join(f'{a} -> {b}: {v:.0f}' for (a, b), v in sorted(c.items(), key=lambda kv: -kv[1]) if v >= 1.5))
    print(f"Foes in detail: attack lines real {FO['real: rolls']}, engine {FO['engine: rolls']:.0f}; hit rate real {pc(FO['real: hits'], FO['real: rolls'])}, engine {pc(FO['engine: hits'], FO['engine: rolls'])}; damage a hit real {FO['real: damage on hits'] / max(1, FO['real: hits']):.2f}, engine {FO['engine: damage on hits'] / max(1e-9, FO['engine: hits']):.2f}; engine damage not from an attack roll {FO['engine: other damage (not from an attack roll)']:.0f}; real damage on lines with no roll {FO['real: damage lines with no attack roll']}; totals real {FO['real: damage']}, engine {FO['engine: damage']:.0f}")
    print(f"Foes, why the hit rate differs: armour class of the hero attacked, real {FO['real: target armour class'] / max(1, FO['real: rolls']):.2f}, engine {FO['engine: target armour class'] / max(1e-9, FO['engine: rolls']):.2f}; real rolls at disadvantage {pc(FO['real: rolls at disadvantage'], FO['real: rolls'])}; real single-die rolls {FO['real: plain rolls']}: the die plus the foe's bonus beat the armour class on {pc(FO['real: plain rolls that beat the armour class'], FO['real: plain rolls'])}, the table called a hit on {pc(FO['real: plain hits'], FO['real: plain rolls'])}")
    print('\nTurns with no attack: what was done instead (real | engine)')
    for w in H: print(f'  {w}: REAL ' + ', '.join(f'{a} {v}' for a, v in RNO[w].most_common(6)) + '  |  ENGINE ' + ', '.join(f'{a} {v:.0f}' for a, v in NOATT[w].most_common(6) if v >= 1))
    print(f"\nFoes: turns {FO['foe turns']}; turns with an attack: real {pc(FO['real: turns with an attack'], FO['foe turns'])}, engine {pc(FO['engine: turns with an attack'], FO['foe turns'])}; attack rolls a turn: real {FO['real: attacks made'] / max(1, FO['foe turns']):.2f}, engine {FO['engine: attacks made'] / max(1, FO['foe turns']):.2f}; same target {pc(FO['engine same target'], FO['both: real attacked'])}; failed {FO['engine foe turn failed']}")
