from multiprocessing import Pool
import mapsim as M, plainmap as P
F = P.FACES
at1 = {'Heron': (1, 1), 'Otter': (6, 1), 'Fox': (11, 1)}
b1 = M.Board([(k, x, y) for k, (x, y) in at1.items()], F, open_joins=True); n1 = lambda q: b1.name(at1, q)
at2 = {'Stag': (1, 1), 'Lynx': (6, 1)}
b2 = M.Board([(k, x, y) for k, (x, y) in at2.items()], F, open_joins=True); n2 = lambda q: b2.name(at2, q)
b3 = M.Board([('Owl', 1, 1)], F); n3 = lambda q: b3.name({'Owl': (1, 1)}, q)
MAP = {'F1': dict(title='The ash-rakers at the burned mill', role='main', leader='the big rough', minion=('rough', 'roughs'), board=b1, traps=2,
                  foes=[n1(q) for q in ('Otter A2', 'Otter B2', 'Otter A1', 'Otter B1', 'Otter C2', 'Otter D2', 'Otter D1')],
                  heroes=[n1(q) for q in ('Heron E2', 'Heron E3', 'Heron D2', 'Heron D3')]),
       'F2': dict(title='Crake at the gallows', role='climax', leader='Crake', minion=('constable', 'constables'), board=b2, traps=1,
                  foes=[n2(q) for q in ('Lynx B1', 'Lynx B2', 'Lynx D3', 'Lynx D4', 'Lynx C4', 'Lynx B4', 'Lynx D2')],
                  heroes=[n2(q) for q in ('Stag C3', 'Stag D3', 'Stag C2', 'Stag C4')]),
       'F3': dict(title='Malice, the magistrate\'s hound', role='optional', leader='Malice', minion=None, board=b3, traps=1,
                  foes=[n3('Owl B4')], heroes=[n3(q) for q in ('Owl A2', 'Owl B2', 'Owl C2', 'Owl D2')])}
def job(h):
    c = P.solve(MAP, 1, h); return h, c, P.report(MAP, 1, h, c)
if __name__ == '__main__':
    with Pool(2) as p:
        for h, c, rep in p.imap(job, [4, 3]): print(f"Thornwick Mill, level 1, {h} heroes: anchor factor {c:.3f}\n{rep}", flush=True)
# 23 Dec: starts. F2 at the gallows (written) or at Fenn Hall; talk-triggered. F3 hound asleep.
bf = M.Board([('Swan', 1, 1)], F); nf = lambda q: bf.name({'Swan': (1, 1)}, q)
MAP['F2']['kind'] = 'talk'
MAP['F2']['variants'] = [(0.25, bf, [nf(q) for q in ('Swan B5', 'Swan C5', 'Swan D5', 'Swan C4')], [nf(q) for q in ('Swan B2', 'Swan C2', 'Swan D2', 'Swan B4', 'Swan D4', 'Swan A2', 'Swan E2')], None)]
MAP['F3']['asleep'] = True
