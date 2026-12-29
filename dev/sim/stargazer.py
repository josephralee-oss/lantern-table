import mapsim as M, plainmap as P
F = P.FACES
# The Stargazer's Tower (locate, step 2.5, hero level 4). Built 29 December 2026 from v12/maps/stargazers-tower.md: the squares here and there must agree.
# F1: the chart room (Hawk), below the keeper's hall (Raven). Heroes come down through the doorway Raven C5 / Hawk C1.
at1 = {'Raven': (1, 1), 'Hawk': (1, 6)}
b1 = M.Board([('Raven', 1, 1), ('Hawk', 1, 6)], F, doors=[((3, 5), (3, 6))]); n1 = lambda q: b1.name(at1, q)
# F2: the dome (Swan) above the roof garden (Wolf), Upper 1, joined by the doorway Swan C5 / Wolf C1.
at2 = {'Swan': (1, 1), 'Wolf': (1, 6)}
b2 = M.Board([('Swan', 1, 1), ('Wolf', 1, 6)], F, doors=[((3, 5), (3, 6))]); n2 = lambda q: b2.name(at2, q)
MAP = {'F1': dict(title='The gargoyles in the chart room', role='main', leader='Old Grimspout', minion=('gargoyle', 'gargoyles'), board=b1,
                  minion_kind=[None, dict(range=12)],     # followers alternate: gargoyle (claws), spitter (Ranged, range 12)
                  foes=[n1(q) for q in ('Hawk C4', 'Hawk B3', 'Hawk E5', 'Hawk D3', 'Hawk A5', 'Hawk B5', 'Hawk D5')],
                  heroes=[n1(q) for q in ('Hawk C1', 'Raven C5', 'Raven B5', 'Raven D5')]),
       'F2': dict(title='Brother Snuff in the dome', role='climax', leader='Brother Snuff', minion=('smudge', 'smudges'), board=b2,
                  minion_kind=dict(pack=True), min_followers=3,
                  challenge=dict(kind='reach', squares=[n2(q) for q in ('Swan B1', 'Swan D1')], deadline=2, remote=6),   # the black candle under the lens: snuffed from the dais, or from up to 6 squares
                  foes=[n2(q) for q in ('Swan C2', 'Wolf B2', 'Wolf B4', 'Swan B4', 'Swan D4', 'Swan A2', 'Swan E2', 'Swan C4')],
                  heroes=[n2(q) for q in ('Wolf D2', 'Wolf E2', 'Wolf D3', 'Wolf E3')]),
       'F3': dict(title='Ursa the bear', role='optional', leader='Ursa', minion=None)}
b3 = M.Board([('Bat', 1, 1)], F); n3 = lambda q: b3.name({'Bat': (1, 1)}, q)
MAP['F3'].update(board=b3, foes=[n3('Bat C4')], heroes=[n3(q) for q in ('Bat D1', 'Bat D2', 'Bat C2', 'Bat E2')])
# traps (map file): A1 1 (the paddock gate) + A2 1 (the kettle crane) before the gargoyles; A3 2 (the map drawer, the loose stair) before Brother Snuff; the ladder rung before Ursa. Ursa asleep.
MAP['F1']['traps'] = 2; MAP['F2']['traps'] = 2; MAP['F3']['traps'] = 1; MAP['F3']['asleep'] = True
