# v12 design: the file set and when each file loads

## What the money says

Prices for Sonnet 5.6: re-reading saved text $0.10 a million tokens, output (thinking included) $10 a million. About 2.65 characters make a token. A game is about 130 calls.

| Change | Worth per game |
|---|---|
| 10,000 characters fewer on every call | about 5 cents |
| 250 fewer thinking tokens a reply (10%) | about 30 cents |
| One call removed (a "continue", a dice call) | about 1 to 3 cents each |

So: splitting files finely to save re-reading is worth little, and each split is a risk. Split only the big blocks that play never needs (setup, hero creation, level-up, base visit, campaign, ending). Spend the effort on what Lantern has to work out each reply.

## Principles

1. **One home for each rule.** Other files point to it by file and heading name, never by number.
2. **The route is the spine.** The every-reply file is ordered the way a reply is worked out, and ends with the route.
3. **Every fact Lantern rebuilt in the thinking logs gets a fixed home:** a STATE line in fights, a "last written" record for heroes, a tip counter that is one number.
4. **Card rules that caused doubt are stated outright** (Hunter's Mark moving, Shield's timing, thrown weapons, Sleep).
5. **Files load at stage breaks**, never mid-scene. Each stage file says at its top when it is loaded and when it can be put away.
6. **Maps are cut by three part headings**, so the app needs no list of sections.

## The files

| File (in `v12/`) | Replaces | Loaded | Put away |
|---|---|---|---|
| `lantern.md` | The play part of the DM file | Always | Never |
| `route.md` | (new) The route alone, a few lines | Always, placed last in the instructions by the app | Never |
| `play-adventure.md`, `play-challenge.md` | `rules/play-*.md` | The one for this game, always | Never |
| `kit-10.md` | `kits/kit-10.md`, plus the tile, feature, token and injury look-ups from the DM file | Always | Never |
| `stage-setup.md` | DM section 0 and Starting play | Until the first mission's opening is told | At play start |
| `stage-setup-widgets.md` | DM appendices A and B (HTML) | Only in a chat with a widget tool | At play start |
| `stage-heroes.md` | `rules/hero-creation.md`, DM 7 to 7c | New game: hero creation. Any game: with a level-up | When done |
| `heroes/<hero>.md` (6) | `rules/hero-<hero>.md` and `rules/picks-<hero>.md` | With `stage-heroes.md`, heroes in this game only | When done |
| `stage-levelup.md` | `rules/level-up.md` | When a level-up is due | When done |
| `stage-base.md` | DM 12b, kit finds placing, retirement, `rules/camp-act-1.md`, `rules/camp-act-3.md` | Existing game: from "Lantern Ready" to the mission's opening | At play start |
| `stage-ending.md` | DM ending speech, party rating scorecard, save | When the mission closes | End of chat |
| `campaign.md` | `campaign.md` | Setup, base visit, ending | During play |
| `campaign-easy.md`, `-normal.md`, `-hard.md` | The same three | The one for this game, with `campaign.md` | During play |
| `maps/<map>.md` (14 rated maps, 4 kept aside) | `maps/<map>.md` | When the mission is chosen | Part by part (below) |
| `maps/<map>-rating-L-N.md` (37) | The same | With the map: one page | Kept (the app keeps three rows a fight) |
| `author/map-guide.md` | `map-guide.md` | When a mission has no map; by people writing maps | After use |
| `author/file-formats.md` | The file-format parts of `dev/GUIDE.md` | Never by Lantern | |

Dropped for Lantern: `rules/new-game.md` (dead). Not Lantern files, left where they are: `kit.md`, `rules/app.md`.

## Map files: three parts

```
# <Title>
# PART 1: BEFORE PLAY      synopsis, hook, mission information, start (setup sheet), kit check, app
# PART 2: IN PLAY          clock, opponent, opponent numbers, fights, party rating, areas, links, traps, twist, loot, longer nights
# PART 3: THE ENDING       exits and rewards, the shard or location, what the campaign gains
```

At play start the app keeps Part 2 only. At the ending it gives Part 3 back with `stage-ending.md` and the campaign pages.

## New things in the rules (each logged in CLASHES.md for Joe)

- **STATE line.** In a fight, every reply ends with one line the app strips from speech: round, order, each foe's square and hit points. It is where foe hit points live, so nothing has to be rebuilt from the start of the fight. It also makes it possible, later, to test dropping old thinking safely (the j2 test saved 73 cents a game but lost foe hit points).
- **Tips by counter.** One list in one order. Lantern keeps one number, the last tip given. Skip a tip that does not fit. After three times round, no more tips. No tallies.
- **The route** as the last section of `lantern.md` and as `route.md`.

## For Joe's other chat (app and runner)

- Cut points: `# PART 3` no longer exists in the rules; stage files replace it. Maps cut at `# PART` headings.
- Place `route.md` last in the instructions.
- Strip `STATE:` lines from speech, as with `DICE:`.
- The rating-page writer in `dev/sim` is unchanged: rating pages are copied as they are.
