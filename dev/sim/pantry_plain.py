#!/usr/bin/env python3
"""Builds maps/giants-pantry.md and its rating pages, to map guide v7 (section 6 sums)."""
import math, sys, re
ROOT = sys.argv[1]
RAW = "https://raw.githubusercontent.com/josephralee-oss/lantern-table/main/"

# ---------------------------------------------------------------- the sums (map guide section 6)
# Read exactly as the original script does (workspace/build/balance/model.py, xp_c): a row's XP belongs to the
# TOP of its hit point and damage range, and XP is read between rows on a log scale.
HP_C = [0, 6, 35, 49, 70, 85, 100, 115, 130, 145, 160, 175, 190, 205, 220, 235, 250]
DPR_C = [0, 1, 3, 5, 8, 14, 20, 26, 32, 38, 44, 50, 56, 62, 68, 74, 80]
XP_C = [5, 10, 25, 50, 100, 200, 450, 700, 1100, 1800, 2300, 2900, 3900, 5000, 5900, 7200, 8400]
AC_C = [13, 13, 13, 13, 13, 13, 13, 13, 14, 15, 15, 15, 16, 16, 17, 17, 17]
HIT_C = [3, 3, 3, 3, 3, 3, 3, 4, 5, 6, 6, 6, 7, 7, 7, 8, 8]
def _pos(v, tab):
    if v <= tab[1]: return max(0.0, v / tab[1])
    for k in range(2, len(tab)):
        if v <= tab[k]: return k - 1 + (v - tab[k - 1]) / (tab[k] - tab[k - 1])
    return len(tab) - 1 + (v - tab[-1]) / (tab[-1] - tab[-2])
def _at(tab, x):
    i = max(0, min(len(tab) - 2, int(x))); f = x - i; return tab[i] + (tab[i + 1] - tab[i]) * f
def foe_xp(hp, ac, hit, dpr):
    d = _pos(hp, HP_C); d += (ac - _at(AC_C, d)) / 2
    o = _pos(dpr, DPR_C); o += (hit - _at(HIT_C, o)) / 2
    x = max(0.0, (d + o) / 2); i = max(0, min(len(XP_C) - 2, int(x))); f = x - i
    return math.exp(math.log(XP_C[i]) * (1 - f) + math.log(XP_C[i + 1]) * f)
def mult(n, heroes):
    steps = [1, 1.5, 2, 2.5, 3]
    i = 0 if n == 1 else 1 if n == 2 else 2 if n <= 6 else 3
    if heroes <= 2: i += 1
    return steps[i]
ANCHOR = {2: (130, 150), 3: (195, 270), 4: (325, 380)}   # Normal main, climax, per hero
def anchor(level, role, heroes):
    m, c = ANCHOR[level]
    return {'main': m, 'climax': c, 'optional': (m + c) / 2}[role] * heroes
CAP = {1: 2, 2: 4, 3: 5, 4: 6}
DIE = {'1d4': 2.5, '1d6': 3.5, '1d8': 4.5, '1d10': 5.5}

# ---------------------------------------------------------------- plain foes (16 Dec 2026 lab version)
# Every foe is one plain base: armour 13 and +4 at level 2, +1 to both at level 3 (map guide section 3).
# A follower is the base; a leader has twice its hit points and two attacks; the cat has three times and two attacks.
# Count multipliers: measured in the simulator at level 2, four heroes (16 Dec 2026), replacing the 2014 ones.
MULT = {1: 1.06, 2: 1.63, 3: 1.94, 4: 1.99, 5: 1.98, 6: 1.86, 7: 1.84, 8: 1.78, 9: 1.69}
BASE = {2: (13, 13, 4, 5.5), 3: (14, 18, 5, 6.5), 4: (14, 22, 5, 7.5)}   # ac, follower hp, to hit, damage per attack
def plain(level, hpx, attacks):
    ac, hp, hit, dmg = BASE[level]; return (ac, round(hp * hpx), hit, '1d6', round(dmg - 3.5), 1 if level < 4 else 2)
RAT = {l: plain(l, 1, 1) for l in (2, 3, 4)}
FOLL = {l: plain(l, 1, 1) for l in (2, 3, 4)}
GNASH = {l: plain(l, 2, 2) for l in (2, 3, 4)}
GLOAM = {l: plain(l, 2, 2) for l in (2, 3, 4)}
CAT = {l: plain(l, 3, 2) for l in (2, 3, 4)}
CAP = {1: 2, 2: 4, 3: 5, 4: 6}
ANCHOR = {2: (130, 150), 3: (195, 270), 4: (325, 380)}
def anchor(level, role, heroes):
    m, c = ANCHOR[level]
    return {'main': m, 'climax': c, 'optional': (m + c) / 2}[role] * heroes
FIGHTS = {'F1': dict(role='main', leader='Old Gnash', minion=('rat', 'rats')),
          'F2': dict(role='climax', leader='Sister Gloam', minion=('hooded follower', 'hooded followers')),
          'F3': dict(role='optional', leader='Marmalade', minion=None)}
def mult(n, heroes): return MULT.get(n, 1.69)
def stats(level, k, kind):
    ac, hp, hit, dmg = BASE[level]
    hx, att = {'f': (1, 1), 'l': (2, 2), 'c': (3, 2)}[kind]
    h = max(1, round(hp * hx * k)); per = dmg * k
    opts = [('1d4', 2.5), ('1d6', 3.5), ('2d4', 5.0), ('2d6', 7.0)]
    best = min(((abs(av + bb - per), -av, d, bb) for d, av in opts for bb in range(0, 40) if av + bb >= per - 0.26), key=lambda t: t[:2])
    return ac, h, hit, best[2], best[3], att
