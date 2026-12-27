# The expected party for each campaign step, built item by item from the standard test loadout (JoeMasterOverview,
# Standard test party). 27 Dec, evening: one worn card each (DM file, Where cards sit), placed as in the standard test saves:
# the Ring on Hilda, the Amulet on Sereth (CON 13 to 19, +3 hit points a level) with his fine robes carried, the Spell focus
# on Tamsin (no effect here: the simulator plays none of her spells).
import copy, mapsim as M
def bump(t, i, v): t = list(t); t[i] += v; return tuple(t)
def bare(level):
    """M.LV[level] with the kit items it carries taken off (what each LV party was found to include)."""
    L = copy.deepcopy(M.LV[level])
    if level == 2:
        L['Hilda']['w'] = bump(L['Hilda']['w'], 0, -1)                 # masterwork warhammer
        L['Tamsin']['ac'] -= 1; L['Tamsin']['bow'] = bump(L['Tamsin']['bow'], 3, -1)   # studded leather, barbed arrows
        L['Sereth']['bolt'] = bump(L['Sereth']['bolt'], 3, -1)          # focusing wand
    if level >= 3:
        L['Hilda']['w'] = bump(bump(L['Hilda']['w'], 0, -1), 3, -1)    # +1 warhammer
        L['Tamsin']['bow'] = bump(bump(L['Tamsin']['bow'], 0, -1), 3, -1)   # masterwork longbow, barbed arrows
        L['Tamsin']['ac'] -= 1                                          # studded leather
        L['Sereth']['ac'] -= 2; L['Sereth']['bolt'] = bump(L['Sereth']['bolt'], 3, -1)  # fine robes, ring, focusing wand
    if level >= 2:
        L['Pip']['flame'] = bump(L['Pip']['flame'], 2, -1); L['Pip']['frange'] = 12      # blessed holy symbol
    for h in ('Hilda', 'Pip', 'Tamsin', 'Sereth'): L[h]['pots'] = 0
    return L
# Item effects in simulator terms. Not modelled: saves from the Ring, one-use attack cards (oil, alchemist's fire, holy water, smoke).
def item(L, it, level):
    H, P, T, S = L['Hilda'], L['Pip'], L['Tamsin'], L['Sereth']
    if it == 'mw_hammer': H['w'] = bump(H['w'], 0, 1)
    elif it == 'shield1': H['ac'] += 1
    elif it == 'ring_h': H['ac'] += 1
    elif it == 'amulet': H['hp'] += 2 * level
    elif it == 'amulet_s': S['hp'] += 3 * level
    elif it == 'focus_t': pass
    elif it == 'holy': P['flame'] = bump(P['flame'], 2, 1); P['frange'] = 18
    elif it == 'focus_p': P['fdc'] = 14 + (1 if level >= 4 else 0)
    elif it == 'barbed': T['bow'] = bump(T['bow'], 3, 1)
    elif it == 'bow1': T['bow'] = bump(bump(T['bow'], 0, 1), 3, 1)
    elif it == 'studded': T['ac'] += 1
    elif it == 'studded1': T['ac'] += 2
    elif it == 'wand': S['bolt'] = bump(S['bolt'], 3, 1)
    elif it == 'robes': S['ac'] += 1
    elif it == 'wandmm': S['slots'] += 2
    else: raise KeyError(it)
LOAD = {   # step: (hero level, items, potions Hilda/Pip/Tamsin/Sereth)
 '1.1': (1, ['barbed'], (2, 2, 1, 1)),
 '1.2': (1, ['barbed', 'wand'], (2, 2, 1, 1)),
 '1.3': (2, ['mw_hammer', 'barbed', 'wand', 'robes'], (2, 2, 2, 1)),
 '2.1': (2, ['mw_hammer', 'holy', 'barbed', 'studded', 'wand', 'robes'], (2, 2, 2, 1)),
 '2.2': (3, ['mw_hammer', 'shield1', 'holy', 'barbed', 'bow1', 'studded', 'wand', 'robes'], (2, 2, 2, 2)),
 '2.3': (3, ['mw_hammer', 'shield1', 'ring_h', 'holy', 'barbed', 'bow1', 'studded', 'wand', 'robes', 'wandmm'], (2, 2, 2, 2)),
 '2.5': (4, ['mw_hammer', 'shield1', 'ring_h', 'amulet_s', 'holy', 'barbed', 'bow1', 'studded1', 'wand', 'wandmm'], (3, 2, 2, 2)),
 '2.6': (4, ['mw_hammer', 'shield1', 'ring_h', 'amulet_s', 'holy', 'focus_t', 'barbed', 'bow1', 'studded1', 'wand', 'wandmm'], (3, 2, 2, 2)),
}
LOAD['2.4b'] = LOAD['2.5']
def party(step):
    lv, items, pots = LOAD[step]; L = bare(lv)
    for it in items: item(L, it, lv)
    for h, p in zip(('Hilda', 'Pip', 'Tamsin', 'Sereth'), pots): L[h]['pots'] = p
    return lv, L
if __name__ == '__main__':
    for st in LOAD:
        lv, L = party(st); print(st, lv, {h: (L[h]['hp'], L[h]['ac'], L[h].get('w') if h == 'Hilda' else L[h].get('bow') if h == 'Tamsin' else L[h].get('bolt') if h == 'Sereth' else L[h]['flame'], L[h]['pots']) for h in ('Hilda', 'Pip', 'Tamsin', 'Sereth')})
    for lv in (1, 2, 3, 4): print('LV', lv, {h: (M.LV[lv][h]['hp'], M.LV[lv][h]['ac']) for h in ('Hilda', 'Tamsin', 'Sereth')})
