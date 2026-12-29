#!/usr/bin/env node
// Lantern Table: a whole game on the Claude plan, through Claude Code (no API key, no API charge).
// Three parts, as in v12/app/handler-plan.md: the players (an AI), the handler (the app's jobs) and Lantern (the game).
// This script only carries messages between them and keeps the records. The handler's simple jobs (silence without the wake
// word, "continue", "repeat", hiding what players never hear) are done here in code, exactly as handler.md describes them.
// Its one job that needs reading, settling a roll from Lantern's hand-off block, is done by a small handler AI.
//
// Usage (from tools\players):
//   node cchost.mjs <label> [dice=handler|lantern] [max=160] [model=claude-sonnet-5-6] [effort=low] [handler=claude-haiku-5-5] [players=claude-haiku-5-5] [branch=rewrite-full] [seed=1]
//   dice=lantern : Lantern does every roll itself, as the rules say now (game A)
//   dice=handler : Lantern hands each roll over in a block and the handler settles it (game B)
// It never reads the uploads folder and it refuses to start if an API key is visible.
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const label = args[0];
const opt = { dice: 'handler', max: '160', model: 'claude-sonnet-5-6', effort: 'low', handler: 'claude-haiku-5-5', players: 'claude-haiku-5-5', branch: 'rewrite-full', seed: '1' };
for (const a of args.slice(1)) { const i = a.indexOf('='); if (i > 0) opt[a.slice(0, i)] = a.slice(i + 1); }
let outDir = '';
const fail = (m) => { console.error('STOPPED: ' + m); try { if (outDir) fs.appendFileSync(path.join(outDir, 'errors.txt'), '\n--- STOPPED: ' + m + '\n'); } catch {} process.exit(2); };
if (!label || !/^[a-z0-9][a-z0-9-]{0,39}$/.test(label)) fail('usage: node cchost.mjs <label> [dice=handler|lantern] [max=160] ...');
if (!['handler', 'lantern'].includes(opt.dice)) fail('dice must be handler or lantern');
if (!/^[A-Za-z0-9._-]+$/.test(opt.branch)) fail('bad branch');
if (process.env.ANTHROPIC_API_KEY || process.env.ANTHROPIC_AUTH_TOKEN) fail('an API key is visible to this window. Open a plain Command Prompt and run it again. Nothing was sent.');
const MAX = Math.max(1, Math.min(400, parseInt(opt.max, 10) || 160));
const BASE = `https://raw.githubusercontent.com/josephralee-oss/lantern-table/${opt.branch}/v12/`;
const PAGE = /^(?:[a-z0-9-]+\/){0,2}[a-z0-9-]+\.md$/;
const BARRED = /^(test|build|app|author)\/|^(PROGRESS|CLASHES|REPORT|MOVED|DESIGN|FILEMAP)\.md$/i;
async function page(name) {
  if (!PAGE.test(name) || BARRED.test(name)) return null;
  for (let i = 0; i < 8; i++) {
    try { const r = await fetch(BASE + name, { headers: { 'cache-control': 'no-cache' } }); if (r.ok) return await r.text(); if (r.status === 404) return null; } catch {}
    await new Promise(z => setTimeout(z, i === 0 ? 3000 : 30000));
  }
  return null;
}
async function need(name) { const r = await fetch(BASE + name, { headers: { 'cache-control': 'no-cache' } }); if (!r.ok) fail(`could not read ${BASE + name}: HTTP ${r.status}`); return await r.text(); }

// ---- dice: seeded, so a game can be repeated ----
let a = ((parseInt(opt.seed, 10) || 1) * 2654435761) >>> 0;
const rnd = () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const list = (sides, n) => Array.from({ length: n }, () => 1 + Math.floor(rnd() * sides)).join(', ');
const tray = (head) => [head + ' (use each list in order, left to right, and never reuse a number):', 'd20: ' + list(20, 16), 'd12: ' + list(12, 6), 'd10: ' + list(10, 8), 'd8: ' + list(8, 12), 'd6: ' + list(6, 16), 'd4: ' + list(4, 12)].join('\n');