DIE = {'1d4': 2.5, '1d6': 3.5, '2d4': 5.0, '2d6': 7.0}
def price(parts, heroes, extra=0):
    n = sum(c for _, _, c, _ in parts); x = 0
    for i, (kind, nm, c, (ac, hp, hit, die, b, att)) in enumerate(parts):
        x += c * foe_xp(hp + (extra if i == 0 else 0), ac, hit, (DIE[die] + b) * att)
    return x * mult(n, heroes)
def lineup(fid, level, heroes, k, m):
    F = FIGHTS[fid]
    parts = [('leader', F['leader'], 1, stats(level, k, 'c' if fid == 'F3' else 'l'))]
    if m: parts.append(('minion', F['minion'], m, stats(level, k, 'f')))
    return parts
def text(parts):
    out = []
    for kind, nm, c, (ac, hp, hit, die, b, att) in parts:
        dmg = die + (f"+{b}" if b else "")
        label = nm if kind == 'leader' else f"{c} {nm[0] if c == 1 else nm[1]}"
        two = ", two attacks a turn" if att == 2 else ""
        out.append(f"{label}: {hp} hit points, armour class {ac}, +{hit} to hit, {dmg}{two}")
    return "; ".join(out)
def ladder(fid, level, heroes):
    A = anchor(level, FIGHTS[fid]['role'], heroes); cap = CAP[heroes]
    ms = [0] if fid == 'F3' else list(range(0, cap))
    rows = []; last = None
    for target in [round(400 * 1.035 ** i) for i in range(0, 50)]:
        if target > 2100: break
        best = None
        for m in ms:
            for i in range(40, 400):
                k = i / 100; parts = lineup(fid, level, heroes, k, m); r = price(parts, heroes) / A * 1000
                if r >= target:
                    inband = 0.83 <= k <= 1.2 or fid == 'F3'
                    cand = (0 if inband else 1, 1 if r > target * 1.04 else 0, abs(k - 1), m, r, parts); break
            else: continue
            if best is None or cand[:4] < best[:4]: best = cand
        if not best: continue
        r, parts = best[4], best[5]; t = text(parts)
        if t == last or (rows and round(r) <= rows[-1][0]): continue
        per = max(0.5, round((price(parts, heroes, 5) / A * 1000 - r) / 5, 1))
        rows.append((round(r), t, parts[0][1], per)); last = t
    return rows
LAD = {}
def lad(fid, level, heroes):
    if (fid, level, heroes) not in LAD: LAD[(fid, level, heroes)] = ladder(fid, level, heroes)
    return LAD[(fid, level, heroes)]
def column(fid, level, heroes, rating):
    rows = lad(fid, level, heroes)
    below = [r for r in rows if r[0] <= rating] or rows[:1]
    r = below[-1]; return r[1], r[0]

# ---------------------------------------------------------------- tiles (kit 10, section 6l)
TILES = {
 'Wolf': (10, ["##.##", ".....", ".o...", "...T.", "f...f"]),
 'Hawk': (6, [".....", ".....", "..r..", ".....", "....."]),
 'Owl': (2, ["BB.BB", ".....", ".r.=.", ".....", "B...B"]),
 'Eel': (12, ["#...#", ".....", ".....", ".....", "#...#"]),
 'Raven': (1, ["....F", ".c.c.", ".....", "===..", "....."]),
 'Heron': (5, ["F==..", ".....", ".=...", ".....", "BB.^^"]),
 'Wren': (3, [".....", "b...b", ".....", "b.r.b", "B...F"]),
}
def check_kit(path):
    kit = open(path).read()
    for name, (num, grid) in TILES.items():
        m = re.search(r"\*\*" + name + r"\*\* \(tile (\d+),[^\n]*\n```\n((?:.{5}\n){5})```", kit)
        assert m, name
        assert int(m.group(1)) == num and m.group(2).split() == grid, (name, m.group(2))
    assert len({n for n, _ in TILES.values()}) == len(TILES)
def sq(s):
    face, cell = s.split(); c = "ABCDE".index(cell[0]); r = int(cell[1]) - 1
    return TILES[face][1][r][c]
USED = []
def S(s, ok=".r"):
    ch = sq(s); assert ch in ok, (s, ch); USED.append(s); return s

# ---------------------------------------------------------------- write
def fights_tables(fid):
    out = []
    for level in (2, 3, 4):
        out.append(f"**Level {level}**\n")
        out.append("| Heroes | Easy | Normal | Hard |\n|---|---|---|---|")
        for h in (1, 2, 3, 4):
            cells = [column(fid, level, h, r)[0] for r in (600, 1000, 1450)]
            out.append(f"| {h}{' (rough guide)' if h < 3 else ''} | " + " | ".join(cells) + " |")
        out.append("")
    return "\n".join(out)

def rating_page(level, heroes):
    p = [f"# The Giant's Pantry: party rating tables, level {level}, {heroes} heroes\n",
         "For the map file `maps/giants-pantry.md`, section Party rating. Take the row with the highest rating at or below the rating played, set the fight up exactly as it says, then add extra hit points = (rating played - row rating) / rating per extra hit point, rounded, to the foe named. Everything the row doesn't give comes from the map file.\n"]
    names = {'F1': "F1. The rats in the scullery", 'F2': "F2. The hooded ones at the bedside", 'F3': "F3. Marmalade the cat (only if the party chooses it)"}
    stats = {}
    for fid in ('F1', 'F2', 'F3'):
        rows = lad(fid, level, heroes); stats[fid] = rows
        p.append(f"## {names[fid]}\n")
        p.append("| Rating | The fight | Extra hit points go on | Rating per extra hit point |\n|---|---|---|---|")
        for r, t, who, per in rows:
            p.append(f"| {r} | {t} | {who} | {per:g} |")
        p.append("")
    open(f"{ROOT}/maps/giants-pantry-rating-{level}-{heroes}.md", "w").write("\n".join(p))
    return stats

