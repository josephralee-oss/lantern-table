# Hero level 3 in the simulator: status

2 January 2027, 01:30. Simulator only. Nothing at hero level 3 has been tested AI to AI.

**Built** (`best.py`, `LEVEL=3`): hit points; Champion; Sneak Attack 2d6; Life Domain; slots (level 1: Pip 4, Sereth 4, Corin 4, Tamsin 3; level 2: Pip, Sereth and Corin 2, used for a level 1 spell only when no level 1 slot is left); Spiritual Weapon; Misty Step; Scorching Ray; Evoker; Hunter; Tamsin's Healing Touch; Cutting words. As flags: Pip `aid`; Corin `holdperson`, `invisibility`; kit `plus1`, `shield1`, `ring`, `plate`, `mmwand`. Switches for before and after: `NOCHAMPION`, `NOHUNTER`, `NOCUTTING`.

**Not built:** Thief (quick use, free climbing); the level 2 scroll; Cloak of Elvenkind, Bag of Holding; from hero level 2 still: quick dash, Iron grip (no foe here disarms or grabs). The engine does not stop two slot spells in one turn (ruling R15).

**Habits are guessed,** not fitted: Pip casts Spiritual Weapon on his first free bonus action and strikes with it every turn (and does not open with Bless while he has a level 2 slot); Sereth uses Scorching Ray in rounds 1 to 3 while a level 2 slot lasts, after Sleep's round; Misty Step when a foe is beside him; Cutting words when the hero hit is on 10 or fewer hit points, is Corin himself, or two inspirations are left.

**Unchanged check:** hero levels 1 and 2 give the same figures before and after the build (600 missions each: falls 1.8017 and 0.2433).

**Replay of the recorded hero level 3 fights** (`RLEVEL=3 RMAP=mapshop RSTEP=2.2 python3 replay_l2.py`; 8 fights at the Map Shop, old heroes, each from its own recorded start, 300 plays):

| | Real | Engine |
|---|---|---|
| Hit points lost | 68.1 | 61.3 |
| Rounds | 7.9 | 7.1 |
| Falls | 1.12 | 1.22 |
| Round 1 damage taken | 17.5 | 14.1 |

Moves a fight, real against engine: Spiritual Weapon 1.4 against 3.3 (the engine strikes with it more often); Scorching Ray 1.4 against 1.5; Magic Missile 1.0 against 1.5; Sleep 1.0 against 0.7; Pip's Healing Touch 0.6 against 0; Tamsin's plain longbow 3.0 against 6.1.

Close on a first pass with guessed habits, on eight fights whose own spread is wide (20 to 149 hit points lost). Not yet trusted: one map, one party, and the hero level 2 Ridge fights of the same night missed in both directions.

Rulings wanted: `L3-RULINGS.md`.

## 2 January 19:00: brought into line with Joe's rulings (simulator only; pages done at 18:50)

In `best.py`, all behind hero level 3 (the hero level 1 and 2 checks give the same figures before and after: 1.8, 30.6783 and 0.2117, 22.92; hero level 3 moved from 0.0333 to 0.0317 falls):

- Hold Person as ruled: a follower saves at minus 2, a leader at plus 4, never a fight of one creature; no second save; it ends when the held creature takes damage or Corin's concentration goes (`OLDHOLD=1` for the old way).
- The weapon ladder: a plus 1 weapon replaces masterwork's plus 1 to hit (`OLDLADDER=1`: they add).
- One slot spell a turn now covers Spiritual Weapon, Misty Step, Scorching Ray, Hold Person and Faerie Fire.
- Already as ruled, checked in the code: Life Domain only on Healing Word and Healing Touch; Hunter once in each turn she hits; Champion's 19 always; Aid before the mission; Spiritual Weapon no friend for Sneak Attack; invisible as hidden.
- Built: Thief (climbing costs Brannoc nothing extra; caltrops, smoke pellet and flash powder as a bonus action; `NOTHIEF=1` off) and the level 2 scroll (kit `s2scroll`: Scorching Ray once, no slot).

Still not built: Cloak of Elvenkind, Bag of Holding (left out on purpose: neither changes a fight); quick dash; Iron grip. Habits are still guessed. Nothing at hero level 3 has been tested AI to AI; the single-move test set is not written yet.
