# Standard test saves for steps 2.1, 2.2, 2.3 and a 2.5 save with the Map Shop unplayed. Kit card for card to loadout.py.
import re, sys
B = '/tmp/claude-0/-home-claude/91db5ffd-1234-5438-a360-8d094f75930a/scratchpad/build/'; D = '/home/claude/lt-level1/dev/tests/saves/'
def sub(s, old, new, n=1):
    assert s.count(old) == n, ('count', s.count(old), old[:100]); return s.replace(old, new)
def hero_block(s, nm):
    i = s.index(f'\n{nm} '); j = min([s.index(f'\n{o} ', i + 1) for o in ('Hilda', 'Pip', 'Tamsin', 'Sereth') if f'\n{o} ' in s[i + 1:]] + [s.index('\nParty story items')]); return i, j
def set_hero(s, nm, ac, equip, blanks):
    i, j = hero_block(s, nm); h = s[i:j]
    h = re.sub(r'HP \d+ / max (\d+) \| AC \d+', lambda m: f'HP {m.group(1)} / max {m.group(1)} | AC {ac}', h)
    h = re.sub(r'Gold \d+ \| Fate tokens: \d+', 'Gold 15 | Fate tokens: 3', h)
    h = re.sub(r'(\d+) in all, \d+ left', r'\1 in all, \1 left', h)
    h = re.sub(r' \((?:used this mission|both used this mission|used on [^)]*this mission)\)', '', h)
    h = h.replace('; all three used this mission)', ')')
    h = re.sub(r'  Equipment: .*', '  Equipment: ' + equip, h); h = re.sub(r'  Blank cards: .*', '  Blank cards: ' + blanks, h)
    return s[:i] + h + s[j:]
SHIELD1 = '40 Plus 1 shield. Off hand, magic. Plus 3 armour class. Value 20.'; RING = '51 Ring of Protection. Worn, magic. Plus 1 armour class and plus 1 to every save. Value 20.'
STUD = '43 Studded leather. Armour. Armour class 12 plus dexterity. Value 13.'; WMM = '52 Wand of magic missiles. Magic. Three charges, back each mission: Magic Missile without a slot. Charges: 3. Value 25.'
HOLY = '12 Holy symbol, written on it: Sacred Flame plus 1 damage, range 18. Value 15 (worn)'; WAND = '15 Wand, written on it: Fire Bolt plus 1 damage. Value 15 (main hand)'
ROBES = '16 Robes, written on it: Plus 1 armour. Value 20 (worn)'; HAMMER = '6 Warhammer, written on it: plus 1 to hit. Value 24 (main hand)'
def kit(s, step):
    if step == '2.1':
        s = set_hero(s, 'Hilda', 18, f'{HAMMER}; 7 Shield (off hand); 8 Chain mail (armour); 9 Handaxe x2 (carried); 14 Healing potion x2 (carried); 22 Flask of oil (carried)', 'none')
        s = set_hero(s, 'Pip', 17, f'10 Mace (main hand); 7 Shield (off hand); 11 Scale mail (armour); {HOLY}; 13 Healer\'s kit (carried); 14 Healing potion x2 (carried)', 'none')
        s = set_hero(s, 'Tamsin', 15, '32 Longbow, written on it: Barbed arrows. Plus 1 damage. Value 25 (both hands); 43 Studded leather (armour); 1 Shortsword x2 (carried); 14 Healing potion x2 (carried); 19 Alchemist\'s fire (carried)', STUD)
        s = set_hero(s, 'Sereth', 13, f'{WAND}; 2 Dagger (off hand); {ROBES}; 14 Healing potion (carried)', 'none')
        held = '43'
    else:
        ring = step == '2.3'
        s = set_hero(s, 'Hilda', 20 if ring else 19, f'{HAMMER}; 40 Plus 1 shield (off hand); 8 Chain mail (armour); ' + ('51 Ring of Protection (worn); ' if ring else '') + '9 Handaxe x2 (carried); 14 Healing potion x2 (carried)', SHIELD1 + (' | ' + RING if ring else ''))
        s = set_hero(s, 'Pip', 17, f'10 Mace (main hand); 7 Shield (off hand); 11 Scale mail (armour); {HOLY}; 13 Healer\'s kit (carried); 14 Healing potion x2 (carried); 20 Holy water (carried)', 'none')
        s = set_hero(s, 'Tamsin', 15, '32 Longbow, written on it: Barbed arrows. Plus 1 damage. Plus 1 to hit and damage, magic. Value 45 (both hands); 43 Studded leather (armour); 1 Shortsword x2 (carried); 14 Healing potion x2 (carried); 19 Alchemist\'s fire (carried)', STUD)
        s = set_hero(s, 'Sereth', 13, f'{WAND}; 2 Dagger (off hand); {ROBES}; ' + ('52 Wand of magic missiles, Charges: 3 (carried); ' if ring else '') + '14 Healing potion x2 (carried); 24 Smoke pellet (carried)', WMM if ring else 'none')
        if not ring:   # no Ring at 2.2: Hilda's saves 1 lower
            s = sub(s, 'saves STR +6, DEX +2, CON +5, INT +0, WIS +2, CHA +1 (with card 51 worn)', 'saves STR +5, DEX +1, CON +4, INT -1, WIS +1, CHA +0')
        held = '40, 43' + (', 51, 52' if ring else '')
    s = re.sub(r'Blank card numbers used: .*', f'Blank card numbers used: 40 to 59 (held now: {held}; the others were sold and wiped)', s)
    return re.sub(r'Group: .*', 'Group: Groups including younger children', s, count=1)
