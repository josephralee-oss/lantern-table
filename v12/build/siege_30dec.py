# 30 December 2026: the Siege of the Lantern Tavern, moved to the layout every other map uses.
# Pieces are lifted from the old file by heading; only headings, table shapes and a few words change.
import io, re, sys
P = 'v12/maps/siege-lantern-tavern.md'
t = io.open(P, encoding='utf8').read()
def cut(a, b):
    i = t.index(a); j = t.index(b, i + len(a)); return t[i:j].rstrip() + '\n'
def must(s, old, new, n=1):
    assert s.count(old) == n, (old[:60], s.count(old)); return s.replace(old, new)

head = cut('# The Siege', '# PART 1')
head = must(head, 'Map version 6.3 · Status: Draft, play-tested six times (G1 to G6 on versions 1 to 6) · Built on map guide v8 with hand-set numbers', 'Map version 6.4 (the layout of every other map, 30 December 2026; nothing in play changed) · Status: Draft, play-tested six times (G1 to G6 on versions 1 to 6) · Built with hand-set numbers')
p1a = cut('# PART 1', '## Mission information')
start = '''## Start (for the setup sheet)

- **Starting area:** the whole map, all nine tiles, laid at once on the Ground level card (Areas, A1).
- **Furnishings:** none.
- **People:** Sergeant Holt on Swan A3. Wenna on the watchtower roof, Seal C1. Big Ned at the trading counter, Raven B5. Tallow by the brazier, Raven D3. Farmer Dunn and Mistress Pell come in when the intro is over. Mrs Bramble is inside the Tavern, off the board.
- **Heroes:** Player 1 on Ram B3, Player 2 on Ram A2, Player 3 on Ram A4, Player 4 on Ram B4.

'''
p1b = cut('## Mission information', '# PART 2')
opp = cut('## Opponent\n', '## How this map differs')
differs = cut('## How this map differs', '## The map in one picture')
differs = must(differs, '| Fights come from a rating page | This map has no rating page yet. The numbers are in Opponent numbers, and how many foes come is in the table under Fights |',
  '| Fights come from a rating page | This map has no rating page yet. The numbers are in Opponent numbers, and how many foes come is in Party rating, whatever the save\'s party rating is |\n| Areas, each with its own traps and finds | One area, A1. The heroes lay the traps (The build-ups), and everything worth carrying comes from looting the fallen |\n| What comes back between fights | **No rest all night.** Nothing comes back between waves by itself: no hit points, no spell slots, no abilities. What the heroes get back comes from their build-up turns: a potion, a healing spell, and help from the town (The build-ups). Say so plainly at the first build-up |')
picture = cut('## The map in one picture', '## Turns on this map')
turns = cut('## Turns on this map', '## Opponent numbers')
nums_tail = cut('**On this map every foe goes for the nearest hero or defender**', '## The defenders')
defenders = cut('## The defenders', '## The shard-hounds')
defenders = must(defenders, 'Each defender is a person token.', 'Each defender has a monster token (M1 to M14), as any person does.')
defenders = must(defenders, 'put the 1d4 in the same dice command as the damage, and say it in the hit', 'roll the 1d4 with the damage, and say it in the hit')
hounds = cut('## The shard-hounds', '## Fights')
buildups = cut('### The build-ups', '### Build-up 1 (3 turns)')
buildups = must(buildups, '(roll it in the same dice command as the d20)', '(rolled with the d20)')
lantern_calls = cut('**The lantern calls.**', '| Token | Square |\n|---|---|\n| The Smother')
script = cut('**The first two rounds are scripted.**', '### Who fights')
kit = cut('## Kit finds', '# PART 3')
p3 = cut('# PART 3', '# PART 4')
p4 = t[t.index('# PART 4'):]

