import mapsim as M, plainmap as P
F = P.FACES
def B(face):
    b = M.Board([(face, 1, 1)], F); return b, (lambda q: b.name({face: (1, 1)}, q))
b1, n1 = B('Otter'); b2, n2 = B('Heron'); b3, n3 = B('Hawk')
MAP = {'F1': dict(title='Captain Nibblesworth comes ashore', role='main', leader='Captain Nibblesworth', minion=('pirate gang', 'pirate gangs'), board=b1,
                  minion_kind=[None, dict(range=8)], traps=2,
                  foes=[n1(q) for q in ('Otter C3', 'Otter B3', 'Otter C4', 'Otter D3', 'Otter C5', 'Otter A3', 'Otter E3')],
                  heroes=[n1(q) for q in ('Otter A1', 'Otter B1', 'Otter C1', 'Otter D1')]),
       'F2': dict(title='Miller Grout at the sluice', role='climax', leader='Miller Grout', minion=('mill hand', 'mill hands'), board=b2, traps=1,
                  foes=[n2(q) for q in ('Heron E3', 'Heron D2', 'Heron D4', 'Heron E2', 'Heron E4', 'Heron D5', 'Heron C4')],
                  heroes=[n2(q) for q in ('Heron A2', 'Heron A3', 'Heron A4', 'Heron B2')]),
       'F3': dict(title='Mangle, the mill dog', role='optional', leader='Mangle', minion=None, board=b3, traps=1,
                  foes=[n3('Hawk C4')], heroes=[n3(q) for q in ('Hawk B1', 'Hawk C1', 'Hawk D1', 'Hawk C2')])}
# 23 Dec: F3 Mangle asleep on the hatch.
MAP['F3']['asleep'] = True