MINE = ["; King Grubb the Ninth, the Mole King (delighted with his swap, crown restored); Digby, foreman of the Mole King's miners; Nell the mole, lookout at the mine mouth",
        "; Old Clatter and his rock beetles (beaten, sent home); Old Slurp the water worm (lured away with pasties, never fought); Brother Cinder and his hooded diggers (beaten, tied up in miner's rope)",
        " | The Mole King's Mine - Brother Cinder with a cold black lantern that dims every light, and his hooded diggers (\"The light goes out tonight\"; beaten: \"You can't keep the light. Not for ever.\")",
        " | In the Mole King's Mine, the deep seam has gone cold, the glow-worms dim earlier every evening, and King Grubb says it is darker than it used to be"]
SHOP = ["; Mistress Quill the mapmaker and her three maps (the Sea Chart, the Mountain Map and the Forest Map); Pip-Squeak, the shop cat",
        "; the Big Scribble and the Scribble Gang (rubbed out); Sister Smudge and her wax golems (beaten, the golems melted); the painted sea serpent (lured off with a paper ship, never fought)",
        " | The Talking Map Shop - Sister Smudge with a cold black lantern, in through the attic skylight (\"Not yet. Let it see the dark first\"; beaten: \"Maps can be redrawn. The dark can wait.\")",
        " | In the Talking Map Shop, the Sea Chart says the tides have gone lazy this year, as if the moon can't be bothered"]
def drop_story(s, lines, optional=False):
    for x in lines:
        if optional and x not in s: continue
        s = sub(s, x, '')
    return s
def shop_out(s):
    s = drop_story(s, SHOP)
    s = re.sub(r'  Story items: the Sea Chart\'s and the Mountain Map\'s clues', '  Story items: none', s)
    s = s.replace('; the Forest Map\'s clue', '').replace("  Story items: Mistress Quill's grandfather's brass compass (always points to her shop)", '  Story items: none')
    return s.replace(' The Talking Map Shop;', '')
