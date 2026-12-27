# The Ridge (step 1.3, the short hard road), 24 Dec 2026.
# The traverse is four tiles in a row: Bear, Goat, Otter, Badger. F1 is on its last two: the party has reached Otter
# (tile 3) when the rock-hurlers show themselves on Badger's Raised outcrop. F2: the shard-hunters in the notch (Bat).
# F3: Old Shrike in the eyrie (Bear, laid on its own); her table hit points are the damage dealt before the hunters'
# arrow drops her at a quarter of her health.
import mapsim as M, plainmap as P
F = P.FACES
b1 = M.Board([('Otter', 1, 1), ('Badger', 6, 1)], F, open_joins=True); n1 = lambda q: b1.name({'Otter': (1, 1), 'Badger': (6, 1)}, q)
b2 = M.Board([('Bat', 1, 1)], F); n2 = lambda q: b2.name({'Bat': (1, 1)}, q)
b3 = M.Board([('Bear', 1, 1)], F); n3 = lambda q: b3.name({'Bear': (1, 1)}, q)
MAP = {'F1': dict(title='The rock-hurlers on the traverse', role='main', leader='Old Flint', minion=('rock-hurler', 'rock-hurlers'), board=b1,
                  minion_kind=dict(range=12), leader_range=1, traps=4,
                  foes=[n1(q) for q in ('Badger C2', 'Badger D1', 'Badger E1', 'Badger D2', 'Badger E2', 'Badger C1', 'Badger E3')],
                  heroes=[n1(q) for q in ('Otter A2', 'Otter A1', 'Otter B2', 'Otter B1')],
                  # riddle not solved: a surprise volley as the hurlers stand up, one rock each (about 4) at random heroes, DEX save 12 or 2d6
                  hazards=[dict(p=0.6, save=12, ability='dex', dmg=(2, 6, 0), each=False) for _ in range(4)]),
       'F2': dict(title='The shard-hunters in the notch', role='climax', leader='the Hunt-Warden', minion=('hooded hunter', 'hooded hunters'), board=b2,
                  minion_kind=[dict(range=12), None], traps=1,
                  foes=[n2(q) for q in ('Bat C4', 'Bat B5', 'Bat D5', 'Bat B4', 'Bat C5', 'Bat A3', 'Bat E3')],
                  heroes=[n2(q) for q in ('Bat D1', 'Bat C2', 'Bat E2', 'Bat D2')]),
       'F3': dict(title='Old Shrike in the eyrie', role='optional', leader='Old Shrike', minion=None, board=b3, traps=0,
                  foes=[n3('Bear C3')], heroes=[n3(q) for q in ('Bear C1', 'Bear D1', 'Bear D2', 'Bear C2')])}
# Riddle solved (about 4 tables in 10): they know the hurlers are there and creep along the bank to Otter C-D first.
MAP['F1']['variants'] = [(0.4, b1, [n1(q) for q in ('Otter D2', 'Otter C2', 'Otter D1', 'Otter C1')], None, None)]
MAP['F2']['kind'] = 'talk'
