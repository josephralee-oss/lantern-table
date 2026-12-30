# 30 December 2026: brings the older maps to the one layout. Wording and tables only: no square, number,
# foe, find or spoken line changes. Each replacement must match exactly once, or the script stops.
import sys, io
M = 'v12/maps/'
def rep(f, old, new, count=1):
    p = M + f; t = io.open(p, encoding='utf8').read()
    n = t.count(old)
    if n != count: sys.exit('%s: expected %d of %r, found %d' % (f, count, old[:70], n))
    io.open(p, 'w', encoding='utf8').write(t.replace(old, new))
def goal(f, anchor, line):
    # the goal line goes straight after the Setting table's last row (anchor = start of the Hard row)
    p = M + f; t = io.open(p, encoding='utf8').read()
    a = t.index('## Clock'); i = t.index(anchor, a); j = t.index('\n', i)
    assert '**The goal is met**' not in t, f
    io.open(p, 'w', encoding='utf8').write(t[:j + 1] + '\n**The goal is met** ' + line + '\n' + t[j + 1:])

# ---- header lines
rep('goblin-market.md', 'Slot: Opening · Trickster', 'Slot: Opening (step 1.1 or 1.2) · Hero level 1 only · Audience: All ages · Trickster')
rep('pirates-of-the-duck-pond.md', 'Slot: Opening · Comedy', 'Slot: Opening (step 1.1 or 1.2) · Hero level 1 only · Audience: Young family · Comedy')
rep('runaway-wedding-cake.md', 'Slot: Opening · Comedy chase', 'Slot: Opening (step 1.1 or 1.2) · Hero level 1 only · Audience: Young family · Comedy chase')
rep('wake-at-crowfoot.md', 'Slot: Opening · Murder mystery', 'Slot: Opening (step 1.1 or 1.2) · Hero level 1 only · Audience: Grown-up · Murder mystery')
rep('library-lost-things.md', 'Slot: Locate · Spooky puzzle', 'Slot: Locate · Hero levels 3 to 5 · Audience: All ages · Spooky puzzle')

# ---- goal lines (each says when the map's Win or Partial exit has come true, as lantern.md already rules)
goal('goblin-market.md', '| Hard |', 'the moment every stolen card is back in its hero\'s hands. From then on option A is always "Slip out of the market with your things, and finish the adventure".')
goal('library-lost-things.md', '| Hard |', 'the moment F2 is over and Old Mappa has shown the heroes where the shard fell, on a whole page or a torn one. From then on option A is always "Leave the library with Mappa\'s clue, and finish the adventure".')
goal('pirates-of-the-duck-pond.md', '| Hard |', 'the moment Duchess is back with Mrs Waddle and the stream is running again. From then on option A is always "Go back to the green for the race, and finish the adventure".')
goal('runaway-wedding-cake.md', '| Hard |', 'the moment F2 is over and the cake is on the cake table in the chapel. From then on option A is always "Stay for the wedding, and finish the adventure".')
goal('talking-map-shop.md', '| Hard |', 'the moment F2 is over and the heroes have at least two of the three clues. From then on option A is always "Leave the shop with what the maps told you, and finish the adventure".')
goal('the-ridge.md', '| Hard |', 'the moment F2 is over. From then on option A is always "Go over the notch and down to the town, and finish the adventure". The walk down, the edge of the town (A5) and the last scene are the closing: play them in the closing, never as more choices.')
goal('thornwick-mill.md', '| Hard |', 'the moment F2 is over with Crake beaten and Ned Sallow free. From then on option A is always "Leave Crake to the village, and finish the adventure".')
goal('valley-road.md', '| Hard |', 'the moment F2 is over. From then on option A is always "Walk into the town, and finish the adventure". The edge of the town (A6) and the last scene are the closing: play them in the closing, never as more choices.')
goal('wake-at-crowfoot.md', '| Hard |', 'the moment F2 is over with Pell named with proof and beaten or taken. From then on option A is always "Hand Pell to the magistrate\'s men, and finish the adventure".')
goal('clockwork-informant.md', '| Hard |', 'the moment F2 is over and Tock has told its road, whole or half. From then on option A is always "Leave the clock tower with Tock\'s road, and finish the adventure".')
goal('giants-pantry.md', '| Hard |', 'the moment F2 is over and a hero holds the shard. From then on option A is always "Slip out of the house with the shard, and finish the adventure". The way out is the closing scene: play it in the closing, with the clock (twenty minutes from the bedside), never as more choices.')
goal('mole-kings-mine.md', '| Hard |', 'the moment F2 is over and a hero holds the shard. From then on option A is always "Climb out of the mine with the shard, and finish the adventure".')