numbers = '''## Opponent numbers

These are this map's own numbers, for hero level 4, the same on every setting except where a setting is named.

| Opponent | Token | Attack | Move | Attacks a turn |
|---|---|---|---|---|
| Hooded acolyte with a sling (the first acolyte placed, the third, the fifth...). **Ranged** | One token each | A sling, range 12 | 6 squares | one attack |
| Hooded acolyte with a spear (the second, the fourth, the sixth...) | One token each | A short spear, hand to hand | 6 squares | one attack |
| Smoke-wolf | One token each | A bite, hand to hand | 8 squares | one attack |
| Ash-Captain Varn (leader) | One token | A long hooked knife, hand to hand | 6 squares | two attacks |
| Brother Wick (leader) | One token | A smoking whip, hand to hand with reach 2 | 6 squares | two attacks |
| Shard-hound | One token each | **It never attacks** | 6 squares | none |
| Ash-chanter (two of them, the final wave only) | One token each | One spell a turn (The ash-chanters). Ash bolt 1d8 | 6 squares | one spell |
| Wounded shard-hunter (the intro only) | One token each | A short spear, hand to hand | 6 squares | one attack |
| The Smother | Boss token B1 | The Smother, below | 3 squares | The Smother, below |

| Opponent | Hero level | Armour class | Hit points | To hit | Damage | Saves |
|---|---|---|---|---|---|---|
| Hooded acolyte with a sling | 4 | 14 | 20 | +5 | 1d6+5 | +1 |
| Hooded acolyte with a spear | 4 | 14 | 20 | +5 | 1d6+5 | +1 |
| Smoke-wolf | 4 | 14 | 20 | +5 | 1d6+5 | +1 |
| Ash-Captain Varn | 4 | 14 | 54 | +5 | 1d6+5 | +3 |
| Brother Wick | 4 | 14 | 54 | +5 | 1d6+5 | +3 |
| Shard-hound | 4 | 12 | 9 | - | - | +1 |
| Ash-chanter | 4 | 12 | 18 | +5 | 1d8 (ash bolt) | +2 |
| Wounded shard-hunter | 4 | 13 | 9 | +4 | 1d6+2 | +1 |

'''
fights = '''## Fights

Four fights, all on every route, with a build-up before each of the last three. Who fights, and how many, is in Party rating. Never add or remove anyone. Every fight uses this map's turn order (Turns on this map).

### F1. The scrap outside the west gate (the intro, on every route)

**Where and when:** the start. The party comes along the west road at dusk with shard 3, and finds Sergeant Holt standing in the west gate (Swan A3), holding off some wounded shard-hunters on the road.

| Token | Square |
|---|---|
| Sergeant Holt | Swan A3 |
| The shard-hunters, in this order (2 for 3 heroes, 3 for 4 heroes) | Ram E3, E2, E4, then D3 |
| Heroes, behind them on the road: Player 1, 2, 3, 4 | Ram B3, Ram A2, Ram A4, Ram B4 |
| Wenna | On the watchtower roof (Seal C1) |
| Big Ned, Tallow, Mrs Bramble | At the trading counter, by the brazier, and inside the Tavern |

**Starting distance:** the nearest hunter starts 3 squares from the heroes, with its back to them.

| Special rule | Detail |
|---|---|
| How it plays | The hunters have their backs to the heroes. Play it quickly: this is a scene, not a hard fight. Let the hunters snarl a line or two at the heroes ("You're too late. They're coming for all of it.") |
| Sergeant Holt | Can't drop below 1 hit point in it |
| When the intro is over | Farmer Dunn and Mistress Pell come running in from the hall and take their places. Holt goes back to the north gate yard (Wolf C2) |

**After the intro, in this order:**

1. **Roll for the first wave:** 1 to 3 on a d6, the north gate; 4 to 6, the west gate. Wave 2 comes at the other one. Then Wenna shouts from the watchtower roof: **"North gate! Torches on the north road! Three turns, maybe less!"** (or "West gate! Torches on the west road!"). Then she climbs down to her post (Wolf C4), unless a player tells her to stay on the roof.
2. **The shard goes in.** Mrs Bramble meets the party at the hall door: "Put it in the frame with the others, quickly. It's safer there than in any pocket." The heroes must hang shard 3 in the lantern's iron frame now, before anything else: the lantern glows brighter than ever, and every shard in it sings. That is why the hounds will smell it.
3. Go straight to Build-up 1.

''' + buildups + '''
### Build-up 1 (3 turns)

**Before:** say which gate the attack will come through (the roll after the intro). Then Mrs Bramble, wiping her hands: **"Anyone hurt, you come to me at the door. And Wenna's handy with a bandage, if you ask her nicely."**

### F2. Wave 1: Ash-Captain Varn at one gate (on every route)

**Where and when:** when the third turn of Build-up 1 is over, at the gate rolled after the intro.

**At the north gate.** They form up in the field and come for the gate.

| Token | Square |
|---|---|
| Ash-Captain Varn | Stag C4 |
| Her acolytes, in this order | Stag B4, D4, A4, E4, B5, C5, D5, E5 |
| Heroes and defenders | Stay where they are |

**At the west gate.** They form up on the road and come for the gate.

| Token | Square |
|---|---|
| Ash-Captain Varn | Ram C3 |
| Her acolytes, in this order | Ram B2, B4, C2, C4, B3, A2, A3, A4 |
| Heroes and defenders | Stay where they are |

| Special rule | Detail |
|---|---|
| How they come | Through their gate by the shortest way. A foe that can't get into the gate (blocked, or barricaded) climbs the wall nearest it instead |
| The fight ends | When no foe is left |

### Build-up 2 (4 turns)

| When | What to do |
|---|---|
| At the start of the first build-up turn, before anyone acts | A sound from the gate the wave will come to: **"Howling, far off up the north road, and something scratching at the north gateposts."** (or "Howling on the west road, and claws on the west gateposts."). Then a shout from the tower (or from whoever is on it, or from Mrs Bramble if nobody is): "The other gate! Wolves on the road!" |
| On the last build-up turn | Say the sound again, closer: "The howling is right outside the gate now." |
| Loot the fallen (one action each, anywhere wave 1 fought) | Card 14, Healing potion; another card 14, Healing potion; card 22, Flask of oil; 8 gold. And **a fine kit find**, on Captain Varn where she fell (the first hero to loot that square finds it) |

### F3. Wave 2: Brother Wick at the other gate (on every route)

**Where and when:** when the fourth turn of Build-up 2 is over, at the gate wave 1 did not hit.

**At the north gate**

| Token | Square |
|---|---|
| Brother Wick | Stag C4 |
| His smoke-wolves, in this order | Stag B4, D4, A4, E4, B5, C5, D5, E5 |
| Heroes and defenders | Stay where they are |

**At the west gate**

| Token | Square |
|---|---|
| Brother Wick | Ram C3 |
| His smoke-wolves, in this order | Ram B2, B4, C2, C4, B3, A2, A3, A4 |
| Heroes and defenders | Stay where they are |

| Special rule | Detail |
|---|---|
| How they come | As wave 1: through their gate by the shortest way, or over the wall nearest it if the gate is blocked or barricaded |
| The fight ends | When no foe is left |

### Build-up 3 (5 turns)

| When | What to do |
|---|---|
| Before the first build-up turn | Roll which gate the Smother will come to: 1 to 3 on a d6, the north gate; 4 to 6, the west gate |
| At the start of the first build-up turn, before anyone acts | The sound from that gate: **"A cold hiss along the west road. The torches by the west gate gutter and burn blue."** (or "A cold hiss across the north field. The torches by the north gate gutter and burn blue."). Then Wenna's shout from the tower: "Something's moving in the wood! Something big! It's coming round to the west gate!" (or the north gate) |
| At the start of build-up 3: Pell goes up the tower | Mistress Pell climbs to the west end of the watchtower roof, **Seal B1**, "to see what's coming out of the wood", and stays there whatever she is told: she is brave and stubborn. (This is the one order on this map a player can't change.) On her way up she calls back: **"If you want a bit of luck for what's coming, come up and see me before it gets here."** |
| In the first build-up turn: the crate of holy water | Farmer Dunn says: "Old Father Amos left a crate of holy water in the hall, under the dais, years back. Can't hurt." A hero who searches the dais (Swan B1 or D1, as their action) finds **two flasks of card 20, Holy water** (one card for each flask). Nobody says what it is for |
| Loot the fallen (one action each, anywhere wave 2 fought) | Card 14, Healing potion; 10 gold. And **a rare kit find**, on Brother Wick where he fell |
| On the last build-up turn | The sound again: "The torches at the west gate go out, one by one." |
| When the fifth build-up turn is over | The lantern calls (F4) |

### F4. The final wave: the Smother (on every route)

**Where and when:** when the fifth turn of Build-up 3 is over. The Smother comes out of the wood for the gate rolled in Build-up 3, and the lantern calls the heroes to it.

''' + lantern_calls + '''
| Token | Square |
|---|---|
| The Smother (boss token B1), in the far corner of the wood | Hare A1, B1, A2 and B2 |
| Its two ash-chanters | Hare A4 and Hare D1 |
| Heroes: Player 1, 2, 3, 4, called to the lantern post | Raven B2, Raven D2, Raven B3, Raven D3 |
| The defenders | Where their last orders put them (Pell on Seal B1) |

**Starting distance:** the Smother starts the whole map away from the heroes.

''' + script
fights = must(fights, '**The fight ends** when the Smother is beaten', '**The fight ends** when the Smother is beaten')
rating = '''## Party rating

This map has no rating page yet. Use the table below for the number of heroes and the setting, whatever the save's party rating is.

The numbers of ordinary foes in waves 1 and 2 (acolytes or smoke-wolves), not counting the leaders:

| Heroes | Wave | Easy | Normal | Hard |
|---|---|---|---|---|
| 3 | F2, wave 1 (one gate) | 3 | 5 | 6 |
| 3 | F3, wave 2 (the other gate) | 3 | 5 | 6 |
| 4 | F2, wave 1 (one gate) | 5 | 7 | 8 |
| 4 | F3, wave 2 (the other gate) | 5 | 7 | 8 |

| Fight | Who fights, for 3 or 4 heroes |
|---|---|
| F1, the intro | 2 wounded shard-hunters for 3 heroes, 3 for 4 heroes, on every setting |
| F2 and F3 | The leader (Varn, then Wick), the same on every setting, and the ordinary foes from the table above |
| F4, the final wave | The Smother (Easy 90 hit points, Normal 120, Hard 150; crush 30, 40, 50), the two ash-chanters and the four shard-hounds |

**Expected loot:** none is set for this map. The ending page's rule for a map with none applies (`stage-ending.md`, The party rating).

'''
clock = '''## Clock

This map has no clock. Never say how long a fight took or how long is left.

| Setting | Deadline |
|---|---|
| Easy | None |
| Normal | None |
| Hard | None |

**The goal is met** the moment F4 ends (its last line says when). There is nothing left to choose: go straight to the ending.

'''
pic = must(picture, '## The map in one picture\n\nNine tiles in a square, 15 by 15 squares. Lay them on the Ground level card, each tile touching its neighbours along the whole edge.',
  '## Areas\n\n### A1. The Lantern Tavern and the land round it (Hare, Lynx, Stag, Boar, Seal, Wolf, Ram, Swan, Raven; Ground)\n\n**Lay:** nine tiles in a square, 15 by 15 squares, on the Ground level card, each tile touching its neighbours along the whole edge. The whole map is laid at the start and stays on the table all night.')
