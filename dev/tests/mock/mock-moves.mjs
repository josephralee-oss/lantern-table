// Stand-in for the single-move mode of cchost.mjs (moves=<set>): no Claude calls.
// Lantern: an opening turn prompt; then, for a message naming Fire Bolt, a roll request and (after the roll) a settled reply; for anything else, a settled reply at once.
import fs from 'fs';
const a = process.argv.slice(2); const sp = a[a.indexOf('--system-prompt-file') + 1] || ''; const who = /lantern/i.test(sp) ? 'lantern' : /player/i.test(sp) ? 'players' : /handler/i.test(sp) ? 'handler' : 'recorder';
const f = process.env.MOCK_COUNT || '/tmp/mock-count.json'; let c = {}; try { c = JSON.parse(fs.readFileSync(f, 'utf8')); } catch {}
const input = fs.readFileSync(0, 'utf8'); let text = '';
if (who === 'lantern') {
  c.calls = (c.calls || 0) + 1; if (a.includes('--fork-session')) c.forks = (c.forks || 0) + 1;
  c.app = (c.app || 0) + (/\[The app: this is a test of one move\./.test(input) ? 1 : 0); c.has = (c.has || 0) + (/also has this written on the character card/.test(input) ? 1 : 0);
  if (!a.includes('--resume')) text = 'Round 1. Hilda, your turn. A. Hit the thug. B. Wait.\n\nPICK A: Hilda swings.\nPICK B: Hilda waits.\nSTATE: round 1 | next: Hilda | M5 big thug C2 17/17';
  else if (/The app settled the rolls/.test(input)) text = 'The bolt hits for 6. Take 6 off M5.\n\nSTATE: round 1 | next: Hilda | M5 big thug C2 11/17';
  else if (/Fire Bolt/.test(input)) text = 'Sereth, you need 13 or more. Roll the d20.\n\nROLL Sereth (player rolls) | Fire Bolt at M5 | d20 | 13 or more hits\nHIT: The bolt strikes home.\nMISS: The bolt scorches the wall.\nDAMAGE 1d10\nSTATE: round 1 | next: Sereth rolling | M5 big thug C2 17/17';
  else text = 'Done. The thugs blink and two of them nod off.\n\nSTATE: round 1 | next: Hilda | M5 big thug C2 17/17';
} else if (who === 'players') { c.players = (c.players || 0) + 1; text = /roll the d20/i.test(input) ? 'Lantern, I rolled 14.' : 'Lantern, Sereth casts Sleep on the two nearest thugs.'; }
else if (who === 'handler') { c.handler = (c.handler || 0) + 1; text = 'SAY: The bolt strikes home.\nTELL LANTERN: Sereth rolled 14 on Fire Bolt at M5: hit, damage 6.'; }
else text = '{}';
fs.writeFileSync(f, JSON.stringify(c));
console.log(JSON.stringify({ type: 'result', subtype: 'success', is_error: false, result: text, session_id: who + '-' + Date.now() + '-' + Math.random(), usage: { output_tokens: 10 }, duration_ms: 5, total_cost_usd: 0 }));
