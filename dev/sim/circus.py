import mapsim as M, plainmap as P
F = P.FACES
# The Hollow Moon Circus (get, step 2.6, hero level 4). Built 29 December 2026 from v12/maps/hollow-moon-circus.md: the squares here and there must agree.
# F1: the prop tent (Heron), right of the midway (Ram). Heroes come in under the tent flap: the whole join is open (Ram E1 and E5, Heron A1 and A5 are Blocked as printed).
at1 = {'Ram': (1, 1), 'Heron': (6, 1)}
b1 = M.Board([('Ram', 1, 1), ('Heron', 6, 1)], F, open_joins=True); n1 = lambda q: b1.name(at1, q)
# F2: the ring (Seal), right of the wings (Mole), joined by the ring entrance Mole E3 / Seal A3.
at2 = {'Mole': (1, 1), 'Seal': (6, 1)}
b2 = M.Board([('Mole', 1, 1), ('Seal', 6, 1)], F, doors=[((5, 3), (6, 3))]); n2 = lambda q: b2.name(at2, q)
MAP = {'F1': dict(title='The monkey band in the prop tent', role='main', leader='Maestro', minion=('monkey', 'monkeys'), board=b1,
                  minion_kind=dict(pack=True), min_followers=3,
                  foes=[n1(q) for q in ('Heron D4', 'Heron B2', 'Heron B4', 'Heron C3', 'Heron D2', 'Heron C4', 'Heron E3', 'Heron E2')],
                  heroes=[n1(q) for q in ('Ram E3', 'Ram D3', 'Ram D2', 'Ram D4')]),
       'F2': dict(title='Ringmaster Lark in the ring', role='climax', leader='Ringmaster Lark', minion=('tumbler', 'tumblers'), board=b2,
                  minion_kind=[None, dict(range=12)],     # followers alternate: tumbler (hand to hand), juggler (Ranged, range 12)
                  challenge=dict(kind='reach', squares=[n2(q) for q in ('Seal B1', 'Seal C1', 'Seal D1')], deadline=2),   # the brake lever on the bandstand: by hand only
                  foes=[n2(q) for q in ('Seal D2', 'Seal C2', 'Seal B1', 'Seal C4', 'Seal D1', 'Seal D4', 'Seal E3', 'Seal B5')],
                  heroes=[n2(q) for q in ('Seal A3', 'Mole E3', 'Mole E2', 'Mole E4')]),
       'F3': dict(title='Bruno the strongman', role='optional', leader='Bruno', minion=None)}
b3 = M.Board([('Wren', 1, 1)], F); n3 = lambda q: b3.name({'Wren': (1, 1)}, q)
MAP['F3'].update(board=b3, foes=[n3('Wren C4')], heroes=[n3(q) for q in ('Wren C2', 'Wren B2', 'Wren D2', 'Wren B1')])
# traps (map file): A1 1 (the ticket wagon hatch) + A2 2 (the hoopla shelf, the apple barrel) before the monkeys; A3 1 (the custard cannon) before Lark; the caravan step before Bruno. Bruno is awake.
MAP['F1']['traps'] = 3; MAP['F2']['traps'] = 1; MAP['F3']['traps'] = 1
