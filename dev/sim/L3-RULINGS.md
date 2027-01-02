# Hero level 3: every move, and what needs Joe's ruling

2 January 2027. Read against `v12/stage-levelup.md`, `heroes/*.md` Part 2, `kit-10.md`, `campaign.md` (Kit finds) and `lantern.md`. "Seen" is uses in the 8 recorded hero level 3 fights (the Map Shop, campaign step 2.2, old heroes only). Brannoc and Corin have never played at hero level 3. Nothing here has been tested AI to AI.

## 1. What hero level 3 adds, move by move

| Move | Who | The card says | Seen | In the simulator | Ruling |
|---|---|---|---|---|---|
| Hit points | All | +8 Hilda and Tamsin, +7 Brannoc and Pip, +6 Corin, +5 Sereth | every fight | Built | Standard |
| Champion | Hilda | Critical hit on 19 or 20 | not recorded by name | Built | R1 |
| Sneak Attack 2d6 | Brannoc | Was 1d6 | never | Built | Standard |
| Thief | Brannoc | Climbing is free. Bonus action for an item or thieves' tools | never | Not built | R2 |
| Level 1 slots | Pip 4, Sereth 4, Corin 4, Tamsin 3 | | every fight | Built | Standard |
| Level 2 slots | Pip, Sereth, Corin: 2 | | every fight | Built | R3, R4 |
| Life Domain | Pip | Healing spells heal 2 more, 3 with level two slots | not recorded by name | Built | R5 |
| Aid (S14) | Pip | Level 2, action. Up to 3 creatures within 6 squares gain 5 hit points and 5 maximum hit points for 8 hours | 1 | Built as a flag (cast before the mission) | R6 |
| Spiritual Weapon (S17) | Pip | Level 2, bonus action, concentration. Spell attack, 1d8 plus wisdom, within 12 squares; bonus action later to move it 4 and attack again | 11 | Built | R7 |
| Misty Step (S15) | Sereth | Level 2, bonus action. Teleports up to 6 squares to a space he can see | 2 | Built | Standard (no free swing on a teleport: `lantern.md`, Free swings) |
| Scorching Ray (S16) | Sereth | Level 2, action. Three rays within 24 squares, a spell attack each, 2d6 fire | 11 | Built | Standard |
| Evoker | Sereth | Friends in his area spells pass the save and take no damage | not recorded by name | Built (Burning Hands) | Standard |
| Hunter | Tamsin | Once a turn, a weapon hit on a foe that is already hurt does 1d8 more | not recorded by name | Built | R8 |
| Healing Touch (S8) | Tamsin | Level 1, action. A creature touched heals 2d8 plus her spell modifier | 2 | Built | Standard |
| Cutting words | Corin | When a foe within 12 squares makes an attack or a check, spend one Bardic Inspiration to take 1d6 off its roll. Reaction | never | Built | R9 |
| Hold Person (S51) | Corin | Level 2, concentration. A humanoid within 12 squares makes a wisdom save or is paralysed; it saves again at the end of each of its turns | never | Built as a flag, off | R10 |
| Invisibility (S43) | Corin | Level 2, concentration. A friend touched is invisible for up to an hour, until they attack or cast | never | Built as a flag (one hero, first fight) | R11 |
| Second pick | All | One more from entries 1 to 10 of the hero's own pool | every fight | Built (the hero level 2 flags) | Standard: every entry was ruled on at hero level 2 |
| Kit finds | All | Three a mission: two fine, one rare. The trader sells rare | | | |
| Plus 1 weapon | Anyone | Plus 1 to hit and damage, magic | never | Built | R12 |
| Plus 1 shield | Hilda, Pip | 1 more armour class than a shield | never | Built | R13 |
| Ring of Protection | Anyone | Plus 1 armour class and plus 1 to every save | never | Built | R13 |
| Plate armour | Hilda | Armour class 18 | never | Built | R13 |
| Wand of magic missiles | Sereth | Three charges, back each mission: Magic Missile without a slot | 1 | Built | Standard |
| Spell scroll, level 2 | Sereth | A level 2 spell of your choosing for him: cast once, or copy | never | Not built | R14 |

## 2. Rulings wanted

Each has the gap, the options, and what the simulator does today.

