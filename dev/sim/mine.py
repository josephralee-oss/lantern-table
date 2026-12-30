import mapsim as M, plainmap as P
F = P.FACES
b1 = M.Board([('Newt', 1, 1)], F, blocked='v'); n1 = lambda q: b1.name({'Newt': (1, 1)}, q)
b2 = M.Board([('Eel', 1, 1)], F); n2 = lambda q: b2.name({'Eel': (1, 1)}, q)
MAP = {'F1': dict(title='The rock beetles in the digging chamber', role='main', leader='Old Clatter', minion=('rock beetle', 'rock beetles'), board=b1,
                  foes=[n1(q) for q in ('Newt C4', 'Newt B4', 'Newt D4', 'Newt E4', 'Newt B5', 'Newt C5', 'Newt E5')],
                  heroes=[n1(q) for q in ('Newt C1', 'Newt D1', 'Newt A1', 'Newt B1')]),
       'F2': dict(title="Brother Cinder in the Mole King's hall", role='climax', leader='Brother Cinder', minion=('hooded digger', 'hooded diggers'), board=b2,
                  foes=[n2(q) for q in ('Eel C5', 'Eel B5', 'Eel D5', 'Eel B4', 'Eel D4', 'Eel E4', 'Eel A4')],
                  heroes=[n2(q) for q in ('Eel C1', 'Eel B1', 'Eel D1', 'Eel C2')]),
       'F3': dict(title='Old Slurp', role='optional', leader='Old Slurp', minion=None)}
b3 = M.Board([('Toad', 1, 1)], F); n3 = lambda q: b3.name({'Toad': (1, 1)}, q)
MAP['F3'].update(board=b3, foes=[n3('Toad D3')], heroes=[n3(q) for q in ('Toad C2', 'Toad B2', 'Toad C1', 'Toad B1')])
# traps (map file, 22 December 2026): A1 1 + A2 2 before the beetles; A3 1 before Old Slurp; A4 2 in the hall
b1.traps = {(2, 2): (2, 6, 0, 12)}      # 30 Dec: the rotten plank (Newt B2) is on the fight's own squares: 2d6, DEX 12 for half, the hero stops there
MAP['F1']['traps'] = 2; MAP['F2']['traps'] = 2; MAP['F3']['traps'] = 1
# 23 Dec: F2 starts when the stone leaves the throne or after thirty minutes: heroes may be anywhere in the hall. F3 Old Slurp asleep.
MAP['F2']['kind'] = 'spread'
MAP['F3']['asleep'] = True