k6 = open(B + 'K6M_save.txt').read(); k4 = open(B + 'K4M_save.txt').read()
# 2.1, from K4M (start of 2.1)
s21 = kit(k4, '2.1'); s21 = re.sub(r'Party rating: \d+ \| Starting rating: \d+', 'Party rating: 1000 | Starting rating: 1000', s21)
s21 = re.sub(r'Last map scores: .*', 'Last map scores: none (standard test save)', s21); s21 = re.sub(r'Next adventures: .*', 'Next adventures: none chosen (the test file names the map)', s21)
s21 = re.sub(r'^Game: .*$', 'Game: Standard test save, campaign step 2.1 (from the K4M save; kit set card for card to the standard test loadout, 27 December 2026)', s21, flags=re.M)
# 2.3, from K6M (start of 2.3): 2.1 becomes a mission with no map yet, so the Mine can be offered
s23 = kit(k6, '2.3')
s23 = sub(s23, "2.1 The Mole King's Mine (maps/mole-kings-mine.md) - win", "2.1 The Hollow Moon Circus (no map yet) - win")
s23 = sub(s23, "2.1 longbow (Hilda), found, Bag of Holding (Old Slurp's wallow), found", "2.1 longbow (Hilda), found, Bag of Holding, found")
s23 = drop_story(s23, MINE); s23 = s23.replace(" The Mole King's Mine;", '')
for t in ('Party rating', 'Last map', 'Next adv'): pass
s23 = re.sub(r'Party rating: \d+ \| Starting rating: \d+', 'Party rating: 1000 | Starting rating: 1000', s23)
s23 = re.sub(r'Last map scores: .*', 'Last map scores: none (standard test save)', s23); s23 = re.sub(r'Next adventures: .*', 'Next adventures: none chosen (the test file names the map)', s23)
s23 = re.sub(r'^Game: .*$', 'Game: Standard test save, campaign step 2.3 (from the K6M save; kit set card for card to the standard test loadout; 2.1 estimated as a mission with no map yet, so every map can be offered; 27 December 2026)', s23, flags=re.M)
# 2.2, from the 2.3 save: the 2.2 mission taken out (the save is the start of 2.2), heroes already at hero level 3
s22 = kit(k6, '2.2'); s22 = sub(s22, "2.1 The Mole King's Mine (maps/mole-kings-mine.md) - win", "2.1 The Hollow Moon Circus (no map yet) - win")
s22 = sub(s22, "2.1 longbow (Hilda), found, Bag of Holding (Old Slurp's wallow), found", "2.1 longbow (Hilda), found, Bag of Holding, found")
s22 = drop_story(s22, MINE); s22 = s22.replace(" The Mole King's Mine;", ''); s22 = shop_out(s22)
s22 = sub(s22, " | 2.2 The Talking Map Shop (maps/talking-map-shop.md) - win", "")
s22 = re.sub(r' \| 2\.2 [^|\n]*(?=\n)', '', s22, count=1) if '| 2.2 ' in s22.split('Kit finds:')[1].split('\n')[0] else s22
s22 = sub(s22, "Next campaign step: 2.3 | Week: 6", "Next campaign step: 2.2 | Week: 5")
s22 = re.sub(r'Party rating: \d+ \| Starting rating: \d+', 'Party rating: 1000 | Starting rating: 1000', s22)
s22 = re.sub(r'Last map scores: .*', 'Last map scores: none (standard test save)', s22); s22 = re.sub(r'Next adventures: .*', 'Next adventures: none chosen (the test file names the map)', s22)
s22 = re.sub(r'^Game: .*$', 'Game: Standard test save, campaign step 2.2 (from the K6M save, heroes at hero level 3; kit set card for card to the standard test loadout; 2.1 estimated as a mission with no map yet, and the 2.2 mission taken out; 27 December 2026)', s22, flags=re.M)
# 2.5 with the Map Shop unplayed: 2.2 becomes a locate mission with no map yet
s25 = open(D + 'standard-2.5.txt').read(); s25 = shop_out(s25)
s25 = sub(s25, "2.2 The Talking Map Shop (maps/talking-map-shop.md) - win", "2.2 The Owl Post Riddle (no map yet) - win")
s25 = sub(s25, "2.2 masterwork mace (Pip), found, spell scroll level 2 (Sereth, the drying rack), missed, Ring of Protection (the sea chest), found", "2.2 masterwork mace (Pip), found, spell scroll level 2 (Sereth), missed, Ring of Protection, found")
s25 = re.sub(r'Group: .*', 'Group: Groups including younger children', s25, count=1)
s25 = re.sub(r'^Game: .*$', 'Game: Standard test save, campaign step 2.5 (kit set card for card to the standard test loadout; 2.2 estimated as a mission with no map yet, so the Talking Map Shop can be offered; 27 December 2026)', s25, flags=re.M)
for nm, t in (('standard-2.1.txt', s21), ('standard-2.2.txt', s22), ('standard-2.3.txt', s23), ('standard-2.5-mapshop.txt', s25)): open(B + nm, 'w').write(t)
print('ok')
