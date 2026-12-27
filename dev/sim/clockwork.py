import mapsim as M, plainmap as P
F = P.FACES
# F1: the workshop (Heron), heroes come in from the shop (Owl) through the doorway Owl E3 / Heron A3.
at1 = {'Owl': (1, 1), 'Heron': (6, 1)}
b1 = M.Board([('Owl', 1, 1), ('Heron', 6, 1)], F, doors=[((5, 3), (6, 3))]); n1 = lambda q: b1.name(at1, q)
# F2: the clock room (Hawk) and the belfry (Seal), Upper 1, joined by the doorway Hawk E3 / Seal A3.
at2 = {'Hawk': (1, 1), 'Seal': (6, 1)}
b2 = M.Board([('Hawk', 1, 1), ('Seal', 6, 1)], F, doors=[((5, 3), (6, 3))]); n2 = lambda q: b2.name(at2, q)
MAP = {'F1': dict(title='The tin soldiers in the workshop', role='main', leader='the Tin Captain', minion=('tin soldier', 'tin soldiers'), board=b1,
                  minion_kind=[None, dict(range=12)],     # followers alternate: soldier (melee), crossbow toy (Ranged, range 12), soldier, crossbow toy, soldier
                  foes=[n1(q) for q in ('Heron D3', 'Heron C2', 'Heron E5', 'Heron C4', 'Heron D5', 'Heron D2', 'Heron D4')],
                  heroes=[n1(q) for q in ('Heron A3', 'Owl E3', 'Owl E2', 'Owl E4')]),
       'F2': dict(title='Sister Verdigris in the belfry', role='climax', leader='Sister Verdigris', minion=('clockwork hound', 'clockwork hounds'), board=b2,
                  minion_kind=dict(pack=True), min_followers=3,
                  challenge=dict(kind='reach', squares=[n2(q) for q in ('Seal B1', 'Seal C1', 'Seal D1')], deadline=2, remote=6),   # remote: Pip's Spiritual Weapon or Sereth's Misty Step also jam it (map text: from up to 6 squares)
                  foes=[n2(q) for q in ('Seal C2', 'Hawk D2', 'Hawk D4', 'Seal B2', 'Seal D2', 'Seal B4', 'Seal D4', 'Seal C4')],
                  heroes=[n2(q) for q in ('Hawk B3', 'Hawk A3', 'Hawk B2', 'Hawk B4')]),
       'F3': dict(title='The Rust Beetle', role='optional', leader='the Rust Beetle', minion=None)}
b3 = M.Board([('Mole', 1, 1)], F); n3 = lambda q: b3.name({'Mole': (1, 1)}, q)
MAP['F3'].update(board=b3, foes=[n3('Mole D3')], heroes=[n3(q) for q in ('Mole C1', 'Mole D1', 'Mole B2', 'Mole C2')])
# traps (map file, 27 December 2026): A1 1 (the shop step) + A2 2 (the rug, the counter drawer) before the tin soldiers;
# A3 2 (the vice on the workbench, the loose stair) before Verdigris; the ladder rung before the beetle. Beetle asleep.
MAP['F1']['traps'] = 3; MAP['F2']['traps'] = 2; MAP['F3']['traps'] = 1; MAP['F3']['asleep'] = True
