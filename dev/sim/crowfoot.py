import mapsim as M, plainmap as P
F = P.FACES
def B(face):
    b = M.Board([(face, 1, 1)], F); return b, (lambda q: b.name({face: (1, 1)}, q))
b1, n1 = B('Ram'); b2, n2 = B('Raven'); b3, n3 = B('Bat')
MAP = {'F1': dict(title='Shanks and the yard dogs', role='main', leader='Shanks', minion=('yard dog', 'yard dogs'), board=b1,
                  minion_kind=dict(pack=True), min_followers=3, traps=1,
                  foes=[n1(q) for q in ('Ram C4', 'Ram B4', 'Ram D4', 'Ram C5', 'Ram A4', 'Ram E4', 'Ram E3')],
                  heroes=[n1(q) for q in ('Ram C1', 'Ram B2', 'Ram C2', 'Ram D2')]),
       'F2': dict(title='Ambrose Pell unmasked', role='climax', leader='Ambrose Pell', minion=('coach guard', 'coach guards'), board=b2, traps=2,
                  foes=[n2(q) for q in ('Raven C2', 'Raven B1', 'Raven D1', 'Raven A2', 'Raven E2', 'Raven A1', 'Raven C1')],
                  heroes=[n2(q) for q in ('Raven B5', 'Raven C5', 'Raven D4', 'Raven E4')]),
       'F3': dict(title='The ossuary swarm', role='optional', leader='the swarm', minion=None, board=b3, traps=1,
                  foes=[n3('Bat B4')], heroes=[n3(q) for q in ('Bat B2', 'Bat C2', 'Bat D2', 'Bat E2')])}
# 23 Dec: starts. F2 in the taproom (written) or in the vault at the hour; talk-triggered.
bv = M.Board([('Adder', 1, 1)], F); nv = lambda q: bv.name({'Adder': (1, 1)}, q)
MAP['F2']['kind'] = 'talk'
MAP['F2']['variants'] = [(0.5, bv, [nv(q) for q in ('Adder A2', 'Adder B2', 'Adder C2', 'Adder D2')], [nv(q) for q in ('Adder C4', 'Adder B4', 'Adder D4', 'Adder A4', 'Adder E4', 'Adder B5', 'Adder D5')], None)]
