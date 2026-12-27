import mapsim as M, plainmap as P
F = P.FACES
at1 = {'Owl': (1, 1), 'Hawk': (6, 1)}
b1 = M.Board([('Owl', 1, 1), ('Hawk', 6, 1)], F, doors=[((5, 3), (6, 3))]); n1 = lambda q: b1.name(at1, q)
b2 = M.Board([('Swan', 1, 1)], F); n2 = lambda q: b2.name({'Swan': (1, 1)}, q)
MAP = {'F1': dict(title='The Scribble Gang in the workroom', role='main', leader='the Big Scribble', minion=('scribble', 'scribbles'), board=b1,
                  foes=[n1(q) for q in ('Hawk D3', 'Hawk D2', 'Hawk D4', 'Hawk E2', 'Hawk E4', 'Hawk C2', 'Hawk C4')],
                  heroes=[n1(q) for q in ('Hawk A3', 'Owl E3', 'Owl E2', 'Owl E4')]),
       'F2': dict(title='Sister Smudge in the attic', role='climax', leader='Sister Smudge', minion=('wax golem', 'wax golems'), board=b2,
                  foes=[n2(q) for q in ('Swan C2', 'Swan B2', 'Swan D2', 'Swan A2', 'Swan E2', 'Swan A1', 'Swan E1')],
                  heroes=[n2(q) for q in ('Swan C5', 'Swan C4', 'Swan B4', 'Swan D4')]),
       'F3': dict(title='The painted sea serpent', role='optional', leader='the sea serpent', minion=None)}
b3 = M.Board([('Mole', 1, 1)], F); n3 = lambda q: b3.name({'Mole': (1, 1)}, q)
MAP['F3'].update(board=b3, foes=[n3('Mole D3')], heroes=[n3(q) for q in ('Mole C1', 'Mole D1', 'Mole B2', 'Mole C2')])
# traps (map file, 23 December 2026): A1 1 + A2 2 + the workroom doorway before the scribbles; 2 in the attic before Smudge; the ladder rung before the serpent. Serpent asleep.
MAP['F1']['traps'] = 4; MAP['F2']['traps'] = 2; MAP['F3']['traps'] = 1; MAP['F3']['asleep'] = True
