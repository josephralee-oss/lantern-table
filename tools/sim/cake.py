import mapsim as M, plainmap as P
F = P.FACES
def B(face):
    b = M.Board([(face, 1, 1)], F); return b, (lambda q: b.name({face: (1, 1)}, q))
b1, n1 = B('Wolf'); b2, n2 = B('Swan'); b3, n3 = B('Otter')
MAP = {'F1': dict(title='Dollop and the delivery lads', role='main', leader='Dollop', minion=('apprentice', 'apprentices'), board=b1,
                  minion_kind=[None, dict(range=8)], traps=2,
                  foes=[n1(q) for q in ('Wolf B2', 'Wolf B4', 'Wolf A2', 'Wolf B5', 'Wolf A3', 'Wolf C5', 'Wolf A4')],
                  heroes=[n1(q) for q in ('Wolf E2', 'Wolf E3', 'Wolf E4', 'Wolf D3')]),
       'F2': dict(title='Madam Crumbwell at the chapel', role='climax', leader='Madam Crumbwell', minion=('apprentice', 'apprentices'), board=b2, traps=2,
                  foes=[n2(q) for q in ('Swan C2', 'Swan B2', 'Swan D2', 'Swan B1', 'Swan D1', 'Swan A2', 'Swan E2')],
                  heroes=[n2(q) for q in ('Swan C5', 'Swan B4', 'Swan C4', 'Swan D4')]),
       'F3': dict(title='Gertrude the goose', role='optional', leader='Gertrude', minion=None, board=b3, traps=1,
                  foes=[n3('Otter D2')], heroes=[n3(q) for q in ('Otter A1', 'Otter A2', 'Otter B1', 'Otter B2')])}
