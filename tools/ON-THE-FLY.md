# Lantern Table: maps built on the fly (route 2)

Design only, 26 December 2026. Nothing here is built. Route 1, maps written by hand, is `tools/GUIDE.md` section 8.

Words: a **campaign step** is a mission's place in the campaign (1.1 to 3.3); a **hero level** is the heroes' level (1 to 6).

## 1. The idea

Lantern builds each mission at the table from a brief and generic map-building instructions. Lantern writes the story, the areas, the tile layout and the people. Every number in a fight comes from a sizing lookup, never from Lantern. The result plays like a hand-built map, and gives far more choice: missions can be offered by what a table enjoys (markets and talk, exploring, stealth, fights).

## 2. What stays fixed

- The campaign spine: the steps, their outcomes and the hero level at each (campaign tables).
- The acolytes (the cloaked figures) arriving at their set points.
- The Lantern Tavern and the hand-built set pieces: the openings, the Siege, the finale.
- The party rating, the scorecard and the step raise.
- Hand-built maps are archived, not deleted. They stay as showpieces and as the test bed for the simulator.

## 3. The inputs

### 3.1 From the campaign and the save

| Input | Where from |
|---|---|
| Campaign step, mission type (locate, get, journey, raid) | Campaign table |
| Win, partial and loss outcomes | Campaign table for the step |
| Hero level, number of heroes, party rating, difficulty | The save |
| Step raise for the campaign step | `tools/GUIDE.md` section 5.2 |
| Audience (young family, all ages) | The save |
| What the table has enjoyed | The save (planned: a line per mission saying what it was like and whether they enjoyed it) |

### 3.2 Chosen by Lantern, from lists

| Choice | From |
|---|---|
| Story, setting, people | Free, inside the mission type and audience |
| Time | The session length: about an hour is 3 or 4 areas, 90 minutes 5 or 6, two hours 7 or 8 (DM file, Keep to time). Sets the areas and the clock |
| Fight shape | One of the shapes in section 4 |
| Combat type for each fight | A foe family matching the story: melee, ranged, magic, beasts, swarms, undead, water, air, people, goblins and the like (section 5) |
| Placement for each fight | Front, back, high ground, packed together, spread out (section 5) |
| Areas and tiles | 3 to 8 areas, each one or two tiles, with ways onward |
| Ingredients | NPC types, puzzles, traps, twists, from a library built out of today's maps |

## 4. Fight shapes

| Shape | Fights |
|---|---|
| A | 2 fights (a main fight and a climax), plus an optional fight (the current hand-built shape) |
| B | 2 fights, plus an avoidable fight guarding loot |
| C | 1 major climax fight |
| D | 2 smaller fights and a major climax |
| E | 4 smaller fights |
| F | 4 optional fights and a final fight |

Each shape shares out the mission's target (about 1.5 heroes down at rating 1000, Normal, 4 heroes) between its fights in fixed shares, settled once with the simulator. An optional or avoidable fight is sized on its own, as now (2.5 drops when it guards a reward, 1 when not).

## 5. Foe families and placement

- **Families:** each is a set of foe kinds with a Nature line, a size (follower, leader, beast) and a type (melee, Ranged with a range, Pack hunter, caster). The kinds already in the hand-built maps are the starting library.
- **Placement tags** change how hard a fight is, so they are inputs to the lookup: front (foes between the heroes and the goal), back (behind the goal), high ground, packed (together), spread.
- **Board tags** (choke point, cover, open floor) are left out at first, and added only where tests show a gap.

## 6. The sizing lookup

Once the shape, family and placement are chosen, a script or table returns each fight's foes, numbers and squares.

| Key | Values |
|---|---|
| Hero level | 1 to 6 |
| Heroes | 3 or 4 |
| Fight role | Main, climax, small, optional, avoidable, final |
| Share of the target | From the shape |
| Family | From section 5 |
| Placement | From section 5 |
| Traps on the way in | 0 to the hero level |

Each row holds a curve, read at party rating + the step raise, and gives the fight as the rating pages do now: every foe's hit points, armour, to-hit, damage and attacks, how many, and which squares. Built offline with the simulator on template boards: of the order of 20,000 rows. A script call, not Lantern's arithmetic.

## 7. Everything else on the map

- **Loot and kit finds:** from the campaign's Kit finds table for the hero level, and the step's expected gold. These must match the standard loadout the step raise was measured with; if the loot changes, re-measure the step raise.
- **Traps:** at least one an area, at most the hero level; the lookup must know how many come before each fight.
- **Clock:** from the time and the number of areas (map guide section 7).
- **Exits:** win, partial and loss, as the campaign table says for the step.
- **Rating section:** expected loot for the scorecard, worked out from the loot placed.

## 8. Recording what was built

Every generated mission is written down whole, as a map file would be: areas, tiles, every foe with its numbers and squares, traps, loot, clock, exits, and the lookup rows used. It goes in the save notes (in play) and in the test record (in tests). Without it, a fight can't be mirrored or debugged (`tools/GUIDE.md` section 7).

## 9. Testing it

1. Rebuild the Hollow Moon Circus, which Lantern improvised in K5W, from a brief and the lookup, and compare.
2. AI-to-AI tests of generated missions at rating 1000 with the standard loadout, mirrored fight by fight as for hand-built maps.
3. A test is passed when generated missions land on the same targets as hand-built ones: about 1.5 drops at 1000, each main fight 35 to 45% of party HP.

## 10. Open questions

- **Option-only mode:** today Lantern may let players do things not on the list. A stricter mode with only listed options would make missions easier to rate. Keep the free mode too (it's too good to lose), rate on the listed options only, then raise the difficulty for free play if tests show it's easier.
- How many families and placements are needed before the lookup is worth building.
- Whether template boards are close enough to real layouts, or board tags are needed from the start.
- How a map used at several campaign steps is handled (`tools/GUIDE.md` section 8.3).

## 11. Order of work

1. Settle the simulator (hero level 4 tests, the Mine, the step raise in the DM file).
2. Agree this spec.
3. Build the foe families and template boards from today's maps.
4. Build the lookup offline.
5. Write Lantern's generic map-building instructions (replacing map guide section 1).
6. Test with the Hollow Moon Circus, then generated missions.