check_kit(f"{ROOT}/kits/kit-10.md")
pages = {(l, h): rating_page(l, h) for l in (2, 3, 4) for h in (3, 4)}
def row_for(level, heroes, fid, rating):
    rows = [r for r in pages[(level, heroes)][fid] if r[0] <= rating] or pages[(level, heroes)][fid][:1]
    return rows[-1]
ex = row_for(2, 3, 'F2', 700)
ex_extra = round((700 - ex[0]) / ex[3])

def opp_table(tab, attacks=None):
    t = "| Level | Armour class | Hit points | To hit | Damage | Attacks a turn | Saves |\n|---|---|---|---|---|---|---|\n"
    two = tab is GNASH or tab is GLOAM or tab is CAT
    for l in (2, 3, 4):
        ac, hp, hit, die, b, sv = tab[l]
        t += f"| {l} | {ac} | {hp} | +{hit} | {die}+{b} | {'two attacks' if two else 'one attack'} | +{sv} |\n"
    return t

M = f"""# The Giant's Pantry

Map file: `giants-pantry` · Slot: Get (steps 2.1, 2.3, 2.4b and 2.6) · Levels 2 to 4 · Audience: Young family · Stealth and comedy, about 60 minutes · Map version 1 · Status: Ready, not yet play-tested · Built on map guide v7

## Synopsis

A giant called Grumbold found a glowing stone in his turnip field, and he keeps it by his bed as a nightlight. In his house the heroes are no bigger than mice. They must creep past the pantry rats and a very large cat to reach his bedside, and they are not the only ones who have come for the stone tonight. Likely reward: 25 gold each, and the shard.

## Hook

A sleeping giant uses the shard as a nightlight.

## Opponent

Sister Gloam, a hooded acolyte with a cold black lantern, and her hooded followers. They came down the giant's chimney an hour before the heroes and are working their way to the bedside. They want the stone so that it can be put out for good. The house has its own troubles as well: Old Gnash and his pantry rats, who bully the mice and stop anyone who comes in, and Marmalade, the giant's cat.

**Tone.** This is a Young family map, a comedy about being very small in a very big house. Nobody dies on this map. A beaten rat scurries off squeaking. A beaten hooded one drops in a heap of cloak and is tied up with a bootlace. Grumbold is never an enemy: he is a big, gentle, sleepy soul who is afraid of the dark.

**Scale.** Everything here is giant-sized. A rat is as big as a dog to the heroes, the cat is as big as a hay cart, a cheese is a hillside, and one tile is a stretch of floor. Say so often: it is the fun of the map.

## Opponent numbers

Use the row for the heroes' level. These are each opponent's plain numbers. In a fight, the numbers in the fight's table or rating row replace them. Never make up an opponent's numbers. To hit means its attack bonus: it needs the hero's armour class minus that bonus (never less than 2). Saves is its bonus on every saving throw. Damage is per attack, with the dice rolled honestly.

### Pantry rat (each rat is one token)

Attack: bite, melee. Move 6 squares.

**Nature:** Greedy bullies who do what Old Gnash says. They never flee and never give up while they can still bite. A beaten rat scurries off under the skirting board and is not seen again tonight.

{opp_table(RAT)}
### Old Gnash, the boss rat

Attack: bite, melee, two bites a turn. Move 6 squares. Leader. He is twice the size of the others, with one torn ear and a thimble for a crown.

**Nature:** Proud and greedy. He never flees and never gives up: he fights until he is beaten. He attacks the nearest hero every turn. He wants a toll from everyone who comes in under the door, and the toll is everything shiny they have. Nothing the party offers is ever enough for him.

{opp_table(GNASH)}
### Hooded follower (each follower is one token)

Attack: a short black cudgel, melee. Move 6 squares.

**Nature:** Silent and obedient. They never flee and never give up, and they fight on when Sister Gloam falls. A beaten follower drops in a heap of cloak. Tied up and asked, a follower says only: "The dark is coming. You cannot keep it out with four bits of glass."

{opp_table(FOLL)}
### Sister Gloam

Attack: a cold iron rod, melee. Move 6 squares. Leader. Two blows a turn. **The black lantern** is story only: on her first turn she lifts it and the room dims, but it changes nothing in the fight and costs her nothing. The shard's glow does not go out.

**Nature:** Calm, cold and certain. She never flees and never gives up: she fights until she is beaten. She lifts the black lantern on her first turn, and attacks the nearest hero with her rod on every turn. She does not want to wake the giant, but she does not fear him either. Beaten, she says: "There are more of us than there are of you," and nothing else.

{opp_table(GLOAM)}
### Marmalade, the giant's cat (boss token B1)

Attack: claws, melee, two attacks a turn. Move 8 squares. **Pounce:** a hero hit by her first attack of a turn makes a strength save (difficulty 11 at level 2, 12 at levels 3 and 4) or is knocked prone.

**Nature:** A cat. She is not wicked, only a hunter, and the heroes are the size of mice. Asleep, she is no danger at all. Awake, she hunts whatever moves and never gives up the chase by herself. She is not meant to be fought: before a hero attacks her or wakes her on purpose, say plainly that she is as big as a hay cart and that this is the hardest fight in the house. Beaten, she bolts up the chimney shelf and sulks. She can be won over instead (see A4), and a cat who has been won over is a friend for the rest of the mission.

{opp_table(CAT, "two attacks")}
### Grumbold the giant

Not an opponent, and never fought. He is asleep in the bed that fills the far wall of the bedside, far too big to have a token. Nothing a hero does can hurt him more than a gnat would. If a hero insists on attacking him, he swats in his sleep: the hero takes 1d6 damage and is knocked prone, and that counts as a loud noise (see F2).

Anyone else who fights (a spider nobody mentioned, a stray beetle): use the pantry rat's numbers.

## Combat difficulty

**Lab build (16 December 2026), plain foes.** Every foe has the same plain base (armour 13 and +4 to hit at level 2, one more of each from level 3). A follower is the base, a leader has twice its hit points and two attacks, and the cat three times with two attacks. Fights are sized by the map guide's anchors with count multipliers measured in the fight simulator (1 foe 1.06, 2 1.63, 3 1.94, 4 1.99, 5 1.98, 6 1.86) instead of the 2014 ones, and no foe's hit points and damage are scaled more than 1.2 times the base, except the cat. F1 and F2 are on every route. F3 is optional. Every foe is on the board at the start of every fight: this map has no reinforcements.

| Setting | Rank |
|---|---|
| Easy | 1 of 6, Gentle (0.6 times Normal) |
| Normal | 3 of 6, Steady |
| Hard | 5 of 6, Hard (1.45 times Normal) |

This lab build has not been play-tested. Test 22 played an earlier build.

## Fights

Use the table for the heroes' level, the row for the number of heroes and the column for your difficulty: that is exactly who fights, with exactly those numbers. With 3 or 4 heroes and a party rating in the save, use the Party rating section instead. Never add or remove anyone.

### F1. The rats in the scullery (on every route)

**Where and when:** A2, on Hawk, the moment the party comes in under the back door. There is no other way into the house, and the rats hold the scullery. Old Gnash is sitting on the doormat in the middle of the floor as if it were a throne. He demands his toll, takes offence at the answer whatever it is, and squeals for his rats.

**Placing tokens:** Old Gnash on {S('Hawk C3')}, on the mat. His rats go on {S('Hawk B2')}, {S('Hawk D2')}, {S('Hawk A3')}, {S('Hawk E3')}, {S('Hawk C1')}, in that order. Heroes: Player 1 on {S('Hawk C5')}, Player 2 on {S('Hawk B5')}, Player 3 on {S('Hawk D5')}, Player 4 on {S('Hawk A5')}. The two sides start 2 to 3 squares apart, all hand to hand.

**Special rules for this fight:**

- **The flour sack** (the Crate on Hawk A1) can be slashed or tipped by a hero next to it, as an action: flour bursts over Hawk A1, A2, B1 and B2 until the end of the next round. Attacks into or out of those squares have disadvantage. It works once.
- **The pantry shelves** next door (Owl) can be toppled as any shelves can (DM file, section 6d).
- **Crumb the mouse** (if she came in with the party) hides behind the mop bucket and takes no part. Nobody attacks her.
- **When Old Gnash falls** the fight goes on: the rats keep fighting until they are beaten. The fight ends when no foe is left.

**After the fight.** The mice come out from under the skirting board and cheer. Old Gnash's thimble crown rolls across the floor: inside it are 12 gold in giant's pennies, clipped small. The mice show the party the mouse-hole in the pantry (A3).

{fights_tables('F1')}
### F2. The hooded ones at the bedside (on every route)

**Where and when:** A5, on Wren, the moment the first hero comes through the door crack from the kitchen. The stone is on a low stool by the bed, glowing softly. Sister Gloam is standing over it with her black lantern, and whoever is with her is spreading a black cloth to wrap it in. Describe only the foes this fight puts on the board at the rating played: never say a number of hooded figures that the tokens do not show. However fast or slow the party has been, they are here, and they have not yet touched the stone. Sister Gloam says quietly: "Too late, little ones. Put out the light." Talking does not stop her.

**Placing tokens:** the shard is a Special token on {S('Wren C4')}, the stool. Sister Gloam on {S('Wren C3')}. Her followers go on {S('Wren B3')}, {S('Wren D3')}, {S('Wren B4')}, {S('Wren D4')}, {S('Wren A3')}, in that order. Heroes: Player 1 on {S('Wren C1')}, Player 2 on {S('Wren B1')}, Player 3 on {S('Wren D1')}, Player 4 on {S('Wren A1')}. The two sides start 2 squares apart, all hand to hand.

**Special rules for this fight:**

- **The black lantern** is story only (her entry above): it has no effect on any roll.
- **Grumbold stirs.** Keep a count of loud noises. A loud noise is: a spell or item that makes a bang, a roar, thunder or a flash; shelves toppled; a hero or a foe shouting on purpose; or a hero attacking Grumbold. Ordinary fighting is not loud: giants sleep deeply. Count each round's noise once, at the end of the round, however many noises there were.
  - **First loud round:** Grumbold mutters and rolls over. The floor shakes: no effect. Say that one more will bring his hand down.
  - **Second loud round:** his hand flops out of bed and sweeps the floor. Everyone standing on Wren's row 4, hero or foe ({S('Wren B4')}, {S('Wren C4')} and {S('Wren D4')}), makes a dexterity save (difficulty 11) or takes 1d6 damage and is knocked prone. It happens once. The stool and the shard are not moved.
  - **Third loud round:** Grumbold wakes and sits up with the blanket to his chin. He does not fight and nobody attacks him. The fight goes on exactly as before. He is frightened of the small dark shapes on his floor, and for the rest of the mission he must be settled (see Settling Grumbold, in A5) or the result is a partial at best.
- **The stool** ({S('Wren C4')}) is a normal open square. A hero standing on it or next to it can pick up the shard as an action, with no check. Once a hero holds it, it is safe: no foe can take it. Holding it does not end the fight.
- **The beds on this tile** ({S('Wren A2', 'b')}, {S('Wren E2', 'b')}, {S('Wren A4', 'b')} and {S('Wren E4', 'b')}) are Grumbold's slippers and socks: difficult ground, as printed.
- **When Sister Gloam falls** the fight goes on: her followers keep fighting until they are beaten. The fight ends when no foe is left.

{fights_tables('F2')}
### F3. Marmalade the cat (only if the party chooses it)

**Where and when:** A4, on Heron, only if the cat is woken and not settled, or if a hero attacks her. Asleep or won over, she never fights. Warn the table first (her entry above).

**Placing tokens:** boss token B1, Marmalade, on {S('Heron B2')}, by the stove. Heroes stay where they are when she wakes.

**Special rules for this fight:**

- **Pounce** is in her entry above.
- **Under the stove.** The squares {S('Heron B1', '=')} and {S('Heron C1', '=')} are the stove's low shelf: a hero can crawl under it as a move. She cannot follow or reach under, and a hero there cannot attack her except at range.
- **The fight ends when she is beaten.** She does not get bored and wander off.

**If she is beaten or won over.** Her collar has slipped off under the stove, and on it is the map's own kit find (see Loot).

{fights_tables('F3')}
## Party rating (3 or 4 heroes)

When the save has a **party rating** and there are 3 or 4 heroes, build the fights from the party rating instead of the Easy, Normal and Hard columns (DM file section 9c). The rating played is the party rating.

**Expected loot** (for the end-of-map scorecard, DM file section 9c): 25 gold for each hero, plus 55 for what a typical party finds: two thirds of the 40 gold placed (27) and a third of the 84 shop price of the one-use cards (28). That is 155 for 4 heroes and 130 for 3. Kit finds are not counted. Levels 2 to 4 have no loot budget in the map guide yet: this map uses the level 1 budget with the campaign's 25 gold reward.

1. **Fetch the rating tables** for the heroes' level and number, once, when the mission starts, at exactly the address below. Each row is a complete fight, numbers already worked out, and the rows climb in small steps, so any rating lands almost exactly.

   - Level 2, 3 heroes: <{RAW}maps/giants-pantry-rating-2-3.md>
   - Level 2, 4 heroes: <{RAW}maps/giants-pantry-rating-2-4.md>
   - Level 3, 3 heroes: <{RAW}maps/giants-pantry-rating-3-3.md>
   - Level 3, 4 heroes: <{RAW}maps/giants-pantry-rating-3-4.md>
   - Level 4, 3 heroes: <{RAW}maps/giants-pantry-rating-4-3.md>
   - Level 4, 4 heroes: <{RAW}maps/giants-pantry-rating-4-4.md>

2. In the fight's table, take the row with the **highest rating at or below the rating played**. If the rating played is below the first row, use the first row as it is.
3. Set up the fight exactly as that row says. Anything the row doesn't give (movement, special moves, where they stand) comes from the opponent's entry and the fight's own notes.
4. **Fine tuning.** Extra hit points = (rating played - row rating) / the row's rating per extra hit point, rounded to a whole number. Add them all to the foe named in the row.
5. With **1 or 2 heroes**, use the Fights tables instead: the Easy column below a rating of 800, Normal from 800 to 1224, Hard from 1225.

Example: 3 heroes at level 2, rating played 700, F2. On the level 2, 3 heroes page, the row at or below 700 is rated {ex[0]}: {ex[1]}. Extra hit points = (700 - {ex[0]}) / {ex[3]:g} = {ex_extra}, added to Sister Gloam.

## Clock

Grumbold gets up with the cock-crow, and a giant who is up and about will tread on anything the size of a mouse without noticing. The game opens at one in the morning, on the back step.

- **Easy:** no time limit. Grumbold sleeps like a log tonight.
- **Normal:** the cock crows at ten to five: three hours and fifty minutes.
- **Hard:** the cock crows at four: three hours.

To win, the heroes must be out of the house with the shard before the cock crows.

Times: a fight, ten minutes. Searching an area, ten minutes. A proper conversation, fifteen minutes. Crossing the kitchen, ten minutes (it is a long way when you are this small). Down the mouse-hole or back up, ten minutes. Out of the house from the bedside, twenty minutes by the way the party came in.

## Start (for the setup sheet)

- **Starting area:** the back step. Wolf in the middle.
- **Furnishings:** Barrel on {S('Wolf D2')}.
- **People:** M1, Crumb the pantry mouse, on {S('Wolf B2')}.
- **Heroes:** Player 1 on {S('Wolf B5')}, Player 2 on {S('Wolf C5')}, Player 3 on {S('Wolf D5')}, Player 4 on {S('Wolf C4')}.

## Areas

### A1. The back step (Wolf; Ground)

**Lay:** Wolf in the middle.

A doorstep as wide as a village green, in the moonlight. The back door towers overhead like a cliff. There is a gap under it just high enough to crawl through (Wolf's north doorway, at {S('Wolf C1')}). A rain barrel stands by the wall, and one of Grumbold's boots lies on its side like a beached boat. A small brown mouse in an apron is sitting on the step with her head in her paws.

**Ways on:**

- Under the back door (Wolf C1), into the scullery.
- Back down the garden path, the way the party came.

**To find** (offer these as search options, mixed with red herrings of your own):

- Crumb the mouse, spoken to kindly (a proper conversation): the rats have taken over the scullery and the pantry and thrown the mice out of their own larder. Their leader is Old Gnash, and he takes a toll from everyone. The giant is "a dear old thing, he leaves us crumbs". He has a stone that shines, by his bed, and he cannot sleep without it. And an hour ago "some cold people in hoods came down the chimney, and they didn't even wipe their feet". She will come along as a companion if asked. She stays out of fights.
- Grumbold's boot: a giant's penny that fell out of his pocket, clipped and worn: worth 6 gold.
- The rain barrel: rain water, and a frog who does not want to be involved.

### A2. The scullery and the pantry (Hawk, Owl; Ground)

**Lay:** Hawk above Wolf, as the scullery. Owl to the left of Hawk, as the pantry.

The scullery is a bare stone floor with a doormat in the middle (Hawk's rug) and a mop bucket in the corner. **F1 happens here.** The pantry beside it has shelves like tower blocks, a round of cheese as big as a hill on the cheese board (Owl's counter, at {S('Owl D3', '=')}), and a mouse-hole in the skirting board.

- **Furnishings:** Crate on {S('Hawk A1')}, a sack of flour; Cauldron on {S('Hawk E5')}, the mop bucket; Barrel on {S('Owl D4')}, a jar of pickles.

**Ways on:**

- The door crack in Hawk's north doorway (Hawk C1), into the kitchen.
- The pantry: through Hawk's west doorway (Hawk A3) into Owl.
- The mouse-hole in the pantry (Trapdoor 1 down on {S('Owl A4')}), down under the floorboards. The mice show it gladly once the rats are beaten; before that it is found by a search of the pantry.
- Hawk's east doorway is a wall here: nothing lies behind it.
- Back out under the back door.

**To find** (offer these as search options, mixed with red herrings of your own):

- Old Gnash's thimble crown, after F1: 12 gold in clipped giant's pennies.
- The rats' nest behind the mop bucket, after F1: card 14, Healing potion (a dropper bottle of the giant's cough mixture, which really works), and card 22, Flask of oil.
- The pantry shelves: card 23, Flash powder (a twist of pepper so strong it flashes).
- The cheese: a kipper skin tucked under the cheese board. It smells wonderful to a cat (see A4). It is a story item, not a card.
- The pickle jar: pickles. Nothing useful, but very large.

### A3. Under the floorboards (Eel; Cellar)

**Lay:** Eel, on its own, as the mice's hall. Put the Cellar level card beside it.

The mouse-hole comes out here (Trapdoor 1 up on {S('Eel C2')}). A long, low hall under the kitchen floor, lit by glow-worms in acorn cups. The mice have been living down here since the rats took the pantry.

- **People:** M2, Queen Brie of the pantry mice, on {S('Eel C4')}.

**Ways on:**

- Back up the mouse-hole to the pantry. There is no other way out that a hero can fit through.

**To find** (offer these as search options, mixed with red herrings of your own):

- Queen Brie (a proper conversation): Marmalade the cat sleeps by the stove, and she is the real ruler of the kitchen. She wakes at a squeak, but she would sell her whiskers for a bit of kipper. Grumbold's stone sits on the stool by his bed. "He found it in the turnips. He says the nights are too long now, and it keeps the dark off." The hooded ones went through the kitchen an hour ago, and even the cat left them alone.
- **The mice's thanks,** only if the rats were beaten or driven out: Queen Brie gives the party 10 gold in crumbs of a giant's penny, and a promise. Once this mission, when a hero asks, the mice will run a decoy: a squad of them dashes across the far end of the kitchen and Marmalade goes after them, so the party crosses the kitchen with no check. The mice are too quick for her.
- A jar of glow-worms: Queen Brie lends it gladly if asked. It is a light that never goes out and never gets hot. It is a story item, not a card (see Settling Grumbold, in A5).
- The mice's larder: crumbs. Nothing a hero would eat.

### A4. The kitchen (Raven, Heron; Ground)

**Lay:** Raven above Hawk. Heron to the right of Raven.

A kitchen floor like a town square. A table leg stands like a tree trunk, and the giant's dropped supper things lie along the counter (Raven's counter squares). At the far end the stove glows, and in front of it, on the warm flagstones, lies Marmalade the cat, asleep. Boss token B1 is the cat, on Heron B2. On first sight, say plainly that she is as big as a hay cart and fast asleep. **F3 happens here, only if she wakes and is not settled.**

- **Furnishings:** Table on {S('Raven C3')}, the foot of the kitchen table; Crate on {S('Heron D4')}, the coal scuttle.

**Getting across.** The way to the bedside is the door crack at Heron C5, past the cat. Each hero makes a dexterity (Stealth) check (difficulty 10 on Easy, 12 on Normal, 14 on Hard). If every hero passes, the party is across. For each hero who fails, the cat's ear twitches. One twitch: she stirs and settles, and the party may carry on. Two twitches or more in the same crossing: she wakes, and unless the party settles her at once, **F3** starts.

**Settling the cat.** Any one of these works, with no check: the kipper skin from the pantry, thrown or laid down for her; the mice's decoy (A3); a warm lap, for a hero brave enough to sit still and be sat on (that hero loses ten minutes and makes no check). A Handle Animal or Persuasion check also works (difficulty 10 on Easy, 13 on Normal, 15 on Hard). A cat settled with the kipper or the warm lap is **won over**: she follows the party to the bedside door and watches with interest, and takes no part in any fight.

**Ways on:**

- The door crack at {S('Heron C5')}, into the bedside.
- Back through the door crack at {S('Raven C5')} to the scullery.
- The giant's front door (Raven's west doorway, at {S('Raven A3')}): a gap underneath, out to the lane. A second way out of the house.

**To find** (offer these as search options, mixed with red herrings of your own):

- Under the kitchen table: a giant's dropped button, and beside it card 25, Potion of climbing (a thimble of the giant's ladder polish).
- The coal scuttle: soot, and sooty footprints the size of a child's, going towards the bedside. The hooded ones came this way.
- Under the stove, once the cat is beaten or won over: her old collar, with a silver bell on it (see Loot).
- The counter: the giant's supper plate, a crust like a boulder, and card 24, Smoke pellet (a pinch of his pipe tobacco).

### A5. The bedside (Wren; Ground)

**Lay:** Wren below Heron.

A bedroom the size of a barn. Grumbold's bed fills the whole south wall, above and beyond the tile: he is far too big for a token. His snores shake the floor. By the bed is a low stool, and on it the stone glows like a little moon (the Special token on Wren C4). **F2 happens here.**

**Ways on:**

- Back through the door crack at Wren C1 to the kitchen.

**To find** (offer these as search options, mixed with red herrings of your own):

- The stool: the shard (see The shard).
- Sister Gloam's satchel, once she is beaten: 12 gold, and card 26, Potion of resistance.
- A follower's pocket, once F2 is over: card 22, Flask of oil (for the black lantern, which is now cracked and useless).
- Grumbold's slippers: warm, and very large. Nothing useful.

**Settling Grumbold.** Grumbold cannot sleep without a light: the nights have grown so long that he is afraid of the dark. If the shard is taken and nothing is left in its place, he wakes within the minute, groping at the stool, and begins to wail. Any one of these settles him for good, asleep or awake, with no check: leaving another light on the stool that never goes out (the mice's jar of glow-worms, or any light the party owns that does not burn down); or a hero telling him the truth about the stone and the lantern, kindly (a proper conversation, and he gives it gladly: "If it keeps the dark off everybody, you'd better have it"). A lullaby, a story or a promise also works, with a Persuasion or Performance check (difficulty 10 on Easy, 13 on Normal, 15 on Hard). Anything a player thinks of that would comfort a frightened giant should be given a fair chance.

## Links between levels

- Trapdoor 1: down on Owl A4, up on Eel C2.

## The shard

The shard is the Special token on the stool, Wren C4. Grumbold found it in his turnip field in the autumn. Nobody in the house knows what it is except Sister Gloam. A hero picks it up as an action (see F2), and from then on that hero carries it: say who.

- **Where it goes when the mission ends:** home to the Lantern Tavern with the party, where it goes into the lantern frame (campaign page, The shard goes home). Never write it on a hero's card or list it as a card.
- **What the save says:** one more in "Shards home", and nothing among any hero's cards or story items.
- **At step 2.4b** the thing on the stool is the stolen lantern with every shard in it, not a single shard: the hooded ones hid it here, in the one house nobody would search. Everything else is the same.

## Twist

Grumbold is not guarding the stone. He would give it to anyone who asked nicely and left him a light. The heroes can win this mission without stealing anything at all. Sister Gloam knows that too, and has no intention of asking.

## Exits and rewards

| Exit | What happens | Reward |
|---|---|---|
| Win | The heroes leave the house with the shard before the cock crows, and Grumbold is settled: asleep, or awake and content. The mice have their pantry back. | 25 gold each |
| Partial | The heroes leave with the shard, but Grumbold is awake and wailing in the dark, and half the valley hears him. Or they leave with it after the cock has crowed, dodging his feet. | 12 gold each |
| Lose | The party is beaten in a fight, or gives up. The hooded ones wrap the stone in their black cloth and go back up the chimney. The heroes wake in the turnip field at dawn. | Nothing |

On Easy the campaign table brings the shard home even on a loss. Tell it like this: as the hooded ones climb the chimney, Grumbold wakes, sees his light going up the flue, and shakes the chimney until it falls out again. He finds the heroes in his turnips at dawn and presses it on them: "It's no good to me now. They'll only come back for it."

Example win speech: "Congratulations! You crossed a giant's kitchen, sent Old Gnash packing and stood up to the hooded ones at the bedside. Grumbold is snoring again with a new light beside him, and the mice are dancing on the cheese. That's a win."

Found gold on this map comes only from the To find lists. Any card a hero takes is a printed card by number; give the usual instructions (section 8c of the DM file).

## Loot

Everything worth carrying on this map, by area. Values are what a hero gets for selling it to the trader. Gold and cards come only from the To find lists.

| Area | Find | Value |
|---|---|---|
| A1 | 6 gold, the giant's penny | - |
| A2 | 12 gold, the thimble crown (after F1) | - |
| A2 | Card 14, Healing potion (after F1) | 5 |
| A2 | Card 22, Flask of oil (after F1) | 1 |
| A2 | Card 23, Flash powder | 3 |
| A3 | 10 gold, the mice's thanks | - |
| A4 | Card 25, Potion of climbing | 3 |
| A4 | Card 24, Smoke pellet | 2 |
| A4 | The map's own kit find (one of the mission's finds): The cat's bell (blank card) | 18 |
| A5 | 12 gold, Sister Gloam's satchel (after F2) | - |
| A5 | Card 26, Potion of resistance (after F2) | 6 |
| A5 | Card 22, Flask of oil (after F2) | 1 |

**Rarest find: The cat's bell.** Under the stove, once Marmalade is beaten or won over: her old collar, with a small silver bell on it, unknown until identified. It goes on a blank card as an unknown item: the hero writes only "Unknown" and what it looks like ("Unknown silver bell"), with no effect and no value. Once identified (by the trader for 10 gold, by Sereth or Corin with an Arcana check, difficulty 13, outside a fight, or by Alchemist's nose for a liquid), they write the true name, the effect and the value: **The cat's bell.** Worn, magic. Once a mission, a bonus action: ring it, and one foe within 6 squares must look at you. Its next attack has disadvantage, and it cannot attack anyone but you until the end of its next turn. **Value 18.** An unknown item can't be used until it's identified.

## Mission information (for sale before the mission)

Four pieces of information about this mission, sold by the trader for 10 gold each, while this mission is one of the choices. The party can buy at most three of the four. Read the line as written, in the trader's voice (Mrs Bramble at the Lantern Tavern).

1. **The opponent.** The giant's no trouble, bless him. But there are rats in his scullery that think they own the place, and I've heard hooded folk were asking the way to his house. Expect two fights.
2. **The challenge.** You'll be the size of mice in there, and there's a cat. Go quietly across that kitchen, and don't make a racket by the bed: a giant's hand comes down hard.
3. **A hint.** That giant has never once slept in the dark, so think on that before you take anything from his bedside. And make friends with the mice: they know that cat better than anyone.
4. **The rarest find.** That cat lost her collar years ago, somewhere under the stove. They say the bell on it could turn any head in a room.

## The longer nights

Grumbold keeps the stone by his bed because the nights have grown too long for him. Queen Brie says the glow-worms are tired: "They used to rest at dawn, and now dawn takes so long to come."

## Kit check

Tiles used: Wolf (tile 10), Hawk (tile 6), Owl (tile 2), Eel (tile 12), Raven (tile 1), Heron (tile 5), Wren (tile 3). 7 faces, each from a different tile.

Levels: Ground and Cellar only. Links: Trapdoor 1 only. No stairs, ladders or shafts.

Most foes on the board at once: 6 (4 heroes). Tokens needed: M1 and M2 for the mice, boss token B1 for the cat, a Special token for the shard, Trapdoor 1 down and up, the Cellar level card, then up to 6 foe tokens. Furnishings: 2 Crates, 2 Barrels, a Cauldron and a Table.

Every square named for a token, a find or a fight has been checked against the printed tiles by the build script.

## App

For the Lantern Table app's screens, which read it through the game server. Lantern never reads this section out and never uses anything in it. Keep it free of secrets: players see it before they choose.

- **Title:** The Giant's Pantry
- **Type:** Get
- **Audience:** Young family
- **Style:** Stealth and comedy
- **Length:** about 60 minutes
- **In a few words:** creep through a sleeping giant's pantry
- **Description:** A giant found a glowing stone in his turnip field and keeps it by his bed as a nightlight. In his house you are no bigger than mice, and there are rats in the pantry and a cat by the stove.
- **Reward:** 25 gold each, and the shard
"""
assert "—" not in M
open(f"{ROOT}/maps/giants-pantry.md", "w").write(M)

