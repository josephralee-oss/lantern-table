import mapsim as M, plainmap as P
F = P.FACES
base = M.pantry_lab(F)
(B1, H1, F1), (B2, H2, F2) = base
SQ1 = [sq for _, sq in F1] + [B1.name({'Owl': (1, 1), 'Hawk': (6, 1)}, q) for q in ('Hawk E3', 'Hawk C1')]
SQ2 = [sq for _, sq in F2] + [B2.name({'Wren': (1, 1)}, 'Wren E3')]
MAP = {'F1': dict(title='The rats in the scullery', role='main', leader='Old Gnash', minion=('rat', 'rats'), board=B1, foes=SQ1, heroes=H1),
       'F2': dict(title='The hooded ones at the bedside', role='climax', leader='Sister Gloam', minion=('hooded follower', 'hooded followers'), board=B2, foes=SQ2, heroes=H2)}
MAP['F3'] = dict(title='Marmalade the cat', role='optional', leader='Marmalade', minion=None)
b3 = M.Board([('Heron', 1, 1)], F); n3 = lambda q: b3.name({'Heron': (1, 1)}, q)
MAP['F3'].update(board=b3, foes=[n3('Heron B2')], heroes=[n3(q) for q in ('Heron C4', 'Heron D4', 'Heron C5', 'Heron D3')])
# traps (map file, 22 December 2026): A1 1 + A2 2 before the rats; A3 (half the routes) and A4 2 + A5 1 before the bedside
B1.traps = {B1.name({'Owl': (1, 1), 'Hawk': (6, 1)}, 'Hawk B3'): (1, 6, 2, 11)}      # 30 Dec: the flypaper (Hawk B3) is on the fight's own squares; the hero who steps on it stops there
MAP['F1']['traps'] = 2; MAP['F2']['traps'] = 3; MAP['F3']['traps'] = 0
# 23 Dec: F3 Marmalade asleep by the stove.
MAP['F3']['asleep'] = True
# 2 Jan 2027: square-name functions, as the other map files have them, so replay_l2.py can place a recorded fight (F1 on Owl and Hawk, F2 on Wren)
n1 = lambda q: B1.name({'Owl': (1, 1), 'Hawk': (6, 1)}, q); n2 = lambda q: B2.name({'Wren': (1, 1)}, q)