# ---- clocks: one table heading everywhere
rep('thornwick-mill.md', '| Setting | The game opens |\n|---|---|\n| Easy | At dawn, six hours before noon. There is time for everything |\n| Normal | At eight o\'clock: four hours |\n| Hard | At nine o\'clock: three hours |',
    '| Setting | Deadline |\n|---|---|\n| Easy | Noon. The game opens at dawn: six hours. There is time for everything |\n| Normal | Noon. The game opens at eight o\'clock: four hours |\n| Hard | Noon. The game opens at nine o\'clock: three hours |')
rep('library-lost-things.md', '| Setting | The game opens |\n|---|---|\n| Easy | At three o\'clock, with no clock at all: the books wait until the heroes are done |\n| Normal | At ten past three in the morning: three hours fifty minutes |\n| Hard | At four o\'clock: three hours |',
    '| Setting | Deadline |\n|---|---|\n| Easy | No time limit. The game opens at three o\'clock, and the books wait until the heroes are done |\n| Normal | First light, at seven. The game opens at ten past three in the morning: three hours and fifty minutes |\n| Hard | First light, at seven. The game opens at four o\'clock: three hours |')

# ---- Thornwick Mill, fights
rep('thornwick-mill.md', '| At the mill | Square |\n|---|---|', '**At the mill**\n\n| Token | Square |\n|---|---|')
rep('thornwick-mill.md', '| If the party never goes to the mill | Square |\n|---|---|\n| When and where | The roughs find the party on the road, the first time it leaves Fenn Hall. Lay Lynx on its own as the road |\n',
    '**If the party never goes to the mill,** the roughs find it on the road, the first time it leaves Fenn Hall. Lay Lynx on its own as the road.\n\n| Token | Square |\n|---|---|\n')
rep('thornwick-mill.md', '- **They attack in round 1.** The roughs come in at a run and are already close: on his first turn every rough moves up to the nearest hero and attacks. None of them waits, hangs back or spends round 1 only moving.\n- **If a rough cannot reach a hero in one move** (the heroes are on the far side of the mill, or down the trapdoor), place the roughs instead on the free squares 3 squares from the nearest hero.\n- **After the fight:** one rough carries a purse of 5 gold in new coins stamped with the Fenn crest. That purse, or a caught rough\'s word, is a piece of proof.',
    '| Special rule | Detail |\n|---|---|\n| They attack in round 1 | The roughs come in at a run and are already close: on his first turn every rough moves up to the nearest hero and attacks. None of them waits, hangs back or spends round 1 only moving |\n| If a rough cannot reach a hero in one move (the heroes are on the far side of the mill, or down the trapdoor) | Place the roughs instead on the free squares 3 squares from the nearest hero |\n| After the fight | One rough carries a purse of 5 gold in new coins stamped with the Fenn crest. That purse, or a caught rough\'s word, is a piece of proof |')
rep('thornwick-mill.md', '| At the gallows | Square |\n|---|---|', '**At the gallows**\n\n| Token | Square |\n|---|---|')
rep('thornwick-mill.md', '| At Fenn Hall | Square |\n|---|---|', '**At Fenn Hall**\n\n| Token | Square |\n|---|---|')