areas = pic + '''
| | |
|---|---|
| Trap (0) | None laid by the map. The heroes lay their own (The build-ups) |
| Way on | None. The way off the map is in the table above |
| To find | Only by looting the fallen, in Build-ups 2 and 3, and the crate of holy water under the dais in Build-up 3 |

'''
part2 = '# PART 2: IN PLAY\n\n' + opp + '\n' + differs + '\n' + turns + '\n' + numbers + nums_tail + '\n' + defenders + '\n' + hounds + '\n' + fights + '\n' + rating + clock + areas + kit + '\n'
p3 = must(p3, 'Example win speech:', '**The party rating after this mission:** work it out as usual (`stage-ending.md`). A hero carried inside counts as a drop (The defenders).\n\nExample win speech:')
p4 = must(p4, 'For map authors. Lantern never reads or uses this part: in play, every fight comes from Part 2 (this map has no rating page yet).',
 'For map authors. Lantern never reads or uses this part: in play, every fight comes from Part 2 (this map has no rating page yet).\n\n## Kept as it is\n\nPlaces where this map departs from the rules for new maps, on purpose. The layout checker passes them.\n\n| What the checker says | Why it stays |\n|---|---|\n| A1: at most three faces an area | The whole siege is one board of nine tiles, laid at once |\n| Party rating: names no rating page | Hand-set numbers: this map has no rating page yet |\n| more than three fights | The intro and three waves are all on every route: it is a combat-only map |\n| F2: missing | - |')