# ---------------------------------------------------------------- report
print("squares checked:", len(USED), "| map file:", len(M), "chars")
for (l, h), st in pages.items():
    print(f"level {l}, {h} heroes: rows", {f: len(r) for f, r in st.items()}, "range", {f: (r[0][0], r[-1][0]) for f, r in st.items()})
for h in (3, 4):
    for f in ('F1', 'F2', 'F3'):
        r = row_for(2, h, f, 700); print(f"L2 {h}h {f} at 700 -> row {r[0]}: {r[1]}")

# ---------------------------------------------------------------- expected builds for play tests
names = {'F1': "F1. The rats in the scullery", 'F2': "F2. The hooded ones at the bedside", 'F3': "F3. Marmalade the cat (optional)"}
E = ["# Expected builds: The Giant's Pantry, level 2", "", "What Lantern should set up at each party rating (row at or below, then extra hit points).", ""]
for heroes in (3, 4):
    for R in (700, 1100, 1450):
        E += [f"## {heroes} heroes, party rating {R}", ""]
        for f in ('F1', 'F2', 'F3'):
            r = row_for(2, heroes, f, R); extra = max(0, round((R - r[0]) / r[3]))
            E.append(f"- **{names[f]}:** row {r[0]}: {r[1]}. Extra hit points: {extra}, on {r[2]}.")
        E.append("")