| No. | Question | Options | Simulator today |
|---|---|---|---|
| R1 | Champion against a sleeping or paralysed foe. `lantern.md` says there "only a natural 20 is a critical hit". Does her 19 still count? | A: yes, 19 or 20 always. B: only 20 against a sleeper | A |
| R2 | Thief's "bonus action for an item". A potion is already a bonus action for everyone. Throwing a flask (alchemist's fire, oil), reading a scroll, caltrops and the healer's kit are actions. Does quick use make them bonus actions, so Brannoc can stab and throw fire in the same turn? | A: every one-use card. B: everything but cards that make an attack or do damage. C: only thieves' tools and cards used on himself | Not built |
| R3 | A level 1 spell cast with a level 2 slot. `lantern.md` allows it only when no level 1 slot is left, and says nothing about it being stronger (the printed game adds a die or a target). | A: no stronger (as written). B: stronger, as the printed game. | A |
| R4 | May a player choose a level 2 slot while level 1 slots are left? Matters only if R3 is B, or for Life Domain's plus 3. | A: no (as written). B: yes | A |
| R5 | Life Domain: does "healing spells" cover Aid, Divine Spark (Channel Divinity) and Prayer of mending (a pick)? None is called a healing spell on its card. | A: spell cards that heal only (Healing Word, Healing Touch; later Prayer of Healing, Mass Healing Word). B: Aid too. C: anything of Pip's that heals | A |
| R6 | Aid: can it be cast before the first fight and last the mission (8 hours on the clock)? And does it stand up a hero who is down (5 hit points)? | Before the mission: yes or no. On a downed hero: yes or no | Yes, before the mission; not used on the downed |
| R7 | Spiritual Weapon: (a) does it count as "a friend next to the target" for Sneak Attack? (b) Blessed strikes (a pick: "a mace hit does 1d8 more") on its hits? (c) Pip cannot keep Bless and the weapon at once: both are concentration. Is that intended? | (a) no or yes. (b) no or yes. (c) yes, or make the weapon not concentration | (a) no, (b) no, (c) one at a time |
| R8 | Hunter: "once a turn". On her own turn only, or also on a free swing in someone else's turn? | A: once in each turn she hits (her own and others'). B: once a round | A |
| R9 | Cutting words: when does Lantern ask? "A reaction to a friend being attacked" is asked before the roll (Shield wall); "a reaction to being hit" after the hit (Shield); "any reaction" only when it could change the result. Cutting words fits all three lines. | A: after the foe's roll, only when 1d6 could turn a hit into a miss. B: before the roll, every attack in range (slow, and most are wasted). Also: may it be used on a foe's save? The card says attack or check | A; attacks only |
| R10 | Hold Person: (a) who is a "humanoid"? No map marks it. (b) May it hold a leader or a boss? Held for two rounds, a boss fight is over; Hammer blow is "never a leader or boss". (c) Paralysed: does the foe lose its whole turn? The card gives only "attacks on it have advantage". | (a) Lantern judges from the foe's description, or the maps mark it. (b) yes / yes but the leader saves with advantage / no. (c) yes, as the printed game | (a) any foe, (b) yes, (c) yes; off unless asked for |
| R11 | Invisibility in a fight. `lantern.md` has no line for "invisible". | A: as hidden (advantage on the first attack, foes attack it with disadvantage, it ends when they attack or cast). B: foes cannot choose them as a target at all until it ends | A |
| R12 | Plus 1 weapon on a weapon that already says "Plus 1 to hit" (masterwork) or "Plus 1 damage" (barbed arrows). | A: they add up (plus 2 to hit). B: the plus 1 weapon replaces masterwork. | A: both add |
| R13 | Armour class by hero level 3. Plate (18), a plus 1 shield (3), Ring of Protection (1) and Shield of faith (2) take Hilda to 24; the pages' foes add 4 or 5 to hit. Is there a ceiling, or a limit on how many of these one hero may hold? | A: no limit. B: a ceiling (say 21). C: kit finds spread so no hero gets more than one armour item a campaign | No limit |
| R14 | A level 2 scroll "of your choosing": which spells may be chosen? | A: only his own cards (Misty Step, Scorching Ray, Invisibility at hero level 4). B: any level 2 wizard spell in the printed game | Not built |
| R15 | Two slot spells in one turn. In job 120 Lantern offered Healing Word and Faerie Fire together, then withdrew it ("only one slot spell fits in a turn"). The pages do not say so. At hero level 3 it matters every turn: Spiritual Weapon or Misty Step (bonus action, slot) with Scorching Ray or Healing Touch (action, slot). | A: one slot spell a turn; the other must be a cantrip. B: no limit | Partly A already: table play will not pair Healing Word or Ensnaring Strike with a slot action; the hero level 3 bonus-action spells are not yet held to it |

