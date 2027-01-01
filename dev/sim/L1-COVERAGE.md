# Hero level 1 in the simulator (`best.py`): what is in, checked, built, or left out

Started 1 January 2027, 13:35. Sources read: the six hero pages, `stage-heroes.md` (pick entries, kit choices), `kit-10.md` (spell cards, one-use cards), `lantern.md` (fight rules). "Checked" means the engine's lines were read beside the card. "Built 1 Jan" rows were missing until today. A smoke test plays every move on random turns: 47 different moves, no failures.

Still to do is at the foot. Table play uses only the habits fitted to recorded games, so new moves change best play, not table play, unless a flag or a setting is given.

## Sheets and weapons

| Thing | State |
|---|---|
| Hit points, armour class, move, initiative, saves, slots, all six | In, checked |
| Hilda: hammer and shield, twin axes loadout, two thrown handaxes | In, checked |
| Pip: mace, shield, Halfling luck on attacks | In, checked. Halfling luck on his saves: built 1 Jan |
| Tamsin: longbow, twin blades loadout | In, checked (bug check at 10:10) |
| Sereth: wand, dagger | Dagger as a move: built 1 Jan |
| Brannoc: shortsword and dagger, bow loadout, thrown dagger, Sneak Attack | In, checked. **Wrong until today:** the off-hand dagger rolled 1d6; the card is 1d4. Fixed |
| Corin: rapier | In, checked |

## Spells and starting traits