p4 = must(p4, '| F2: missing | - |\n', '')
p4 = must(p4, 'on Captain Varn where he fell', 'on Captain Varn where she fell')
p4 = p4.replace('the campaign file\'s rules', 'the campaign page\'s rules').replace('As the campaign file', 'As the campaign page')
p4 = must(p4, '**There are no rating tables for this map.** Use the Fights table for the heroes\' number and the difficulty, whatever the save\'s party rating. After the mission, leave the party rating as it is.',
 '**There are no rating tables for this map.** Use the Party rating table for the heroes\' number and the difficulty, whatever the save\'s party rating. Version 2 said "After the mission, leave the party rating as it is"; version 6 says a hero carried inside counts as a drop. Lantern was only ever given the second, so the rating is worked out as usual. Raised with Joe on 30 December 2026 (CLASHES 133).')
p4 = must(p4, '**No rest all night.** Nothing comes back between waves by itself: no hit points, no spell slots, no abilities. What the heroes get back comes from their build-up turns: a potion, a healing spell, and **help from the town** (see The build-ups). Say so plainly at the first build-up.',
 '**No rest all night** was a rule for play that sat here, where Lantern never reads. It is now in Part 2 (How this map differs from every other) (CLASHES 132).')
new = head + '\n' + p1a + '\n' + start + p1b + '\n' + part2 + p3 + '\n' + p4
new = re.sub(r'\n{3,}', '\n\n', new)
io.open(P, 'w', encoding='utf8').write(new); print(len(t), '->', len(new))