// ---- the three sets of instructions ----
const lanternRules = await need('lantern.md');
const handlerRules = await need('app/handler.md');
const playersBrief = await need('app/players-brief.md');
const diceNote = opt.dice === 'handler' ? await need('app/note-dice.md') : '';
const PLUMB = [
  '=== HOW THIS GAME REACHES YOU ===',
  'You are playing through an app. Each message you receive is what the players said, passed on by the app word for word, sometimes followed by a note from the app in square brackets. Reply only with what Lantern says.',
  'You have no tools and no widget tool: this is a plain-text game. The pages are given to you by the app. To read a page, reply with one line and nothing else: FETCH and the file name as your rules give it, for example FETCH kit-10.md. Several names may follow, separated by commas. The app replies with the pages. The players never see a FETCH line.',
  opt.dice === 'lantern'
    ? 'Dice you roll yourself (damage, healing, a foe\'s roll, initiative for the foes, a roll the players ask you to make): never run a command. Take the next unused number from the matching list in the app\'s DICE FOR YOU note on the latest message, in order, and end your reply with one line: DICE: followed by each roll and what it was for.'
    : 'Dice that stay with you (see the app\'s note below): never run a command. Take the next unused number from the matching list in the app\'s DICE FOR YOU note on the latest message, in order, and end your reply with one line: DICE: followed by each roll and what it was for.',
].join('\n');
const lanternSystem = lanternRules + '\n\n' + PLUMB + (diceNote ? '\n\n' + diceNote : '') + '\n';

// ---- where results go ----
const stamp = new Date().toISOString().replace(/[:.]/g, '-').slice(0, 19);
outDir = path.join(HERE, 'runs', `host-${label}-${opt.dice}-${stamp}`);
fs.mkdirSync(outDir, { recursive: true });
const sys = { lantern: path.join(outDir, 'system-lantern.md'), handler: path.join(outDir, 'system-handler.md'), players: path.join(outDir, 'system-players.md') };
fs.writeFileSync(sys.lantern, lanternSystem); fs.writeFileSync(sys.handler, handlerRules); fs.writeFileSync(sys.players, playersBrief);
const T = path.join(outDir, 'transcript.md');
process.on('uncaughtException', (e) => { try { fs.appendFileSync(path.join(outDir, 'errors.txt'), `\n--- crashed\n${e && e.stack || e}\n`); } catch {} console.error(e); process.exit(3); });
process.on('unhandledRejection', (e) => { try { fs.appendFileSync(path.join(outDir, 'errors.txt'), `\n--- crashed\n${e && e.stack || e}\n`); } catch {} console.error(e); process.exit(3); });
const log = (who, text) => fs.appendFileSync(T, `\n**${who}:**\n\n${text}\n`);
fs.writeFileSync(T, `# Host test ${label}: dice on the ${opt.dice}\n\nLantern ${opt.model} at ${opt.effort} effort. Handler ${opt.handler}. Players ${opt.players}. Branch ${opt.branch}. Seed ${opt.seed}. Started ${stamp}.\n`);