## 3. Page edits these need (none made; the runner is busy and they want your go)

- `lantern.md`, Turns, "A bonus action: only if something grants one" lists potion, off-hand, Healing Word, Second Wind, Cunning Action. Add Spiritual Weapon, Misty Step and Thief's quick use.
- `lantern.md`, Spell slots: the answer to R3, R4 and R15.
- `lantern.md`, What changes a roll: a line for "invisible" (R11) and Champion against a sleeper (R1).
- `stage-levelup.md` section 6: Cutting words' card line ("I'll ask") to match R9.

## 4. Pencilled by Joe, 2 January 09:26 (NOT yet written into the pages or the simulator)

Joe wants to look at the simulator before its baseline changes. Nothing below is in `v12/` or `best.py` yet.

| No. | Pencilled |
|---|---|
| R1 | Yes: a 19 always crits |
| R2 | Yes: any one-use card except those that attack or do damage |
| R3 | Yes: no stronger |
| R4 | Yes (09:32): no choice; a level 2 slot is used only when no level 1 slot is left |
| R5 | Joe's rule (09:35): Life Domain covers healing only, and any card that gives hit points but is not healing says "Not healing" on the card. So Aid's card gets "Not healing"; Divine Spark and Prayer of mending get the same words where they are written |
| R6 | Yes: before the mission, and it stands up a downed hero |
| R7 | Yes: not a friend for Sneak Attack, no Blessed strikes, stays concentration |
| R8 | Yes: once in each turn she hits |
| R9 | Yes for now: asked after the roll, only when it could turn a hit. Joe: could mean a lot of back and forth unless the app handles it |
| R10 | Yes: Lantern judges humanoid; followers held, a leader saves with advantage, a boss never. Joe: possibly underpowered |
| R11 | Yes: as hidden |
| R12 | Yes (09:35): a ladder. Plain, masterwork (plus 1 to hit), plus 1 weapon (plus 1 to hit and damage, magic). A hero holds one step; the trader upgrades a masterwork weapon to plus 1 (price to be set). A plus 2 step is held back for a later hero level |
| R13 | Removed: no ceiling and no kit limit. A high armour class is fine; other damage types come later |
| R14 | Yes: his own cards only |
| R15 | Yes: one slot spell a turn |
| R16 | **Not a ruling after all (2 Jan, 11:40).** `lantern.md`, Fights, already says a fight's On the squares table "names its hiding squares, cover, height, traps and timers: use those and no others". Lantern was following the page; the engine was not. Engine fixed |

## 5. Joe, 2 January 17:30 and 17:36 (to be written into the pages once the runner is idle)

| Item | Ruling |
|---|---|
| Go | Write the hero level 3 rulings into the pages (16:13), and Lantern's fix list from the day's runs, when the runner is idle |
| R9 Cutting words | Yes: asked after the roll when it could turn a hit. The app can handle it |
| R10 Hold Person, replaces the 09:26 ruling | Any humanoid follower or leader; never a boss. A wisdom save against Corin's spell difficulty, like every other save in the game, set so that a follower fails about 65% of the time and a leader about 35%: with foes saving at plus 1 against 13 that is **a follower at minus 2 and a leader at plus 4**. No save again each turn: it stays held while Corin concentrates, or until the held creature takes damage. Held: it loses its turns, and attacks on it have advantage |
| R12 prices | Plain to masterwork 70 (was 80). Masterwork to plus 1 weapon 70. A plus 1 weapon bought outright as a special 100 (was 80): Joe does not mind it undercutting the ladder |
| Cover from creatures | None for now (clash 205) |
| On the squares tables for the other 15 maps | Not needed: leave the maps as they are |
| The Dragon cave's hiding square | Bat E3, confirmed from a drawing of the two tiles |
| Cards and rules | Mirror each other: every card change goes into the rules page and the print pack together. Card changes go into the kit 11 draft print canvas; kit 10 stays as printed |
| Test handler | Go to fix the repeated roll (a roll given with the choice is asked for again and the second one used) |
| Another runner window | Not for now |