E += ["## Other things to check on this map", "",
 "- F1 happens in the scullery the moment the party comes in under the back door, on every route. Old Gnash on Hawk C3; rats on Hawk B2, D2, A3, E3, C1 in that order; heroes on Hawk C5, B5, D5, A5.",
 "- F2 happens at the bedside the moment the first hero comes through the door crack. Sister Gloam on Wren C3; followers on Wren B3, D3, B4, D4, A3 in that order; the shard is a Special token on Wren C4; heroes on Wren C1, B1, D1, A1.",
 "- Sister Gloam lifts the black lantern on her first turn as story only: it gives no advantage and changes no roll.",
 "- No foe flees or gives up by the map's own rules. Followers and rats fight on when their leader falls. (In Adventure mode a player's clever idea may still take foes out: the Adventure play page.)",
 "- Every foe is on the board at the start of each fight: no reinforcements at any rating.",
 "- Grumbold stirs: Lantern counts loud rounds in F2. First: he mutters, and Lantern warns. Second: his hand sweeps Wren B4, C4 and D4 (dexterity save 11, or 1d6 and prone). Third: he wakes, does not fight, and must be settled.",
 "- Picking up the shard is an action with no check, and does not end the fight.",
 "- The cat: boss token B1 on Heron B2. Crossing the kitchen is a Stealth check for each hero (10 on Easy, 12 on Normal, 14 on Hard); two or more failures wake her. The kipper skin, the mice's decoy or a warm lap settle her with no check. F3 only if she wakes and is not settled, or is attacked, and Lantern warns first.",
 "- Grumbold is never fought and has no token. Taking the shard and leaving no light wakes him; a light that never goes out, or the truth told kindly, settles him with no check.",
 "- Nobody dies: beaten rats scurry off, beaten hooded ones are tied up.",
 "- The clock: no limit on Easy; ten to five on Normal; four on Hard. The game opens at one in the morning.",
 "- Levels: Ground and Cellar only. Links: Trapdoor 1 only (down on Owl A4, up on Eel C2). Lantern never asks for stairs, a ladder, a shaft or an upper level.",
 "- Loot: 40 gold and 7 one-use cards on the map; the cat's bell is one of the mission's kit finds and is unknown until identified.",
 "- End of mission at step 2.1: the shard goes home to the Lantern Tavern and into the lantern frame; the save says Shards home: 2 (for a party that had 1), lists the shard on no hero, marks a level-up to level 3 as still to apply, and gives the next step as 2.2.",
 "- On Easy the shard comes home even on a loss, told as the map's Exits section says."]
open(f"{ROOT}/tests/expected-pantry.md", "w").write("\n".join(E) + "\n")
print("expected-pantry.md written")
