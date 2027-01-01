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

## Still to do

1. Before the fight, as settings for each fight, all off by default: first spell, first strike, foe asleep, trap laid, hide first, choose ground, ambush.
2. Hiding squares, cover and height for the fights as data. Found while reading the tiles: the Dragon map's draft table gives long grass on Lynx E3 to E5, but column E of that tile is hedge. That cell is wrong and needs Joe's eye.
3. Each move checked against how Lantern ran it in the recorded AI-to-AI tests (dev/tests/scenarios), and recorded fights replayed through the engine.
4. Whether the replay tools (`lockstep.py`, `dicereplay.py`, `replay.py`, `rounds_compare.py`, `mirror_v12.py`) work with this engine.
5. The Pip slots question in the new-heroes game.
