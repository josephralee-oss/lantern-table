# v12 tests

`bundle-dragon-4.md` is everything Lantern would hold in play for The Dragon's Tax Bill with four heroes on v12: `lantern.md`, `play-challenge.md`, `kit-10.md`, the map's Part 2, its four-hero rating page, and `route.md` last. `bundle-dragon-4-no-route.md` is the same with the route taken out, to show what the route itself is worth on the new files.

Run with the micro test tool, with the old pages switched off (`pages=no`), because the bundle already holds the v12 pages:

```
node ccmicro.mjs k2 21 repeats=10 label=v12 pages=no dm=https://raw.githubusercontent.com/josephralee-oss/lantern-table/rewrite-full/v12/test/bundle-dragon-4.md
node ccmicro.mjs k2 31 repeats=10 label=v12 pages=no dm=https://raw.githubusercontent.com/josephralee-oss/lantern-table/rewrite-full/v12/test/bundle-dragon-4.md
node ccmicro.mjs k2 41 repeats=10 label=v12 pages=no dm=https://raw.githubusercontent.com/josephralee-oss/lantern-table/rewrite-full/v12/test/bundle-dragon-4.md
```

and the same three with `label=v12-no-route` and `bundle-dragon-4-no-route.md`.

Numbers to beat (thinking tokens, average; Sonnet 5.6, low effort):

| Moment | Old files, no note | Draft 1 rules plus the route note |
|---|---|---|
| k2 21, exploring | 1,950 | 1,189 |
| k2 31, a fight starting | 3,732 | 2,807 (0 real mistakes in 15) |
| k2 41, a single attack | about 2,500 | 1,883 |

Old request size: about 81,000 to 105,000 tokens. Count mistakes as well as thinking: a dropped pre-rolled hit, an invented save or attack, a wrong sum, a missing STATE line in a fight reply.

Caveat: the game so far in these replays was played under the old rules, so it has no STATE lines in it. The first v12 reply has to build its STATE line from the story. A whole game on v12 is the real test.

## Two versions of the maps (29 December)

| Version | Maps | Where the order of working lives | Test bundle |
|---|---|---|---|
| A | `v12/maps/` | A table in `lantern.md`: "Which part of the map file to use, and when" | `bundle-dragon-4.md` |
| B | `v12/maps-route/` | In the map itself: a numbered "How to use this page" at the head of Part 2, and a "Used at step N" line under each section | `bundle-dragon-4-maproute.md` |

Run the same three moments, 10 replays each, on both bundles. Keep the version with less thinking and no more mistakes. Version B is built from version A by `v12/build/make_route_maps.py`: never edit it by hand.

## More tests asked for on 29 December

| Test | How | What it answers |
|---|---|---|
| Low against medium | The three moments, 10 replays each, whole run at each level, with the route | Which moments need more than low |
| Joe's effort sentence | At the fight-start moment (k2 31), add to the last player message: "Put medium effort into this reply. Only pay attention to this if it is the last effort request in the conversation." Run at low, with and without it | Whether a sentence can raise effort for one hard turn without breaking the cache |
| Thinking off | The three moments with thinking switched off, with the route (check first what Claude Code allows) | The floor: cost and mistakes with no thinking |
| Whole-game cost | A whole mission on Sonnet 5.6 at low (free on Claude Code, or a capped paid run on Joe's say) | The real base figure. The $3.65 to $4.97 games were on Sonnet 5.5 |

For the app chat, not testable here: the per-message effort beta (header `mid-conversation-output-config-2026-07-01`), which changes effort mid-game and keeps the cache. Sonnet 5.6 supports it.

**Joe's plan for effort (29 December, agreed):** run the game at low and at medium. Where low makes mistakes, move those moments to medium (by his effort sentence if it works, otherwise by the per-message beta in the app). So for every moment tested, record at both levels: thinking tokens, and real mistakes. No figure exists yet for how much low saves against medium on these files: every test so far was at low.
