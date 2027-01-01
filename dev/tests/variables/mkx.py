import json, openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
d = json.load(open('grid.json')); V = {int(k): v for k, v in d['V'].items()}; rows = d['rows']; L1 = set(d['L1'])
order = {"Can't both be true": 0, 'Bundle': 1, 'Overlap': 2, 'Amplify': 3}
wb = openpyxl.Workbook(); s = wb.active; s.title = 'Clashes'
s.append(['Variable A', 'Variable B', 'Mark', 'Why', 'Basis', 'Both on a hero level 1 map'])
for r in sorted((r for r in rows if r['mark'] != 'Independent'), key=lambda r: (order[r['mark']], r['a'], r['b'])):
    s.append([f"{r['a']} {r['A']}", f"{r['b']} {r['B']}", r['mark'], r['why'], r['basis'], r['l1']])
for c, w in zip('ABCDEF', (30, 30, 18, 70, 40, 14)): s.column_dimensions[c].width = w
g = wb.create_sheet('Grid'); ab = {"Can't both be true": 'X', 'Bundle': 'B', 'Overlap': 'O', 'Amplify': 'A', 'Independent': '.'}
fill = {'X': 'F4B6B6', 'B': 'BFD7F5', 'O': 'FCE5A6', 'A': 'F7C59F'}
M = {(r['a'], r['b']): r['mark'] for r in rows}
g.append(['X cannot both be true, B bundle, O overlap, A amplify, dot independent'] + list(V))
for a in V:
    g.append([f'{a} {V[a]}'] + ['' if a == b else ab[M[tuple(sorted((a, b)))]] for b in V])
for row in g.iter_rows(min_row=2, min_col=2):
    for c in row:
        c.alignment = Alignment(horizontal='center')
        if c.value in fill: c.fill = PatternFill('solid', fgColor=fill[c.value])
g.column_dimensions['A'].width = 34
for i in range(2, 37): g.column_dimensions[openpyxl.utils.get_column_letter(i)].width = 4
g.freeze_panes = 'B2'
t = wb.create_sheet('Tested independent'); t.append(['Variable A', 'Variable B', 'Result'])
for r in rows:
    if r['mark'] == 'Independent' and r['basis'] != 'Judgement': t.append([f"{r['a']} {r['A']}", f"{r['b']} {r['B']}", r['basis']])
for c, w in zip('ABC', (30, 30, 80)): t.column_dimensions[c].width = w
for sh in (s, g, t):
    for c in sh[1]: c.font = Font(bold=True)
s.freeze_panes = 'A2'
import os; os.makedirs('/mnt/user-data/outputs', exist_ok=True); wb.save('/mnt/user-data/outputs/variable-clash-grid.xlsx'); print(s.max_row, g.max_row, t.max_row)