| Thing | State |
|---|---|
| Sacred Flame, Healing Word, Healing Touch | In, checked |
| Bless | In, checked 1 Jan (one save was missing, fixed) |
| Fire Bolt, Magic Missile, Shield, Mage Armor, Burning Hands | In, checked |
| Sleep | In, checked 1 Jan (**was wrong**: two lost turns; fixed) |
| Hunter's Mark, Favoured enemy, Ensnaring Strike | In, checked |
| Vicious Mockery, Dissonant Whispers, Bardic Inspiration | In, checked |
| Second Wind | In, checked |
| Charm Person, Minor Illusion, Guidance, Mage Hand | Left out on purpose: not fight spells (Joe's rulings, clashes 173, 179) |
| Dwarf, Elf, Gnome traits; Natural explorer; Expert hands | No effect in these fights (no poison, dark or foe magic at hero level 1) |

## Picks (Now pools) and upgrades

| Thing | State |
|---|---|
| Tough, Alert, Fleet-footed, Savage attacker, Rally | In, checked |
| Lucky | **Wrong until today:** only Sereth could hold it, and only on a missed attack. Now any holder; also saves a rolled 1 |
| Healer | Built 1 Jan: the action in a fight, and free between fights, 1d6 plus 4, once per friend per mission |
| Shield bash | Built 1 Jan: once a fight, after a hammer hit, the foe is shoved a square |
| Tavern brawler | Built 1 Jan: punch 1d4 plus strength and a shove |
| Magic initiate (Fire Bolt) for Pip | In, checked |
| Clear vision | Built 1 Jan: ignores smoke |
| Skilled, Keen senses, Pack mule, Monster sense, Magic initiate (Guidance, Mage Hand, Minor Illusion) | No effect inside a fight. Search and talk are not in this engine |
| Masterwork weapons, reinforced shield, studded leather, fine robes, barbed arrows, focusing wand, fine lute, blessed symbol, Brannoc's crossbow, annotated spellbook | In, checked. Tamsin's masterwork blades now a flag of their own (it shared the bow's) |
| Hilda's longbow; light crossbow for Pip, Sereth, Corin; balanced axes | Built 1 Jan. Two hands: a shield is down until the next turn |
| Breastplate (same armour class), fine thieves' tools | No effect in a fight |

## One-use cards

| Card | State |
|---|---|
| Healing potion, greater healing, flash powder, alchemist's fire, flask of oil | In, checked |
| Caltrops | Built 1 Jan, as the card and as Lantern ran it in test 94: dexterity save 13 or 1 damage and the move stops |
| Smoke pellet | Built 1 Jan: a 2 by 2 cloud to the end of the thrower's next turn; attacks from, into or through it at disadvantage, both sides |
| Potion of heroism, potion of resistance, potion of fire breath | Built 1 Jan |
| Scroll: Invisibility, Scroll of Revival | Built 1 Jan |
| Holy water | Built 1 Jan; does nothing on the two hero level 1 maps run so far (no undead) |
| Antitoxin, potions of climbing and water breathing, oil of slipperiness, Mending salve | Cannot matter in these fights: no poison, climbing checks, water, grapples by foes, or lasting injuries in the engine |

## Fight rules

| Rule | State |
|---|---|
| Turns, one initiative roll for the leader and one for the followers, free swings, ranged attack beside a foe, advantage on a sleeper with no automatic critical, death saves, out cold | In, checked |
| Dodge | In |
| Help, Disengage, Disarm | Built 1 Jan |
| Dash | Inside "go for the receipt" only; a hero who cannot reach a foe walks as near as the move allows |
| Cover (plus 2, plus 5) and height (plus 2 to a ranged attack from a Raised square) | Built 1 Jan from the printed tile squares (carried over from the older engine). Creatures give no cover: the rules page does not say they do |
| Difficult, Climb and Swim squares cost 2 | In (the board) |
| Hiding (Stealth 12 on a square that hides; advantage on the next attack; foes go for a hero they can see) | Built 1 Jan. Needs each fight's hiding squares as data: see below |
| Grapple, shove without a pick, knocked flat | Not built. No hero level 1 card uses them; Hammer blow and Iron grip are hero level 2 |

## Before the fight (built 1 January, 13:45)

Settings for each fight, all off unless given (`BTF='{"0": {"first_strike": 1}}'`, or a map's own table). Each tested on and off on the first fight of both maps, table play, 3000 fights. Hit points lost against the same fight with nothing set (1.00 = no change):

| Setting | Dragon, old party | Dragon, new party | Mill, old party | Mill, new party |
|---|---|---|---|---|
| First spell (Bless, Hunter's Mark) | 0.86 | 0.89 | 0.87 | 0.90 |
| First strike (one hero, unseen) | 0.71 | 0.92 | 0.75 | 0.72 |
| Leader asleep | 0.80 | 0.75 | 0.82 | 0.79 |
| Snare laid | 0.76 | 0.77 | 0.88 | 0.88 |
| Hide first | 0.98 | 0.98 | 0.97 | 0.93 |
| Choose your ground | 0.85 | 0.75 | 1.00 | 1.00 |
| Ambush by foes | 1.79 | 1.50 | 1.83 | 1.54 |
| First spell and first strike together | 0.61 | 0.83 | 0.65 | 0.61 |
| The two multiplied | 0.61 | 0.82 | 0.65 | 0.65 |

- **Ambush: 1.5 to 1.8.** The played games gave about 1.5 on hit points lost (DRIFT.md). The engine and the records agree.
- **Two settings together come out at the product of the two**, in all four cases. Joe's assumption of a multiplier for each variable holds for this pair.
- **Leader asleep: about 0.8 here** against 0.3 to 0.5 in the records. Not a clash yet: the records are optional fights against one big sleeping foe; these are leaders with followers still awake. To be checked on a lone-boss fight.
- **Choose your ground** helps only where the start squares differ in distance (the Dragon's road, not the Mill).
- **First strike for the new party on the Dragon (0.92):** the habit sends Brannoc up alone to stab, and he is then the nearest hero.

## Checked against the recorded games (1 January, 13:47)

3,900 recorded hero rolls in `dev/tests/scenarios/*-transcript.md`, each with the number Lantern asked for and the damage it rolled:

| Hero and move | Lantern: needs, damage | Engine |
|---|---|---|
| Hilda, warhammer | 7, 1d8+3 | Same |
| Hilda, thrown handaxe | 7, 1d6+3 | Same |
| Pip, mace | 9, 1d6+1 | Same |
| Pip and Sereth, Fire Bolt | 7, 1d10 | Same |
| Tamsin, longbow | 7, 1d8+4 (she holds barbed arrows on that card); with Hunter's Mark 1d8+1d6+4 | Same with the barbed flag |
| Sereth, dagger | 8, 1d4+2 | Same |
| Corin, rapier | 8, 1d8+2 | Same |
| Corin, thrown dagger | 8, 1d4+2 | Was missing: built |
| Brannoc, rapier | 8, 1d8+2, one attack; with Sneak Attack 1d8+1d6+2 | He found a rapier in that game (a kit find, card 41). The engine gave him his sheet's shortsword and dagger. Flag `rapier` added so a replay uses what he held |
| Brannoc, thrown dagger; shortbow | 8, 1d4+2; 8, 1d6+2 | Same |
| Thrown flasks (alchemist's fire 1d4, oil) | 9 for Hilda and Pip, 8 for Sereth | Same |

No Lantern fault found in the numbers. Saves, conditions and once-a-fight uses are still to be checked the same way.

**Pip's slots (the new-heroes game): a recorder fault, not Lantern's.** Lantern's own lines run 2, 1, 0 and "slots 0 of 2" into the vault. The record's second fight says he starts with 2. The recorder wrote his maximum. Its page (`v12/app/recorder.md`) needs the line tightened when no test is running.

## Replayed against the recorded fights (1 January, 13:53)

`replay_best.py` (new: the older replay tools only drive the older engine). 33 recorded natural-play hero level 1 fights in `dev/tests/l1-records` (no test brief told the players what to do), each started in the engine from its own recorded squares, hit points, slots, cards, loadout, foe numbers and turn order, and played 400 times.

| Fight, party | Fights | Damage taken: real, engine | Rounds: real, engine | Falls: real, engine | Where the real fights sit in the engine's spread |
|---|---|---|---|---|---|
| Road, new heroes | 10 | 13.8, 12.2 | 3.10, 3.18 | 0.50, 0.36 | 58% |
| Road, old heroes | 12 | 12.3, 11.9 | 3.33, 3.34 | 0.67, 0.59 | 53% |
| Vault, new heroes | 11 | 15.4, 15.2 | 3.55, 4.18 | 0.64, 0.64 | 53% |

50% would be dead centre. Before the habits were refitted the road fight with the new heroes read 13.8 against 10.3 and sat at 66%.

**The habits were the gap, not the rules.** Move by move, real tables and the engine's old habits differed widely:

| Hero | Real tables (33 fights) | The old habit | Now |
|---|---|---|---|
| Hilda | Dodges on 28 of 91 turns: walks up and holds the line | Never dodged | Dodge 38% of turns |
| Sereth | Never cast Sleep in 12 fights; Fire Bolt, Shield when hit | Sleep in rounds 1 and 2 | No Sleep |
| Pip | Bless in 4 of 33 fights; Dodge about a fifth of turns; Healing Word when a friend is hurt | Bless every fight | Bless 15%, Dodge 20% |
| Tamsin | Hunter's Mark in round 1 in half the fights, rarely after; Ensnaring Strike a quarter | Marked every turn she could | As recorded |
| Corin | Dissonant Whispers to open the vault fight (6 of 11); Bardic Inspiration under half the time | Inspiration every round 1, no Whispers | As recorded |
| Brannoc | Blade in round 1, then often his bow | Blade throughout | Not yet refitted: the blades loadout has no bow move in the engine |

`HABIT=old` gives the 31 December habits back. Effect on the whole Dragon mission (table play, 2000): old heroes 2.07 to 1.87 falls, new heroes 2.30 to 2.37; the Mill 1.14 to 1.10 and 1.10 to 1.02.

Still different after refitting: the vault fight runs half a round longer in the engine (4.18 against 3.55).

## Part 4 (1 January, 14:02)

- **Brannoc's bow** is a move in the blades loadout, with the recorded habit (his bow on about half his later road turns).
- **The tripwire's save was 10 in the engine; the records say 11** (Brannoc asked for 7 or more on 13 of 14). Fixed.
- **Recorded dice agree:** Second Wind d10; Healing Word two d4 (23 cases); Healing Touch two d8.
- **A lone sleeping boss (Grumblegut as recorded: 68 hit points, two attacks of 2d6+5), table play, 3000 fights:**

| Setting | Old heroes: hit points lost | New heroes |
|---|---|---|
| Asleep | 0.90 | 0.91 |
| First strike | 0.82 | 0.93 |
| Asleep and first strike | 0.81 | 0.87 |
| Asleep, first spell and first strike | 0.71 | 0.80 |

**This does not agree with the played games.** The records give a sleeping optional foe 0.3 to 0.5 of the cost of an awake one (12 fights against 3), and 0.75 falls a fight where the engine gives 1.7 to 2.5. Either the engine's sleeper is too weak (it sleeps through round 1 only, and gives one hero one unseen blow) or the three awake fights in the records are too few to lean on. Not resolved: it needs the recorded sleeping-boss fights replayed turn by turn.

- **Headline figures, table play with the fitted habits and everything above, 3000 missions a party:** the Dragon 1.87 to 3.17 falls and 6% to 29% lost (this morning 1.71 to 2.77, 9% to 21%); the Mill 0.97 to 2.06 and 2% to 13% (1.03 to 2.09, 2% to 13%). These are whole missions at rating 1000 with a trap before each fight. The recorded fights replayed above were single fights from rating 900 pages, which is why those agree and a whole mission still reads harder than the three real ones.

## The vault's "extra half round", worked out (15:19, 1 January)

Not an engine fault: the recorded fights were cut short. Seven of the eleven recorded vault fights stop at the test run's round limit with a foe still standing ("not finished in this part of the transcript"), so their rounds are a floor. Round by round from the same starts:

| | Real | Engine |
|---|---|---|
| Foes' hit points gone (of 34) by the end of round 1 | 16.8 | 12.2 |
| By the end of round 2 | 24.6 | 20.8 |
| By the end of round 3 | 25.3 | 27.1 |
| Fights finished by the end of round 3 | 3 of 10 | 38% |
| Damage the heroes took, to the last round the record has whole | 10.9 | 12.5 |

- Fight length agrees once like is compared with like (30% and 38% over by round 3).
- **What is left:** real tables hit harder in round 1 (about 4 more of the foes' 34 hit points), and the engine catches up by round 3. The engine's heroes spend more round 1 turns on the receipt (1.6 a fight against 1.3) and take 15% more damage to the same point. Small, and in the habits, not the rules.
- `replay_best.py` now prints this like-for-like table for every fight, and the three road-fight groups agree on it too (11.9 and 11.6; 11.8 and 11.1).

## Still to do

1. (Done.)
2. Hiding squares, cover and height for the fights as data. Found while reading the tiles: the Dragon map's draft table gives long grass on Lynx E3 to E5, but column E of that tile is hedge. That cell is wrong and needs Joe's eye.
3. Each move checked against how Lantern ran it in the recorded AI-to-AI tests (dev/tests/scenarios), and recorded fights replayed through the engine.
4. Whether the replay tools (`lockstep.py`, `dicereplay.py`, `replay.py`, `rounds_compare.py`, `mirror_v12.py`) work with this engine.
5. (Done: a recorder fault.)
6. (Done: `replay_best.py`.)
7. (Settled: the sleeping foe. The records, like for like, give 0.78; the engine 0.8 to 0.9. See DRIFT.md.) (Settled: the vault's half round was cut-off records.) Open: foes' saves against the transcripts (Lantern rolls them without saying the number needed); hiding squares by fight (the Dragon's table corrected, clash 202: none on the road, Bat E3 in the cave); a whole recorded mission replayed, not only single fights.

## Effects a map can add (built 1 January 2027, evening)

Joe's frame: measure what a variable causes, not what it is. Seven effects plus a deadline. State in `best.py`:

| Effect | In the simulator | Checked against recorded play |
|---|---|---|
| Turns to reach a target | Yes (path costs) | Yes |
| Foes that can attack one hero at once | Yes, now reported ("most foes on one hero") | No |
| Bonus or penalty on attacks (cover, height) | Yes, now for foes that shoot too | Partly |
| Free turns before round 1 | Yes (`BTF`) | Yes |
| Hit points lost outside the blows | Yes (traps on the way and on the squares) | Partly |
| Foes arriving later | Yes, new (`ADD` late and more) | No |
| Hero actions not attacking, and a deadline | Yes, new on any fight (`ADD` goal) | Vault only |
| Foes that shoot | Yes, new (`ADD` ranged, range) | No |

Not built: someone to protect; a thing to use other than a goal; foes with their own movement costs (the Pirates swim); reading a generated map. Only the Dragon and the Mill are loaded.

`effects_alone.py` plays each effect alone on the four fights; results in `dev/tests/variables/effects-alone-*.json`. With no `ADD` and no `BTF` the engine gives the same numbers as before (checked on 600 missions, same seeds).

## The sweep (set up 1 January 2027, evening)

`load(optional=True, traits=True)` loads the third fight of a map and gives followers their map's own kind (which shoot and how far, Pack hunter: advantage while another foe that is not incapacitated is beside the same hero) at hero level 1 numbers. Off by default: with both off the engine gives the same numbers as before (checked, 600 missions, same seeds).

`sweep.py` plays every fight of the fifteen maps (main, climax, optional) fight by fight at ratings 1000 and 1450, each effect alone, all fifteen parties in turn; results in `dev/tests/variables/sweep-*.jsonl`, one line a cell. About 1,700 cells.

Not in the sweep: a boss's four squares (it stands on one), someone to protect, a thing to use that is not a goal, foes that swim, each map's one-off rules (Crake under the hedge in round 1), the alternative starting squares, the Siege. Traps are the generic one per fight, switched on and off.

## Page-sized fights and the snare (1 January 2027, 21:30)

`load(page=True)` sizes each fight as its rating page does (the map's factors in `cal2.json`). Checked against the pages: the Dragon and the Goblin Market exact at 1000 and 1030, the Mill within 2 hit points, the Mine at hero level 2 the page's five beetles. Off by default, so older numbers stand.

The sweep at page size (`PAGE=1`, six hero level 1 maps, 682 cells, `dev/tests/variables/sweep-page-*.jsonl`) gives the same figures as the plain-sized one within a few points, except: ambush 1.45 to 1.48 (plain 1.6), two more foes 1.41 to 1.45 (plain 1.5), and the lone boss, where first strike is 0.91, asleep 0.92, all three 0.81 (plain 0.86, 0.86, 0.72) and ambush 1.23 (plain 1.46). A bigger fight makes a one-off opening count for less.

The pages with nothing changed, all fifteen parties, fresh party, one trap: falls 1.38 main, 1.34 climax, 2.91 optional at rating 1000. The pages were sized by the older simulator for 0.5 and 1.0. Not yet like for like (party, wear, rating): to check.

A snared foe (Joe, 21:04): it cannot move; it still attacks what it can reach; with nobody in reach it spends its action getting free. Before, the engine took its action.