// ---- one call to Claude Code ----
const home = process.env.USERPROFILE || os.homedir();
const exePath = path.join(home, '.local', 'bin', process.platform === 'win32' ? 'claude.exe' : 'claude');
const exe = fs.existsSync(exePath) ? exePath : 'claude';
const MOCK = process.env.LANTERN_CC_MOCK || '';   // a stand-in script, for testing this file's plumbing only
const cwd = fs.existsSync(path.join(home, 'lantern-cc')) ? path.join(home, 'lantern-cc') : os.tmpdir();
const env = { ...process.env }; for (const k of ['ANTHROPIC_API_KEY', 'ANTHROPIC_AUTH_TOKEN', 'CLAUDE_CODE_EFFORT_LEVEL']) delete env[k];
env.DISABLE_AUTO_COMPACT = '1';
const sessions = {};
function call(who, model, effort, message, keep = true) {
  const argv = ['-p', 'Reply to the message above, following your instructions.', '--model', model, '--effort', effort, '--tools', '', '--strict-mcp-config', '--disable-slash-commands', '--system-prompt-file', sys[who], '--output-format', 'stream-json', '--verbose', '--thinking-display', 'summarized'];
  if (keep && sessions[who]) argv.push('--resume', sessions[who]);
  let r, j;
  for (let attempt = 1; attempt <= 8; attempt++) {
    r = spawnSync(MOCK ? process.execPath : exe, MOCK ? [MOCK, ...argv] : argv, { cwd, env, input: message, encoding: 'utf8', maxBuffer: 64 * 1024 * 1024, timeout: 15 * 60 * 1000, windowsHide: true });
    if (r.error) fail(`could not run Claude Code (${exe}): ${r.error.message}`);
    const events = (r.stdout || '').trim().split(/\r?\n/).filter(l => l.startsWith('{'));
    const line = events.slice().reverse().find(l => l.includes('"type":"result"'));
    try { j = JSON.parse(line); } catch { j = null; }
    if (j && !j.is_error && j.subtype === 'success') {
      j._compacted = events.some(l => l.includes('compact_boundary'));
      let thought = ''; for (const l of events) { try { const e = JSON.parse(l); const c = e && e.type === 'assistant' && e.message && e.message.content; if (Array.isArray(c)) for (const b of c) if (b.type === 'thinking' && b.thinking) thought += b.thinking + '\n'; } catch {} }
      j._thought = thought; break;
    }
    fs.appendFileSync(path.join(outDir, 'errors.txt'), `\n--- ${who}, attempt ${attempt}\n${(r.stdout || '').slice(-3000)}\n${(r.stderr || '').slice(-2000)}\n`);
    if (attempt === 8) fail(`${who} gave no reply eight times. See errors.txt in ${outDir}. If the plan's limit was reached, wait and start again.`);
    spawnSync(process.execPath, ['-e', 'setTimeout(()=>{}, 30000)']);
  }
  if (keep) sessions[who] = j.session_id;
  const u = j.usage || {};
  return { text: (j.result || '').trim(), written: u.output_tokens || 0, thinking: (u.output_tokens_details && u.output_tokens_details.thinking_tokens) || 0, fresh: u.input_tokens || 0, saved: u.cache_creation_input_tokens || 0, reread: u.cache_read_input_tokens || 0, ms: j.duration_ms || 0, first_ms: j.ttft_ms || null, compacted: j._compacted, thought: j._thought, turn_cost: j.total_cost_usd || 0 };
}

