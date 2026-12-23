import mapsim as M, plainmap as P
F = P.FACES
b1 = M.Board([('Stag', 1, 1)], F); n1 = lambda q: b1.name({'Stag': (1, 1)}, q)
b2 = M.Board([('Eel', 1, 1)], F); n2 = lambda q: b2.name({'Eel': (1, 1)}, q)
b3 = M.Board([('Hawk', 1, 1)], F); n3 = lambda q: b3.name({'Hawk': (1, 1)}, q)
MAP = {'F1': dict(title='Grabbit and the snatch gang', role='main', leader='Grabbit', minion=('goblin', 'goblins'), board=b1,
                  minion_kind=[None, dict(range=12)], traps=2,
                  foes=[n1(q) for q in ('Stag C4', 'Stag B4', 'Stag D4', 'Stag A4', 'Stag E4', 'Stag B5', 'Stag D5')],
                  heroes=[n1(q) for q in ('Stag C1', 'Stag B2', 'Stag D2', 'Stag C2')]),
       'F2': dict(title='Queen Nettlequick holds court', role='climax', leader='Queen Nettlequick', minion=('goblin', 'goblins'), board=b2, traps=1,
                  foes=[n2(q) for q in ('Eel C4', 'Eel B4', 'Eel D4', 'Eel C5', 'Eel B5', 'Eel D5', 'Eel A4')],
                  heroes=[n2(q) for q in ('Eel B1', 'Eel C1', 'Eel D1', 'Eel C2')]),
       'F3': dict(title='Old Gobblechops in the pit', role='optional', leader='Old Gobblechops', minion=None, board=b3, traps=1,
                  foes=[n3('Hawk C4')], heroes=[n3(q) for q in ('Hawk B1', 'Hawk C1', 'Hawk D1', 'Hawk C2')])}
# 23 Dec: starts. F2 by the cave mouth or up the ladder from the tunnel; talk-triggered. F3 toad asleep.
MAP['F2']['kind'] = 'talk'
MAP['F2']['variants'] = [(0.5, b2, [n2(q) for q in ('Eel A2', 'Eel B2', 'Eel A3', 'Eel B3')], None, None)]
MAP['F3']['asleep'] = True
