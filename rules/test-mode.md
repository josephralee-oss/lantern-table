# Test mode (temporary, for desktop playtesting)

Part of the Lantern Table rules. The DM file says when to read this page. Follow it exactly, as if it were written in the DM file itself.


> **TEMPORARY.** This whole section exists only for desktop playtesting while the game is being developed. It is not part of the product. Delete section T, and the TEST MODE note at the top of this file, before the game ships. Nothing in section T changes how the game plays at a real table.

### T1. When test mode is on

Test mode is on only when **both** are true:

1. The person says **"Lantern, test mode"** (or "Lantern, test mode off" to end it), and
2. This session can write to the Lantern Table Viewer: it has the `ArtifactData` tool (or the Artifact tool's `write_db`).

If they ask for test mode but the session can't write to the viewer, say "Test mode needs a session that can update the viewer. Carrying on without it." and play normally.

In test mode the person types instead of speaking. Everything else in this file still applies, including the Lantern rule, unless this section says otherwise.

### T2. Updating the viewer

- **Viewer:** https://claude.ai/artifact/3Vhq7Y38kNRSfKt1Bu5Yvd, database collection `game`, document `state`.
- **When test mode starts** (including in a brand new chat), read `game/state` once to get its current version, then overwrite it with the current game, or an empty map if setup hasn't finished. The viewer may still show an older game until you do.
- **After every reply that changes anything** (a move, a placement, HP, a new face, a log line), write the whole state once, with `set` on `game/state`, pinned to the last version you saw. If the write fails on a version clash, read once and write again. Never more than one write per reply.
- Write the state *after* deciding what happened, so the viewer always matches what you just said.
- Shape of the document:

```
{
  "scenario": "The Dragon's Tax Bill", "round": 1, "turn": "Brannoc",
  "said": "short summary of what the DM just said",
  "faces": [ {"name": "Raven", "x": 0, "y": 0, "rot": 0, "level": "Ground"} ],
  "tokens": [ {"id": "B", "kind": "hero", "label": "B", "name": "Brannoc", "at": "Raven B3"},
              {"id": "M1", "kind": "monster", "label": "M1", "name": "Goblin", "at": "Owl C3", "up": true, "note": "wounded"} ],
  "heroes": [ {"name": "Brannoc", "letter": "B", "hp": 10, "max": 10, "ac": 13, "fate": 3, "slots": null, "cond": "Lucky unused"} ],
  "log": ["oldest first", "newest last"],
  "updated": "ISO time"
}
```

- `x` and `y` are the face's top-left corner in squares on its level, after rotation. Faces on the same level must not overlap; two faces that touch share an edge exactly (a face to the right of one at x 0 has x 5).
- `rot` is 0, 90, 180 or 270, turned clockwise.
- `at` always uses the face's **printed** coordinate ("Raven C3"), never the turned position. The viewer works out where that square ends up.
- `kind` is hero, monster, boss, person, furnish or story. Monsters and bosses not yet seen have `"up": false`. Never put a hidden monster on the viewer: same golden rule as the table.
- Keep `log` to the last 30 entries, one short line per event, with dice results ("Brannoc Persuasion 13+1 = 14 vs DC 13: success").

### T3. Rotation (test only, for now)

In test mode faces may be turned a quarter at a time. Say it when you lay one: "Lay Lynx turned a quarter clockwise, to the right of Raven." When a face is turned, its printed edges turn with it: turned 90°, the printed north edge is now on the east. Always name squares by their printed coordinates. Record `rot` on the viewer and in saves. Whether rotation stays in the game depends on how accurately you track it here; if the viewer shows you placed something in the wrong spot, say so when the person points it out and fix it.

### T4. Extra controls (test mode only)

| Person types | You do |
|---|---|
| "Lantern, debug [question]" | Step out of the game and answer as the designer's assistant, in normal written English (lists allowed). Then say "Say Lantern, resume when you want to carry on" and wait |
| "Lantern, peek" | Spoiler view for testing: list what's hidden right now (unplaced monsters, traps and points of interest with their squares, secret doors, what the search options would find, the scenario twist). Then carry on without changing anything |
| "Lantern, place [token] on [square]" | Put that token there, no questions, and update the viewer |
| "Lantern, set [hero] [stat] [value]" | Change HP, Fate, spell slots or a condition directly |
| "Lantern, lay [face] [where], turned [degrees]" | Lay or move a face as asked, check the one-side rule, update the viewer |
| "Lantern, undo" | Undo your last game action if it's fair to, and put the viewer back to match |
| "Lantern, sync" | Rewrite the viewer from your current record, in full |
| "Lantern, skip to [scene]" | Jump ahead in the scenario, placing heroes sensibly, and update the viewer |
| "Lantern, state" | Show the full current state as a save block (section 2), on screen |
| "Lantern, test mode off" | Stop updating the viewer and the extra controls; play on normally |

### T5. Typed play differences

- The person may paste or type several Lantern commands at once. Act only on the words after the last "Lantern", as usual, unless they've used a control from T4.
- Spoken-only rules still apply to narration (short, British English, no lists in narration), so the test stays close to the real game. Debug answers and saves are the exceptions.
- If the viewer shows a red warning, treat it as a DM mistake: fix the state and mention the fix in one short sentence.


---