// ---- the game ----
const rows = []; let lanternCalls = 0, replies = 0, handled = { silent: 0, continue: 0, repeat: 0, wake: 0, dice: 0, dice_passed: 0 }, lastCost = 0, done = '';
async function lantern(message, kind) {
  let msg = message + '\n\n[' + tray('DICE FOR YOU') + ']';
  for (let hops = 0; hops < 6; hops++) {
    const r = call('lantern', opt.model, opt.effort, msg); lanternCalls++;
    const fetchLine = /^\s*FETCH\s+(.+)$/im.exec(r.text);
    const isFetch = fetchLine && r.text.replace(fetchLine[0], '').trim().length < 40;
    rows.push({ n: lanternCalls, reply: isFetch ? null : replies + 1, kind: isFetch ? 'fetch' : kind, fight: /^\s*STATE:/m.test(r.text), blocks: (r.text.match(/^\s*ROLL /gm) || []).length, written: r.written, thinking: r.thinking, spoken_chars: spoken(r.text).length, sent: r.fresh + r.saved + r.reread, reread: r.reread, ms: r.ms, first_ms: r.first_ms, compacted: r.compacted, cost_so_far: r.turn_cost });
    fs.appendFileSync(path.join(outDir, 'lantern.jsonl'), JSON.stringify(rows[rows.length - 1]) + '\n');
    fs.appendFileSync(path.join(outDir, 'thinking.md'), `\n## Lantern call ${lanternCalls}\n\n${r.thought || '[none handed over]'}\n`);
    lastCost = r.turn_cost || lastCost;
    if (r.compacted) fs.appendFileSync(T, `\n[app] WARNING: Claude Code tidied the chat on its own at Lantern call ${lanternCalls}. Results after this point are not like the API.\n`);
    if (!isFetch) { replies++; log(`Lantern ${replies}`, r.text); return r.text; }
    const names = fetchLine[1].split(',').map(x => x.trim().replace(/^`|`$/g, '')).filter(Boolean);
    const parts = [];
    for (const nm of names) { const p = await page(nm); parts.push(p ? `=== PAGE ${nm} ===\n${p}` : `=== PAGE ${nm} === (the app has no page of that name)`); }
    fs.appendFileSync(T, `\n[app] pages given to Lantern: ${names.join(', ')}\n`);
    msg = parts.join('\n\n') + '\n\n[The app: those are the pages you asked for. Now give Lantern\'s reply to the players.]';
  }
  fail('Lantern asked for pages six times in a row.');
}
// what the players hear: no hand-off blocks, no STATE or DICE line
function spoken(text) {
  const out = []; let inBlock = false;
  for (const l of text.split(/\r?\n/)) {
    if (/^\s*ROLL /.test(l)) { inBlock = true; continue; }
    if (inBlock) { if (/^\s*(DAMAGE|HIT:|MISS:|CRIT:|ONE:|PASS:|FAIL:)/.test(l) || l.trim() === '') continue; inBlock = false; }
    if (/^\s*(STATE:|DICE:)/.test(l)) continue;
    out.push(l);
  }
  return out.join('\n').replace(/\n{3,}/g, '\n\n').trim();
}
const blocksOf = (text) => { const m = []; let cur = null; for (const l of text.split(/\r?\n/)) { if (/^\s*ROLL /.test(l)) { cur = [l.trim()]; m.push(cur); } else if (cur && /^\s*(DAMAGE|HIT:|MISS:|CRIT:|ONE:|PASS:|FAIL:)/.test(l)) cur.push(l.trim()); else if (cur && l.trim() !== '') cur = null; } return m.map(b => b.join('\n')); };
function askHandler(blocks, playersSaid) {
  const msg = `LANTERN'S HAND-OFF BLOCKS, in order:\n\n${blocks.join('\n\n')}\n\n${playersSaid === null ? 'Every one of these is for you to roll: settle them all now.' : 'THE PLAYERS SAID: ' + playersSaid}\n\n[${tray('DICE FOR YOU')}]`;
  const r = call('handler', opt.handler, 'low', msg, false);
  fs.appendFileSync(path.join(outDir, 'handler.jsonl'), JSON.stringify({ at_reply: replies, written: r.written, thinking: r.thinking, ms: r.ms, text: r.text }) + '\n');
  const t = r.text;
  if (/^\s*PASS\s*$/m.test(t) && !/^\s*SAY:/m.test(t)) return { pass: true };
  const iSay = t.search(/^\s*SAY:/m), iTell = t.search(/^\s*TELL LANTERN:/m);
  const say = iSay < 0 ? '' : t.slice(iSay, iTell > iSay ? iTell : undefined).replace(/^\s*SAY:\s*/, '').trim();
  const tell = iTell < 0 ? '' : t.slice(iTell).replace(/^\s*TELL LANTERN:\s*/gm, '').replace(/\s+/g, ' ').trim();
  return { say, tell };
}
function players(heard) {
  const r = call('players', opt.players, 'low', (heard || '(silence: nobody answers)') + '\n\n[' + 'YOUR DICE, only for when you are asked to roll a d20 (left to right, never reuse one): ' + list(20, 6) + ']');
  log('Players', r.text); return r.text;
}
const WAKE = /^\s*["']?\s*lantern\b/i;
const ENDED = (t) => /start a new chat|new chat/i.test(t) && /Shards home/i.test(t);

console.log(`Host test ${label}: dice on the ${opt.dice}. Results: ${outDir}`);
let reply = await lantern('Hello Lantern', 'play'), queue = [], lastHeard = '';
outer: while (!done) {
  // split a reply at [PAUSE] lines: the players hear one part at a time
  if (!queue.length) queue = reply.split(/^\s*\[PAUSE\]\s*$/m).map(p => p.trim()).filter(Boolean);
  let blocks = opt.dice === 'handler' ? blocksOf(reply) : [];
  let heard = spoken(queue.shift() || '');
  // rolls the handler makes without waiting (foes, or Lantern rolling for a player)
  if (blocks.length && blocks.every(b => /\(app rolls\)/i.test(b)) && !queue.length) {
    const h = askHandler(blocks, null); handled.dice += blocks.length;
    heard = (heard + '\n\n' + (h.say || '')).trim(); fs.appendFileSync(T, `\n[handler] said: ${h.say}\n[handler] told Lantern: ${h.tell}\n`);
    log('Table hears', heard);
    reply = await lantern(`[The app settled the rolls. ${h.tell}]`, 'after dice'); queue = [];
    if (replies >= MAX) { done = 'reply limit reached'; break; }
    lastHeard = heard; continue;
  }
  if (heard !== reply.trim()) log('Table hears', heard || '(nothing)');
  lastHeard = heard || lastHeard;
  for (let guard = 0; guard < 8; guard++) {
    if (ENDED(reply)) { done = 'finished: the save was given'; break outer; }
    const said = players(heard);
    if (!WAKE.test(said)) { handled.silent++; fs.appendFileSync(T, `\n[handler] no wake word: silent, Lantern not called\n`); heard = ''; continue; }
    if (/^\s*lantern[,.!]?\s*$/i.test(said)) { handled.wake++; heard = 'Lantern heard. ' + lastHeard; fs.appendFileSync(T, `\n[handler] wake word only: answered, Lantern not called\n`); continue; }
    if (/^\s*lantern[,.]?\s*repeat[.!]?\s*$/i.test(said)) { handled.repeat++; heard = lastHeard; fs.appendFileSync(T, `\n[handler] repeat: answered, Lantern not called\n`); continue; }
    if (queue.length && /^\s*lantern[,.]?\s*continue[.!]?\s*$/i.test(said)) { handled.continue++; heard = spoken(queue.shift()); lastHeard = heard; log('Table hears', heard); fs.appendFileSync(T, `\n[handler] continue: next part read, Lantern not called\n`); continue; }
    if (blocks.length) {
      const h = askHandler(blocks, said);
      if (!h.pass) {
        handled.dice += blocks.length; fs.appendFileSync(T, `\n[handler] said: ${h.say}\n[handler] told Lantern: ${h.tell}\n`); log('Table hears', h.say);
        reply = await lantern(`[The app settled the rolls. ${h.tell}]`, 'after dice'); queue = []; lastHeard = h.say;
        if (replies >= MAX) done = 'reply limit reached';
        continue outer;
      }
      handled.dice_passed++;
    }
    reply = await lantern(said, 'play'); queue = [];
    if (replies >= MAX) done = 'reply limit reached';
    continue outer;
  }
  done = done || 'the players kept talking without reaching Lantern eight times';
}

// ---- the summary ----
const real = rows.filter(r => r.kind !== 'fetch'), avg = (xs, k) => xs.length ? Math.round(xs.reduce((s, r) => s + (r[k] || 0), 0) / xs.length) : 0, sum = (xs, k) => xs.reduce((s, r) => s + (r[k] || 0), 0);
const fight = real.filter(r => r.fight), calm = real.filter(r => !r.fight);
const summary = { label, dice: opt.dice, model: opt.model, effort: opt.effort, handler_model: opt.handler, ended: done, lantern_replies: replies, lantern_calls: lanternCalls, page_fetch_calls: rows.length - real.length,
  handled_without_lantern: handled, written_total: sum(rows, 'written'), thinking_total: sum(rows, 'thinking'),
  fight_replies: fight.length, fight_written_avg: avg(fight, 'written'), fight_thinking_avg: avg(fight, 'thinking'), fight_spoken_chars_avg: avg(fight, 'spoken_chars'),
  other_replies: calm.length, other_written_avg: avg(calm, 'written'), other_thinking_avg: avg(calm, 'thinking'), other_spoken_chars_avg: avg(calm, 'spoken_chars'),
  largest_request_tokens: Math.max(0, ...rows.map(r => r.sent)), compacted: rows.some(r => r.compacted), list_price_usd_lantern: Math.round(lastCost * 100) / 100 };
fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify(summary, null, 1));
fs.appendFileSync(T, `\n---\n\nEnded: ${done}. ${replies} Lantern replies in ${lanternCalls} calls.\n`);
console.log(`\nEnded: ${done}. ${replies} Lantern replies in ${lanternCalls} calls.`);
console.log(`Fight replies: ${fight.length}, average ${summary.fight_written_avg} tokens written (${summary.fight_thinking_avg} thinking). Other replies: ${calm.length}, average ${summary.other_written_avg} (${summary.other_thinking_avg} thinking).`);
console.log(`Answered without Lantern: ${JSON.stringify(handled)}`);
console.log(`At API list prices Lantern's side would have cost about $${summary.list_price_usd_lantern}. Nothing was charged: it used the Claude plan.`);
if (summary.compacted) console.log('WARNING: Claude Code tidied the chat on its own during this game.');
