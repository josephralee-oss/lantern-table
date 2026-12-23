import mapsim as M, plainmap as P
F = P.FACES
at1 = {'Heron': (1, 1)}
b1 = M.Board([('Heron', 1, 1)], F); n1 = lambda q: b1.name(at1, q)
at2 = {'Heron': (1, 1), 'Seal': (6, 1)}
b2 = M.Board([('Heron', 1, 1), ('Seal', 6, 1)], F, doors=[((5, 3), (6, 3))]); n2 = lambda q: b2.name(at2, q)
MAP = {'F1': dict(title='Ink imps in the bindery', role='main', leader='the big imp', minion=('ink imp', 'ink imps'), board=b1,
                  foes=[n1(q) for q in ('Heron D2', 'Heron D4', 'Heron C4', 'Heron E2', 'Heron E4', 'Heron C2', 'Heron E3')],
                  heroes=[n1(q) for q in ('Heron A2', 'Heron B2', 'Heron A3', 'Heron B3')]),
       'F2': dict(title='Brother Ashe on the roof', role='climax', leader='Brother Ashe', leader_range=16, minion=('moth swarm', 'moth swarms'), board=b2,
                  foes=[n2(q) for q in ('Seal D2', 'Seal C2', 'Seal C4', 'Seal D4', 'Seal E3', 'Seal D3', 'Seal E2')],
                  heroes=[n2(q) for q in ('Seal A3', 'Heron E3', 'Heron E2', 'Heron E4')]),
       'F3': dict(title='The Bookworm', role='optional', leader='the Bookworm', minion=None)}
b3 = M.Board([('Mole', 1, 1)], F); n3 = lambda q: b3.name({'Mole': (1, 1)}, q)
MAP['F3'].update(board=b3, foes=[n3('Mole D3')], heroes=[n3(q) for q in ('Mole C2', 'Mole C1', 'Mole D1', 'Mole B2')])
# traps (map file, 23 December 2026): A1 1 + A2 2 + the bindery step before the imps; the roof slate before Ashe; the umbrella basket in the cellar. Bookworm asleep.
MAP['F1']['traps'] = 4; MAP['F2']['traps'] = 1; MAP['F3']['traps'] = 1; MAP['F3']['asleep'] = True
