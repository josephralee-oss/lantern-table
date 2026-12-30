import fs from 'fs';
const a = process.argv.slice(2); const sp = a[a.indexOf('--system-prompt-file') + 1] || ''; const who = /lantern/i.test(sp) ? 'lantern' : /player/i.test(sp) ? 'players' : /handler/i.test(sp) ? 'handler' : 'recorder';
const f = process.env.MOCK_COUNT || '/tmp/mock-count.json'; let c = {}; try { c = JSON.parse(fs.readFileSync(f, 'utf8')); } catch {}
const input = fs.readFileSync(0, 'utf8'); c.plan = (c.plan || 0) + (/YOUR PLAN FOR THIS TEST/.test(input) ? 1 : 0); c.noteadd = (c.noteadd || 0) + (/Since this note was written/.test(input) ? 1 : 0);
let text = '';
if (who === 'lantern') {
  if (a.includes('--fork-session')) c.l = 1;
  c.l = (c.l || 0) + 1; c.calls = (c.calls || 0) + 1; c.forks = (c.forks || 0) + (a.includes('--fork-session') ? 1 : 0);
  if (c.l === 1) text = 'This is a fight. Everyone, roll for initiative.\n\nSTATE: round 1 not started, waiting initiative | M3 Lark D2 51/51 stays';
  else if (c.l <= 7) text = `Round ${c.l - 1}. Hilda, your turn. A. Hit it. B. Wait.\n\nSTATE: round ${c.l - 1} | next: Hilda | M3 Lark D2 ${60 - 10 * c.l}/51`;
  else text = 'That was the last of them. The fight is won!\n\nPip, your turn. A. Search. B. Rest.\n\nSTATE: F2 over, won | time 11:15 pm | Hilda Seal D3 (HP 42/45) | M3 Lark down';
} else if (who === 'players') text = 'Lantern, Hilda swings her hammer at Lark.';
else if (who === 'handler') text = 'none';
else text = '{}';
fs.writeFileSync(f, JSON.stringify(c));
console.log(JSON.stringify({ type: 'result', subtype: 'success', is_error: false, result: text, session_id: who + '-' + Date.now() + '-' + Math.random(), usage: { output_tokens: 10 }, duration_ms: 5, total_cost_usd: 0 }));
