import mapsim as M, plainmap as P
F = P.FACES
b1 = M.Board([('Stag', 1, 1)], F); n1 = lambda q: b1.name({'Stag': (1, 1)}, q)
b2 = M.Board([('Lynx', 1, 1)], F); n2 = lambda q: b2.name({'Lynx': (1, 1)}, q)
b3 = M.Board([('Otter', 1, 1)], F); n3 = lambda q: b3.name({'Otter': (1, 1)}, q)
MAP = {'F1': dict(title='The dusk moths at Brackwater', role='main', leader='Old Dusk', minion=('dusk moth', 'dusk moths'), board=b1, traps=1,
                  foes=[n1(q) for q in ('Stag C5', 'Stag B5', 'Stag D5', 'Stag E5', 'Stag C4', 'Stag B4', 'Stag A4')],
                  heroes=[n1(q) for q in ('Stag C1', 'Stag B2', 'Stag C2', 'Stag D2')]),
       'F2': dict(title='The hounds in Lamp Lane', role='climax', leader='the hound-keeper', minion=('shadow hound', 'shadow hounds'), board=b2, traps=3,
                  foes=[n2(q) for q in ('Lynx C5', 'Lynx B5', 'Lynx D5', 'Lynx B4', 'Lynx D4', 'Lynx C4', 'Lynx A3')],
                  heroes=[n2(q) for q in ('Lynx B1', 'Lynx C1', 'Lynx D1', 'Lynx C2')]),
       'F3': dict(title='Mossback the bridge troll', role='optional', leader='Mossback', minion=None, board=b3, traps=1,
                  foes=[n3('Otter C4')], heroes=[n3(q) for q in ('Otter C2', 'Otter B2', 'Otter D2', 'Otter C1')])}
