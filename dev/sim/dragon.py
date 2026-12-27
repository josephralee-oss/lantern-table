import sys
from multiprocessing import Pool
import mapsim as M, plainmap as P
F = P.FACES
b1 = M.Board([('Lynx', 1, 1)], F); n1 = lambda q: b1.name({'Lynx': (1, 1)}, q)
b2 = M.Board([('Newt', 1, 1)], F, blocked='v'); n2 = lambda q: b2.name({'Newt': (1, 1)}, q)
b3 = M.Board([('Bat', 1, 1)], F); n3 = lambda q: b3.name({'Bat': (1, 1)}, q)
MAP = {'F1': dict(title="The ambush at Pennick's farm", role='main', leader='the big thug', minion=('thug', 'thugs'), board=b1, traps=2,
                  foes=[n1(q) for q in ('Lynx C2', 'Lynx B2', 'Lynx D2', 'Lynx C1', 'Lynx B1', 'Lynx D1')],
                  heroes=[n1(q) for q in ('Lynx B5', 'Lynx C5', 'Lynx D5', 'Lynx C4')]),
       'F2': dict(title='Corvin in the vault', role='climax', leader='Corvin', minion=('thug', 'thugs'), board=b2, traps=2,
                  challenge=dict(kind='reach', squares=[n2(q) for q in ('Newt A2', 'Newt B1', 'Newt B2')], deadline=4),
                  hazards=[dict(p=0.5, save=10, ability='con', dmg=(1, 4, 0), each=True)],
                  foes=[n2(q) for q in ('Newt A2', 'Newt B2', 'Newt B3', 'Newt B4', 'Newt C4', 'Newt A4', 'Newt B5')],
                  heroes=[n2(q) for q in ('Newt D1', 'Newt E2', 'Newt E3', 'Newt E4')]),
       'F3': dict(title='Grumblegut in the side cave', role='optional', leader='Grumblegut', minion=None, board=b3, traps=1,
                  foes=[n3('Bat B4')], heroes=[n3(q) for q in ('Bat B2', 'Bat C2', 'Bat D2', 'Bat E2')])}
def job(h):
    c = P.solve(MAP, 1, h); return h, c, P.report(MAP, 1, h, c)
if __name__ == '__main__':
    with Pool(2) as p:
        for h, c, rep in p.imap(job, [4, 3]): print(f"Dragon's Tax Bill, level 1, {h} heroes: anchor factor {c:.3f}\n{rep}", flush=True)
# 23 Dec: starts. F2 down the ladder (written) or along the water tunnel from Toad (both B tests came by the tunnel). F3 lizard asleep.
b2t = M.Board([('Newt', 1, 1), ('Toad', 1, 6)], F, blocked='v', open_joins=True)
n2t = lambda q: b2t.name({'Newt': (1, 1), 'Toad': (1, 6)}, q)
MAP['F2']['variants'] = [(0.6, b2t, [n2t(q) for q in ('Toad B2', 'Toad C2', 'Toad D2', 'Toad A2')], [n2t(q) for q in ('Newt A2', 'Newt B2', 'Newt B3', 'Newt B4', 'Newt C4', 'Newt A4', 'Newt B5')],
                          dict(MAP['F2']['challenge'], squares=[n2t(q) for q in ('Newt A2', 'Newt B1', 'Newt B2')]))]
MAP['F3']['asleep'] = True
