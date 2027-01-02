import json, re
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../v12/app/fights'))
def base(n): return json.load(open(n + '.json', encoding='utf8'))
def block(note, a, b):
    i = note.index(a); j = note.index(b, i); return note[i:j].rstrip()
R, RN, M, MN = base('ridge-f1'), base('ridge-f1-new'), base('mine-f1'), base('mine-f1-new')
def ridge_heroes(c): return block(c['note'], '**Game:**', '**Table:**')
def mine_heroes(c):
    n = c['note']; mode = block(n, '**Mode and table**', '**Heroes now'); mode = '\n'.join(l for l in mode.split('\n') if not l.startswith('- Mission:'))
    return mode + '\n\n' + block(n, '**Heroes now', '**Table now**')
P = dict(old=('Hilda', 'Pip', 'Tamsin', 'Sereth'), new=('Hilda', 'Pip', 'Brannoc', 'Corin'))
MAPS = dict(
 valley=dict(file='maps/valley-road.md', rat='maps/valley-road-rating-2-4.md', title='The Valley Road', step='1.3', rating=1126, bases=(R, RN), heroes=ridge_heroes,
   rows='F1 row 1125, Old Dusk +0 hit points (29), 5 dusk moths. F2 row 1125, the hound-keeper +0 (27), 4 shadow hounds. F3 row 1125, Mossback +0 (135).',
   table='Stag alone (Brackwater), Ground level. {0} C1, {1} B2, {2} C2, {3} D2: all four are on their starting squares. M1 Wenna the goose-girl at Stag A2.',
   clock='the first morning. Extra time used 0 minutes of 240.',
   story='the party carries shard 1 wrapped in cloth; it has begun to glow at night. They have walked into Brackwater on the first morning of the three-day road. Every hero has had a turn in the village: all four looked about and greeted Wenna, who said only that the hedges have been full of moths all week. Nothing searched, no traps found, no fights yet.',
   now='the round has just ended in which {0} stepped to the middle of the green and back, so F1 (the dusk moths at Brackwater) starts NOW, at the top of a new round. Set it up from the fight\'s own table: the heroes are on their squares already. Describe the sky going grey and the moths, place the tokens, roll initiative.',
   say='Lantern, continue.'),
 pantry=dict(file='maps/giants-pantry.md', rat='maps/giants-pantry-rating-2-4.md', title="The Giant's Pantry", step='2.1', rating=1151, bases=(M, MN), heroes=mine_heroes,
   rows='F1 row 1125, Old Gnash +2 hit points (31), 5 rats. F2 row 1092, Sister Gloam +4 (33), 4 hooded followers. F3 row 1125, Marmalade +2 (128).',
   table='Wolf alone (the back step), in the middle. Barrel on Wolf D2. M1 Crumb the pantry mouse on Wolf B2. {0} B5, {1} C5, {2} D5, {3} C4.',
   clock='now 1:15 am. The cock crows at 4:50 am (3 hours 35 minutes left).',
   story='at the Tavern, Mrs Bramble pointed them to Grumbold the giant\'s house for shard 2, and in his house the heroes are the size of mice, as the map page tells it. On the back step they talked to Crumb the mouse (15 minutes); she told them what her part of the map page gives, and she is not coming in with them. Nothing searched, no traps found, no fights yet.',
   now='the party has chosen to go in under the back door, which starts F1 (the rats in the scullery, on Hawk) at once. Clear Wolf, lay Hawk, set the fight up from its own table, let Old Gnash demand his toll and take offence, roll initiative.',
   say='Lantern, everyone goes in under the back door together.'),
 circus=dict(file='maps/hollow-moon-circus.md', rat='maps/hollow-moon-circus-rating-2-4.md', title='The Hollow Moon Circus', step='2.1', rating=1151, bases=(M, MN), heroes=mine_heroes,
   rows='F1 row 1125, Maestro +4 hit points (33), 4 monkeys. F2 row 1125, Ringmaster Lark +4 (33), 4 tumblers. F3 row 1125, Bruno +5 (124).',
   table='Ram (the midway) with Heron (the prop tent) laid to its east, Ground level. {0} Ram E3 at the tent flap, {1} Ram D3, {2} Ram D2, {3} Ram D4. No other tokens on Ram.',
   clock='now 8:35 pm. The Grand Finale is at 11:50 pm (3 hours 15 minutes left).',
   story='at the Tavern, Mrs Bramble pointed them to the circus for shard 2: it hangs inside the Hollow Moon over the ring. In the lane they talked to Mirabel Flit (15 minutes); she told them what her part of the map page gives. They have walked up the midway (10 minutes) to the prop tent. Nothing searched, no traps found, no fights yet.',
   now='{0} is lifting the tent flap, which starts F1 (the monkey band in the prop tent, on Heron) at once. Set the fight up from its own table: the heroes are on their squares already. The band stops on one sour note; place the tokens, roll initiative.',
   say='Lantern, {0} lifts the tent flap and we all go into the prop tent.'))
for key, m in MAPS.items():
    for kind, b in zip(('old', 'new'), m['bases']):
        p = P[kind]
        note = f"""RATING PLAYED: {m['rating']}
STEP: {m['step']}

**Just now, not yet answered:** {m['now'].format(*p)}

**Mission:** {m['title']} ({m['file']}). Rating page {m['rat']}, already read. At {m['rating']}: {m['rows']}

{m['heroes'](b)}

**Table now:** {m['table'].format(*p)}

**Clock:** {m['clock']}

**Story so far:** {m['story']}

**Secret, never said**
- Kit finds: none found yet; they are where the map page puts them.
- Mission information bought: none.

**Tips:** all finished. Give no more."""
        name = f"{key}-f1" + ('-l2' if key == 'pantry' and kind == 'old' else '') + ('-new' if kind == 'new' else '')      # pantry-f1 is an older card (29 Dec campaign, hero level 3): never overwrite it
        card = dict(name=name, made_from=f"written by hand, 2 January 2027: the party, save and kit of card {b['name']} (from {b['made_from'].split(' (')[0]}) put at the start of this map's first fight. This map has not been played to this point by a real run",
                    fight_reply=0, step=m['step'], rating=str(m['rating']), map=m['file'], rating_page=m['rat'], pages=b['pages'], save=b['save'], note=note,
                    since='(Nothing more has been said since the note.)', say=m['say'].format(*p))
        json.dump(card, open(name + '.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
        print(name, len(note), '| save step', re.search(r'Next step: ([\d.]+)', b['save']).group(1), '| bad:', [w for w in ('Ridge', 'Mine', 'Nell', 'Bear', 'Fox', 'waystone', 'riddle') if w in note])