# ---- The Wake at Crowfoot, F2
rep('wake-at-crowfoot.md', '| In the taproom (Raven) | Square |\n|---|---|', '**In the taproom (Raven)**\n\n| Token | Square |\n|---|---|')
rep('wake-at-crowfoot.md', '| In the vault (Adder) | Square |\n|---|---|', '**In the vault (Adder)**\n\n| Token | Square |\n|---|---|')
rep('wake-at-crowfoot.md', '- **In the taproom:** the settles (Raven B2, D2) are difficult to cross. The bar (Raven A4, B4, C4) can be climbed to stand Raised. The hearth (Raven E1) blocks the way.\n- **In the vault:** the stone coffins (Adder C1, B3, D3, C5) can be climbed to stand Raised. The statues in the corners block the way and the view.\n- **Pell\'s lantern** is story only: he swings it about, but it changes nothing in the fight.\n- **When Pell falls** the fight goes on: his guards keep fighting until they are beaten.',
    '| Special rule | Detail |\n|---|---|\n| In the taproom | The settles (Raven B2, D2) are difficult to cross. The bar (Raven A4, B4, C4) can be climbed to stand Raised. The hearth (Raven E1) blocks the way |\n| In the vault | The stone coffins (Adder C1, B3, D3, C5) can be climbed to stand Raised. The statues in the corners block the way and the view |\n| Pell\'s lantern | Story only: he swings it about, but it changes nothing in the fight |\n| When Pell falls | The fight goes on: his guards keep fighting until they are beaten |')

# ---- The Ridge
rep('the-ridge.md', '| In the notch | Square |\n|---|---|', '**In the notch**\n\n| Token | Square |\n|---|---|')
rep('the-ridge.md', '| Heroes: Player 1, 2, 3, 4 | Bat D1, Bat C2, Bat E2, Bat D2 |\n| Starting distance | The nearest hunter starts 2 squares from the heroes |', '| Heroes: Player 1, 2, 3, 4 | Bat D1, Bat C2, Bat E2, Bat D2 |\n\n**Starting distance, in the notch:** the nearest hunter starts 2 squares from the heroes.')
rep('the-ridge.md', '| In the eyrie, after F3 | Square |\n|---|---|', '**In the eyrie, after F3**\n\n| Token | Square |\n|---|---|')
rep('the-ridge.md', '| Heroes | Stay where they are |\n| Starting distance | The hunters arrive at the cave mouth, wherever the heroes are |', '| Heroes | Stay where they are |\n\n**Starting distance, in the eyrie:** the hunters arrive at the cave mouth, wherever the heroes are.')
rep('the-ridge.md', '| Trap | None |', '| Trap (0) | None |', 2)
rep('the-ridge.md', '| People | M1, Tallow the lamplighter, on Ram C3, with his long pole |', '| Way on | Into the town. The mission ends here |\n| People | M1, Tallow the lamplighter, on Ram C3, with his long pole |')
# ---- Valley Road
rep('valley-road.md', '| People | M3, Tallow the lamplighter, on Ram C3, with his long pole |', '| Way on | Into the town. The mission ends here |\n| People | M3, Tallow the lamplighter, on Ram C3, with his long pole |')

# ---- Goblin Market, F3: the chest is furniture under the toad, not a second token on his square
rep('goblin-market.md', '| The chest | Hawk C5 |\n| Old Gobblechops (boss token B1), asleep on top of it | Hawk C4, D4, C5 and D5 |', '| Old Gobblechops (boss token B1), asleep on top of the chest | Hawk C4, D4, C5 and D5 |')
rep('goblin-market.md', '- **The rug** (Hawk C3) is ordinary floor.\n- **He never flees** once the fight has begun.', '| Special rule | Detail |\n|---|---|\n| The chest | Under him, on Hawk C5 |\n| The rug (Hawk C3) | Ordinary floor |\n| He never flees | Once the fight has begun |')

# ---- The Library
rep('library-lost-things.md', '**Expected loot** for the scorecard: 120 for 4 heroes and 95 for 3.\n\n# PART 4', 'Example win speech: "Congratulations! You fought your way through the ink imps in the bindery, beat Brother Ashe on the roof before he could tear the page, and Old Mappa has shown you where the shard fell. That\'s a win."\n\n**Expected loot** for the scorecard: 120 for 4 heroes and 95 for 3.\n\n# PART 4')
print('all replacements made')
