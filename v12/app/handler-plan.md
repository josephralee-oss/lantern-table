# The handler: plan for Joe to agree (29 December 2026)

Not built yet. This page is the plan. When agreed, it becomes the handler's instruction page and, later, the app's specification.

## The three parts

| Part | Does | Played by |
|---|---|---|
| The players | Speak, choose, roll | A players AI in tests; real people in human testing |
| The handler | The app's jobs, and nothing else | A simple AI now; app code later |
| Lantern | Runs the game from the rules | Sonnet at low effort |

Lantern gets the same messages whoever plays the handler.

## 1. What the handler does

| Players say | Handler |
|---|---|
| Anything without the wake word "Lantern" | Stays silent. Lantern is not called |
| "Lantern, continue", when Lantern's last reply had parts still unread | Reads the next part. Lantern is not called |
| "Lantern, repeat" / "repeat the last bit" | Says the last reply again. Lantern is not called |
| A bare "Lantern" | "Lantern heard." Lantern is not called |
| A roll Lantern asked for ("I rolled 14", "roll for me") | Settles it from Lantern's dice hand-off and answers at once (section 2). Then tells Lantern what happened |
| Anything else | Passes it to Lantern word for word and reads Lantern's reply out word for word |

The handler never rules on anything, never rewords, never summarises, never adds a hint. If it is unsure whether something is its job, it passes it to Lantern.

## 2. The dice hand-off

When a reply needs a roll, Lantern says the ask aloud as now, then adds a block the players never hear:

```
ROLL Hilda | attack on M5 big rough | d20 | 9 or more hits, 20 is a critical hit, 1 always misses
DAMAGE 1d8+3, critical 2d8+3
HIT: Hilda's hammer thumps into the big rough's ribs.
MISS: The hammer whistles past his ear.
CRIT: The hammer lands square, and he folds over it.
ONE: Hilda's boot skids in the mud, and the swing goes wide.
```

The handler then:

1. Waits for the roll, or rolls it itself if the dice setting says Lantern rolls.
2. Says the matching line at once, and the damage ("7 damage"), rolling it or asking for it as the dice setting says.
3. Sends Lantern one line: "Hilda rolled 14: hit, 7 damage to M5." Lantern carries on from there.

| Kind of roll | In the first version |
|---|---|
| A hero's attack | Yes |
| A hero's check or save | Yes: PASS and FAIL lines in place of HIT and MISS |
| A foe's attacks | Yes: one ROLL block for each attack; the handler rolls them all and says the lines in order |
| A check whose number is secret (traps, hidden things) | Yes: the block holds the number, the players are never told it |
| Reactions asked mid-roll (Shield) | No: these stay with Lantern for now |
| Advantage, disadvantage, an extra die (Bless) | The block says so ("two d20s, keep the higher"; "add 1d4"). The handler does the sums |

What this is expected to change: Lantern no longer works out a roll after it is made, the players hear the result with no wait, and the commonest slips (a die not told back, damage not said, a wrong sum) cannot happen.

## 3. The first test

| | |
|---|---|
| Mission | The Dragon's Tax Bill, a new game on Normal, four heroes, defaults at hero creation |
| Played twice | A: the handler passes dice through, so Lantern does them as now. B: the handler does dice as in section 2. Everything else the same |
| Where | Claude Code on Joe's PC, on the plan. A small script carries messages between three conversations (players, handler, Lantern) and records Lantern's tokens on every reply |
| Measured | Lantern's thinking and writing for each reply, in fights and outside; the number of times Lantern is called; dice slips; whether the mission plays through |
| Not measured | Cost in money, and how long a reply takes to hear |

Dice luck differs between two games, so the comparison is the average for a fight reply, not the totals.

## 4. What gets built

| Thing | Where |
|---|---|
| The handler's instruction page (sections 1 and 2 above, as instructions) | `v12/app/handler.md` |
| A short rule for Lantern: when the handler's note says it handles dice, end a roll's reply with the block | `v12/lantern.md`, Rolls |
| The message-carrying script | `tools/players/cchost.mjs` on Joe's PC |
| A chat version for human testing: the handler in an ordinary chat, keeping Lantern alive as a helper | After the first test |

## 5. Later steps, not in the first version

- Options that carry their own roll, so that choosing "attack" and rolling never reaches Lantern at all.
- The handler holding hit points, so it can say "rub out 10, write 3" itself.
- The STATE record: not planned (Joe, 29 December).


## Change, 29 December 15:20

Only a d20 that a player rolls is handed over. Foes' rolls, and heroes' rolls that Lantern makes itself, stay with Lantern in the same reply: handing those over costs an extra Lantern call each time for nothing (Joe).
