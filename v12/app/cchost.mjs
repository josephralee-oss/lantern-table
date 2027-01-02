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
const opt = { dice: 'handler', max: '160', model: 'claude-sonnet-5-6', effort: 'low', handler: 'claude-haiku-5-5', players: 'claude-haiku-5-5', branch: 'rewrite-full', seed: '1', picks: 'off', missions: '0', save: '', cuts: 'off', records: '', recorder: 'claude-sonnet-5-6', record: '', route: '', fight: '', repeats: '1', brief: '', moves: '', scenario: '' };
for (const a of args.slice(1)) { const i = a.indexOf('='); if (i > 0) opt[a.slice(0, i)] = a.slice(i + 1); }
let outDir = '';
const fail = (m) => { console.error('STOPPED: ' + m); try { if (outDir) fs.appendFileSync(path.join(outDir, 'errors.txt'), '\n--- STOPPED: ' + m + '\n'); } catch {} process.exit(2); };
if (opt.route === '') opt.route = parseInt(opt.missions, 10) > 0 ? 'on' : 'off';     // a campaign keeps to the test route unless route=off
if (opt.fight) { if (!/^[a-z0-9][a-z0-9-]{0,39}$/.test(opt.fight)) fail('bad fight name'); opt.missions = '0'; opt.cuts = 'off'; opt.route = 'off'; if (opt.records === '') opt.records = 'on'; }     // fight=<card>: one fight from a fixed start, repeats=N times
if (opt.records === '') opt.records = (parseInt(opt.missions, 10) > 0 || opt.record) ? 'on' : 'off';
if (!label || !/^[a-z0-9][a-z0-9-]{0,39}$/.test(label)) fail('usage: node cchost.mjs <label> [dice=handler|lantern] [max=160] ...');
if (!['handler', 'lantern'].includes(opt.dice)) fail('dice must be handler or lantern');
if (!/^[A-Za-z0-9._-]+$/.test(opt.branch)) fail('bad branch');
if (process.env.ANTHROPIC_API_KEY || process.env.ANTHROPIC_AUTH_TOKEN) fail('an API key is visible to this window. Open a plain Command Prompt and run it again. Nothing was sent.');
const MAX = Math.max(1, Math.min(400, parseInt(opt.max, 10) || 160));
const BASE = `https://raw.githubusercontent.com/josephralee-oss/lantern-table/${opt.branch}/v12/`;
const PAGE = /^(?:[a-z0-9-]+\/){0,2}[a-z0-9-]+\.md$/;
const BARRED = /^(test|build|app|author)\/|^(PROGRESS|CLASHES|REPORT|MOVED|DESIGN|FILEMAP)\.md$/i;
async function page(name) {
  if (!PAGE.test(name) || (BARRED.test(name) && name !== 'author/map-guide.md')) return null;     // the map guide is a game page: Lantern builds a mission with no map file from it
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
const CAMPAIGN = Math.max(0, Math.min(12, parseInt(opt.missions, 10) || 0));
const PICKROLL = opt.picks === 'roll', PICKS = opt.picks === 'on' || PICKROLL, CUTS = opt.cuts === 'on';
if (opt.brief && !/^[a-z0-9][a-z0-9-]{0,29}$/.test(opt.brief)) fail('bad brief name');
let playersBrief = await need(opt.brief ? `app/players-${opt.brief}.md` : (CAMPAIGN || opt.fight) ? 'app/players-campaign.md' : 'app/players-brief.md');     // brief=<name>: another set of players (app/players-<name>.md), for example new heroes
const FIGHT = opt.fight ? JSON.parse(await need(`app/fights/${opt.fight}.json`)) : null, REPEATS = FIGHT ? Math.max(1, Math.min(8, parseInt(opt.repeats, 10) || 1)) : 0;
// moves=<set>: single-move tests (v12/app/moves/<set>.json). The fight card's opening is played once; each move then branches off it,
// one hero makes one move (forced: the words are given; free: the AI players choose), and the run stops when that move is settled.
if (opt.moves && !/^[a-z0-9][a-z0-9-]{0,39}$/.test(opt.moves)) fail('bad moves name');
const MOVESET = opt.moves ? JSON.parse(await need(`app/moves/${opt.moves}.json`)) : null;
if (MOVESET && (!FIGHT || MOVESET.fight !== opt.fight)) fail(`moves set ${opt.moves} is for the fight card ${MOVESET && MOVESET.fight}: start it with fight=${MOVESET && MOVESET.fight}`);
let SCRIPT = null; const MOVEMAX = 3;
// scenario=<name>: a fight card played for a set number of rounds to a plan (v12/app/scenarios/<name>.json): the AI players are given the plan,
// Lantern's note may carry one changed fact (note_add), and the run stops after the last planned round (or a set number of replies outside a fight).
if (opt.scenario && !/^[a-z0-9][a-z0-9-]{0,39}$/.test(opt.scenario)) fail('bad scenario name');
const SCEN = opt.scenario ? JSON.parse(await need(`app/scenarios/${opt.scenario}.json`)) : null;
if (SCEN && (!FIGHT || SCEN.fight !== opt.fight)) fail(`scenario ${opt.scenario} is for the fight card ${SCEN && SCEN.fight}: start it with fight=${SCEN && SCEN.fight}`);
const roundOf = (text) => Math.max(0, ...[...text.matchAll(/^\s*STATE:.*?\bround\s+(\d+)/gmi)].map(m => +m[1]));
if (CAMPAIGN) {     // what the players have on paper at a real table: the trader card's prices and their deck
  const cutFrom = (t, head, stop) => { const i = t.indexOf(head); if (i < 0) return ''; const rest = t.slice(i + head.length), m = stop.exec(rest); return (head + (m ? rest.slice(0, m.index) : rest)).trim(); };
  const base = await need('stage-base.md'), kit = await need('kit-10.md');
  const prices = cutFrom(base, '### Price list', /\n#{1,3} /), deck = cutFrom(kit, '## 6. The deck', /\n## /), spells = cutFrom(kit, '## 7. Spell cards', /\n## /);
  playersBrief += '\n\n# YOUR PRINTED PAGES (what you have on paper at the table)\n\n## Your trader card\n\n' + prices + '\n\n' + deck + '\n\n' + spells + '\n';
}
const picksNote = PICKS ? (await need('app/note-picks.md')) + (PICKROLL ? await need('app/note-pickrolls.md') : '') : '';
const diceNote = opt.dice === 'handler' ? await need('app/note-dice.md') : '';
const PLUMB = [
  '=== HOW THIS GAME REACHES YOU ===',
  'You are playing through an app. Each message you receive is what the players said, passed on by the app word for word, sometimes followed by a note from the app in square brackets. Reply only with what Lantern says.',
  'You have no tools and no widget tool: this is a plain-text game. The pages are given to you by the app. To read a page, reply with one line and nothing else: FETCH and the file name as your rules give it, for example FETCH kit-10.md. Several names may follow, separated by commas. The app replies with the pages. The players never see a FETCH line.',
  opt.dice === 'lantern'
    ? 'Dice you roll yourself (damage, healing, a foe\'s roll, initiative for the foes, a roll the players ask you to make): never run a command. Take the next unused number from the matching list in the app\'s DICE FOR YOU note on the latest message, in order, and end your reply with one line: DICE: followed by each roll and what it was for.'
    : 'Dice that stay with you (see the app\'s note below): never run a command. Take the next unused number from the matching list in the app\'s DICE FOR YOU note on the latest message, in order, and end your reply with one line: DICE: followed by each roll and what it was for.',
].join('\n');
const lanternSystem = lanternRules + '\n\n' + PLUMB + (diceNote ? '\n\n' + diceNote : '') + (picksNote ? '\n' + picksNote : '') + '\n';

// ---- where results go ----
const stamp = new Date().toISOString().replace(/[:.]/g, '-').slice(0, 19);
outDir = path.join(HERE, 'runs', `${opt.record ? 'recorder' : 'host'}-${label}-${opt.dice}-${stamp}`);
fs.mkdirSync(outDir, { recursive: true });
const sys = { lantern: path.join(outDir, 'system-lantern.md'), handler: path.join(outDir, 'system-handler.md'), players: path.join(outDir, 'system-players.md'), recorder: path.join(outDir, 'system-recorder.md') };
const RECORDS = opt.records === 'on'; if (RECORDS) fs.writeFileSync(sys.recorder, await need('app/recorder.md'));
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
const sessions = {}, forkFrom = {};     // forkFrom[who]: the next call branches off that saved conversation (--resume <id> --fork-session) and carries on as a new one
function call(who, model, effort, message, keep = true) {
  const argv = ['-p', 'Reply to the message above, following your instructions.', '--model', model, '--effort', effort, '--tools', '', '--strict-mcp-config', '--disable-slash-commands', '--system-prompt-file', sys[who], '--output-format', 'stream-json', '--verbose', '--thinking-display', 'summarized'];
  if (keep && forkFrom[who]) argv.push('--resume', forkFrom[who], '--fork-session');
  else if (keep && sessions[who]) argv.push('--resume', sessions[who]);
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
  if (keep) { sessions[who] = j.session_id; delete forkFrom[who]; }
  const u = j.usage || {};
  return { text: (j.result || '').trim(), written: u.output_tokens || 0, thinking: (u.output_tokens_details && u.output_tokens_details.thinking_tokens) || 0, fresh: u.input_tokens || 0, saved: u.cache_creation_input_tokens || 0, reread: u.cache_read_input_tokens || 0, ms: j.duration_ms || 0, first_ms: j.ttft_ms || null, compacted: j._compacted, thought: j._thought, turn_cost: j.total_cost_usd || 0 };
}

// ---- the game ----
const rows = []; let lanternCalls = 0, replies = 0, handled = { silent: 0, continue: 0, repeat: 0, wake: 0, dice: 0, dice_passed: 0 }, lastCost = 0, mission = 1, startReplies = 0, costBase = 0, sessCost = 0;
async function lantern(message, kind) {
  let msg = message + '\n\n[' + tray('DICE FOR YOU') + ']';
  for (let hops = 0; hops < 6; hops++) {
    const r = call('lantern', opt.model, opt.effort, msg); lanternCalls++;
    const fetchLine = /^\s*FETCH\s+(.+)$/im.exec(r.text);
    const isFetch = fetchLine && r.text.replace(fetchLine[0], '').trim().length < 40;
    rows.push({ mission, n: lanternCalls, reply: isFetch ? null : replies + 1, kind: isFetch ? 'fetch' : kind, fight: /^\s*STATE:/m.test(r.text), blocks: (r.text.match(/^\s*ROLL /gm) || []).length, written: r.written, thinking: r.thinking, spoken_chars: spoken(r.text).length, sent: r.fresh + r.saved + r.reread, reread: r.reread, ms: r.ms, first_ms: r.first_ms, compacted: r.compacted, cost_so_far: Math.round((costBase + (r.turn_cost || sessCost)) * 10000) / 10000 });
    fs.appendFileSync(path.join(outDir, 'lantern.jsonl'), JSON.stringify(rows[rows.length - 1]) + '\n');
    fs.appendFileSync(path.join(outDir, 'thinking.md'), `\n## Lantern call ${lanternCalls}\n\n${r.thought || '[none handed over]'}\n`);
    sessCost = r.turn_cost || sessCost; lastCost = costBase + sessCost;
    if (r.compacted) fs.appendFileSync(T, `\n[app] WARNING: Claude Code tidied the chat on its own at Lantern call ${lanternCalls}. Results after this point are not like the API.\n`);
    if (!isFetch) {
      replies++; log(`Lantern ${replies}`, r.text);
      const inFight = FIGHT ? /^\s*STATE:.*(\bround\s+\d|\bM\d+\b[^|\n]*\b\d+\/\d+)/mi.test(r.text) : /^\s*STATE:/m.test(r.text); /* fight test (30 Dec): a STATE line with no round number and no foe with hit points is play after the fight, so the run stops there */ if (wasFight && !inFight) { fightJustEnded = true; fightsEnded++; } wasFight = inFight;
      return r.text;
    }
    const names = fetchLine[1].split(',').map(x => x.trim().replace(/^`|`$/g, '')).filter(Boolean);
    const parts = [];
    for (const nm of names) { const p = await page(nm); if (p) pagesGiven.set(nm, p); parts.push(p ? `=== PAGE ${nm} ===\n${p}` : `=== PAGE ${nm} === (the app has no page of that name)`); }
    fs.appendFileSync(T, `\n[app] pages given to Lantern: ${names.join(', ')}\n`);
    msg = parts.join('\n\n') + '\n\n[The app: those are the pages you asked for. Now give Lantern\'s reply to the players.]';
  }
  fail('Lantern asked for pages six times in a row.');
}

// ---- putting things away (cuts=on): the two cuts of stable version 1 ----
// 1. when play starts: the setup chat and the setup pages go. 2. after each fight except the last: the chat since the last cut and that fight's sections go.
// Each time Lantern first writes itself a handover note; then a fresh conversation starts from the rules, the pages still needed, the save and the note.
const pagesGiven = new Map(); let playCut = false, wasFight = false, fightJustEnded = false, fightsEnded = 0, cutsAbandoned = 0; const fightsDone = new Set(), cutLog = [];
const AWAY = /^(stage-setup|stage-setup-widgets|stage-heroes|stage-base|stage-levelup|stage-ending|campaign|campaign-[a-z]+)\.md$/;
const isMap = (n) => /^maps\//.test(n) && !/-rating-/.test(n), isRating = (n) => /-rating-/.test(n);
const fightsOnMap = () => { const n = [...pagesGiven.keys()].find(isMap); if (!n) return 0; const t = pagesGiven.get(n), a = t.indexOf('# PART 2'), b = t.indexOf('# PART 3'); return ((a >= 0 ? t.slice(a, b > a ? b : undefined) : t).match(/^### F\d+\./gm) || []).length; };
const dropSections = (text, re) => text.split(/\n(?=#{2,3} )/).filter(p => !re.test(p.split('\n')[0])).join('\n');
function keptPages() {
  const kept = [], away = [];
  for (const [n, t0] of pagesGiven) {
    if (AWAY.test(n)) { away.push(n); continue; }
    let t = t0;
    if (isMap(n)) { const a = t.indexOf('# PART 2'), b = t.indexOf('# PART 4'); if (a >= 0) t = t.slice(0, t.indexOf('\n')) + '\n\n' + t.slice(a, b > a ? b : undefined); for (const f of fightsDone) t = dropSections(t, new RegExp(`^### ${f}\\.`)); }
    if (isRating(n)) for (const f of fightsDone) t = dropSections(t, new RegExp(`^## ${f}\\.`));
    kept.push(`=== PAGE ${n}${t === t0 ? '' : ' (only the parts still needed)'} ===\n${t}`);
  }
  return { kept, away };
}
const noteAsk = (first, said) => `[From the app, not the players. The players have just said: ${said}\n\n` + (first
  ? 'Before the adventure begins, the app is going to put away everything said so far, the setup, hero and base pages, the campaign pages, and Part 1 and Part 4 of the map page. Write a handover note for yourself, to be read in place of this conversation. Start with these two lines exactly:\nRATING PLAYED: the party rating this adventure is being played at, as a number\nSTEP: the campaign step this adventure is'
  : 'A fight has just ended. The app is going to put away everything said since your last handover note, that note itself, and that fight\'s section of the map page and of the rating page. Write a new handover note for yourself, to be read in place of all of it. It must stand on its own, so carry forward whatever in your earlier note still matters. Start with these three lines exactly:\nFIGHT ENDED: the fight\'s label on the map page, such as F1\nRATING PLAYED: the number\nSTEP: the campaign step')
  + `\n\nWhat you will still have in front of you afterwards, so DO NOT copy or describe any of it: your rules; the save the players pasted (if there was one); the kit page, the play page and the hero pages; and Part 2 and Part 3 of the map page with the rating rows, for ${first ? 'every fight' : 'the fights still to come'}.\n\nWhat the note is for: only what is true now and is written nowhere in those. Put in, briefly:\n1. Each hero: who plays them, and what has changed since the save or since hero creation (every choice made at creation or level-up with what it does, gold, every card gained, used up, bought, sold or passed on, anything written on a card or blank card with its number, words and value, injuries), and hit points, spell slots, once-only abilities used, Fate tokens and conditions as they stand now.\n2. The table now: tiles laid and how they join, every token still on it with its square and what it is, each hero's square, companions.\n3. The clock: the time now, the deadline, and any timed event still to come.\n4. What you have decided and never said aloud: the kit finds and exactly where each is hidden, the specials, the next free blank card number, anything else the players must not hear yet.\n5. The running counts your ending rules need for the scorecard and the rating, as numbers, with the figures recorded when the party set out.\n6. The story so far in a few lines: who was met and what was said that matters, what the party knows and carries, promises made, how any fight ended and what became of each foe, which places are searched out.\n7. Whose turn is next, the mode and difficulty, who is playing, the dice choice, and which tips have been given.\n8. Anything you will need from what is being put away, and only that.\n\nNo advice to yourself, no retelling of scenes, nothing the pages or the save already say. Write only the note. Do not speak to the players.]`;
function aside(question) {
  const r = call('lantern', opt.model, opt.effort, question); lanternCalls++;
  rows.push({ mission, n: lanternCalls, reply: null, kind: 'note', fight: false, blocks: 0, written: r.written, thinking: r.thinking, spoken_chars: 0, sent: r.fresh + r.saved + r.reread, reread: r.reread, ms: r.ms, first_ms: r.first_ms, compacted: r.compacted, cost_so_far: Math.round((costBase + (r.turn_cost || sessCost)) * 10000) / 10000 });
  fs.appendFileSync(path.join(outDir, 'lantern.jsonl'), JSON.stringify(rows[rows.length - 1]) + '\n'); sessCost = r.turn_cost || sessCost; lastCost = costBase + sessCost;
  return r.text;
}
// send the players' words to Lantern, putting things away first when it is time
async function sendPlay(said, extra, kind, saveText, lastReply) {
  const msg = said + (extra || '');
  if (!CUTS || cutsAbandoned >= 2 || pagesGiven.has('stage-ending.md') || pagesGiven.has('stage-build.md') || pagesGiven.has('author/map-guide.md')) return lantern(msg, kind);     // never once the ending has begun, and never in a mission Lantern built itself: that map lives only in the conversation
  const first = !playCut;
  const due = first ? ([...pagesGiven.keys()].some(isRating) && /(^|\s)A\.\s+\S[\s\S]*\sB\.\s+\S/.test(spoken(lastReply || ''))) : (fightJustEnded && fightsEnded < fightsOnMap());
  if (!first && fightJustEnded && !due) fs.appendFileSync(T, `\n[app] the last fight on the map has ended: nothing put away, so the ending has everything.\n`);
  fightJustEnded = false;
  if (!due) return lantern(msg, kind);
  let note = aside(noteAsk(first, said)); if (note.length < 800) note = aside(noteAsk(first, said));
  if (note.length < 800) { cutsAbandoned++; fs.appendFileSync(T, `\n[app] no usable handover note (${note.length} characters): nothing was put away. What Lantern wrote instead:\n\n${note}\n`); return lantern(msg, kind); }
  const fe = /FIGHT ENDED:\s*\**\s*(F\d+)/i.exec(note); if (!first && fe) fightsDone.add(fe[1].toUpperCase());
  const before = rows[rows.length - 1].sent, { kept, away } = keptPages();
  playCut = true; costBase += sessCost; sessCost = 0; delete sessions.lantern;
  const opening = ['[The app: the earlier part of this game has been put away to save space. You are Lantern, and the game is in progress: carry straight on, exactly as if nothing had happened. Never mention this message or the note.' + (away.length ? ` Put away until the adventure ends: ${away.join(', ')}. The moment the adventure ends, before the scorecard, the rating change or the save, ask for the pages your rules name for the ending with a FETCH line: never work from memory.` : '') + (fightsDone.size ? ` Fights already fought and put away: ${[...fightsDone].join(', ')}.` : '') + ' The pages below are word for word: do not fetch them again.]',
    kept.join('\n\n'), '=== THE SAVE THE PLAYERS PASTED WHEN THIS CHAT BEGAN ===\n' + (saveText || '(a new game: there was no save)'), '=== YOUR OWN HANDOVER NOTE, WRITTEN A MOMENT AGO ===\n' + note, '=== THE PLAYERS NOW SAY ===\n' + msg].join('\n\n');
  const out = await lantern(opening, kind), after = rows[rows.length - 1].sent;
  cutLog.push({ mission, after_reply: replies - 1, kind: first ? 'play start' : 'after ' + (fe ? fe[1] : 'a fight'), carried_before: before, carried_after: after, note_chars: note.length });
  fs.appendFileSync(T, `\n[app] ${first ? 'play has started' : 'a fight has ended'}: the chat so far was put away${away.length ? ', with ' + away.join(', ') : ''}. Lantern was carrying ${before} tokens and now carries ${after}. Its handover note (${note.length} characters):\n\n${note}\n`);
  return out;
}


// ---- the records (records=on): after each adventure a recorder AI writes one record per fight and one for the adventure ----
// The luck figures are worked out here in code from the dice actually rolled. Everything goes in data.jsonl, in the fixed form the simulator's mirror reads.
const chunksOf = (text) => { const parts = text.split(/\n(?=\*\*Lantern \d+:\*\*\n)/); return parts.map(p => ({ n: +(/^\*\*Lantern (\d+):\*\*/.exec(p) || [0, 0])[1], text: p, fight: /^\s*STATE:/m.test(p) })); };
const d20sOf = (text) => { const hero = [], foe = []; for (const m of text.matchAll(/\*\*Players:\*\*\n\n([^\n]*)/g)) for (const x of m[1].matchAll(/\broll(?:ed)?\s+(?:a\s+|an\s+)?(\d{1,2})\b(?:\s*(?:and|,)\s*(?:a\s+|an\s+)?(\d{1,2})\b)?/gi)) { hero.push(+x[1]); if (x[2]) hero.push(+x[2]); } const seen = new Set(); for (const m of text.matchAll(/^\s*DICE:.*$/gm)) { if (seen.has(m[0])) continue; seen.add(m[0]); for (const x of m[0].matchAll(/\bd20\s+(\d{1,2})\b/g)) foe.push(+x[1]); } const ok = (a) => a.filter(v => v >= 1 && v <= 20), mean = (a) => a.length ? Math.round(a.reduce((p, c) => p + c, 0) / a.length * 10) / 10 : null; return { hero_d20s: ok(hero), hero_d20_avg: mean(ok(hero)), lantern_d20s: ok(foe), lantern_d20_avg: mean(ok(foe)) }; };
function askRecorder(what, text) {
  for (let attempt = 1; attempt <= 2; attempt++) {
    const r = call('recorder', opt.recorder, 'medium', `${what}\n\n=== THE TRANSCRIPT ===\n\n${text}`, false);
    const a = r.text.indexOf('{'), b = r.text.lastIndexOf('}');
    try { return JSON.parse(r.text.slice(a, b + 1)); } catch { fs.appendFileSync(path.join(outDir, 'records-failed.txt'), `\n--- ${what.slice(0, 80)} (attempt ${attempt})\n${r.text}\n`); }
  }
  return null;
}
function recordAdventure(text, missionNo, intoDir, fightsOnly) {
  const out = path.join(intoDir, 'data.jsonl'), ch = chunksOf(text), spans = []; let cur = null, gap = 0;
  let lastRound = 0;
  // a fight is a run of replies with a STATE line; a new one also starts when the round count goes back down (the Siege's waves)
  ch.forEach((c, i) => { if (c.fight) { const rm = /^\s*STATE:\s*round (\d+)/mi.exec(c.text), rd = rm ? +rm[1] : lastRound; if (cur && rd < lastRound) cur = null; if (!cur) { cur = { a: i, b: i }; spans.push(cur); } cur.b = i; gap = 0; lastRound = rd; } else if (cur && ++gap > 2) { cur = null; lastRound = 0; } });
  for (let k = spans.length - 1; k >= 0; k--) if (spans[k].b === spans[k].a) spans.splice(k, 1);   // one stray STATE line is not a fight
  console.log(`Records for adventure ${missionNo}: ${spans.length} fight(s) and the adventure...`);
  const brief = [];
  // the party sheet: the save pasted at the start and everything up to the first fight (the base visit and the way in), so no hero number is left blank
  const upto = spans.length ? ch.slice(0, spans[0].a).map(c => c.text).join('\n') : '';
  const sheet = upto ? `=== THE PARTY SHEET (what the party set out with: the save, the base visit, and play before the first fight) ===\n\n${upto.length > 150000 ? upto.slice(0, 60000) + '\n[...]\n' + upto.slice(-90000) : upto}\n\n=== END OF THE PARTY SHEET ===\n\n` : '';
  spans.forEach((sp, k) => {
    const slice = ch.slice(Math.max(0, sp.a - 2), sp.b + 2).map(c => c.text).join('\n'), luck = d20sOf(ch.slice(sp.a, sp.b + 1).map(c => c.text).join('\n'));
    const rec = askRecorder(`${sheet}Write the FIGHT record for the fight in this part of the transcript (fight number ${k + 1} of this adventure in the order played; Lantern replies ${ch[sp.a].n} to ${ch[sp.b].n}). For \"fight\" give the map's own label for it if the transcript shows one (F1, F2, F3, F4), otherwise F${k + 1}. If the transcript holds parts of other fights, ignore them.`, slice);
    if (rec) { Object.assign(rec, { chain: `${label}-${missionNo}`, adventure_no: missionNo, replies: [ch[sp.a].n, ch[sp.b].n], luck }); fs.appendFileSync(out, JSON.stringify(rec) + '\n'); brief.push(`${rec.fight || 'F?'} ${rec.name || ''}: ${rec.end ? rec.end.drops : '?'} down, ${rec.end ? rec.end.rounds : '?'} rounds, hit points lost ${rec.hp_lost} (${rec.hp_share}), hero d20s ${luck.hero_d20_avg}, Lantern's d20s ${luck.lantern_d20_avg}`); }
    else brief.push(`fight ${k + 1}: the recorder gave no usable record (see records-failed.txt)`);
  });
  const adv = fightsOnly ? null : askRecorder(`Write the ADVENTURE record for this whole adventure (adventure number ${missionNo} of the campaign).`, text.length > 600000 ? text.slice(0, 600000) : text);
  if (adv) { Object.assign(adv, { chain: `${label}-${missionNo}`, adventure_no: missionNo, luck: d20sOf(text) }); fs.appendFileSync(out, JSON.stringify(adv) + '\n'); brief.push(`Adventure: ${adv.adventure || ''}, ${adv.result}, rating ${adv.rating_in} to ${adv.rating_out}, found ${(adv.found || []).length}, missed ${(adv.missed || []).length}, bought ${(adv.base || []).filter(x => x.kind === 'buy').length}, possible problems ${(adv.problems || []).length}`); }
  else if (!fightsOnly) brief.push('adventure: the recorder gave no usable record (see records-failed.txt)');
  fs.appendFileSync(path.join(intoDir, 'records.md'), `\n## Adventure ${missionNo}\n\n${brief.map(b => '- ' + b).join('\n')}\n`);
  brief.forEach(b => console.log('  ' + b));
}
// record=<run folder name or path>: write the records for a run that has already been played, then stop
if (opt.record) {
  const dir = path.isAbsolute(opt.record) ? opt.record : path.join(HERE, 'runs', opt.record), tp = path.join(dir, 'transcript.md');
  if (!fs.existsSync(tp)) fail('no transcript at ' + tp);
  const tt = fs.readFileSync(tp, 'utf8'), heads = [...tt.matchAll(/^# Adventure (\d+)\s*$/gm)];
  if (!heads.length) recordAdventure(tt, parseInt(opt.missions, 10) || 1, dir);
  else heads.forEach((h, i) => recordAdventure(tt.slice(h.index, i + 1 < heads.length ? heads[i + 1].index : undefined), +h[1], dir));
  console.log(`Records written to ${path.join(dir, 'data.jsonl')} and records.md`); process.exit(0);
}

// what the players hear: no hand-off blocks, no STATE or DICE line
function spoken(text) {
  const out = []; let inBlock = false;
  for (const l of text.split(/\r?\n/)) {
    if (/^\s*ROLL /.test(l)) { inBlock = true; continue; }
    if (inBlock) { if (/^\s*(DAMAGE|HIT:|MISS:|CRIT:|ONE:|PASS:|FAIL:)/.test(l) || l.trim() === '') continue; inBlock = false; }
    if (/^\s*(STATE:|DICE:)/.test(l) || /^\s*PICK [A-D]:/.test(l)) continue;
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
// the handler AI's narrow job: does this message choose exactly one of the offered choices and nothing more?
function askWhich(offer, said, picks) {
  const r = call('handler', opt.handler, 'low', `WHICH CHOICE\n\nLANTERN HAS JUST OFFERED:\n${offer}\n\nTHE PLAYERS SAID: ${said}`, false);
  const m = /LETTER:\s*([A-D]|NONE)\b/i.exec(r.text), L = m && m[1].toUpperCase() !== 'NONE' ? m[1].toUpperCase() : null;
  fs.appendFileSync(path.join(outDir, 'handler.jsonl'), JSON.stringify({ at_reply: replies, which: true, said, answer: r.text, ms: r.ms }) + '\n');
  fs.appendFileSync(T, `\n[handler] asked which choice this was: ${L || 'none, passed to Lantern'}\n`);
  return L && picks[L] ? L : null;
}
function players(heard, extra = '') {
  if (SCRIPT) { SCRIPT.n++; if (SCRIPT.n === 1 && SCRIPT.m.kind !== 'free') { log('Players', SCRIPT.m.say); return SCRIPT.m.say; } }
  const r = call('players', opt.players, 'low', (extra ? extra + '\n\n' : '') + (heard || '(silence: nobody answers)') + '\n\n[' + 'YOUR DICE, only for when you are asked to roll a d20 (left to right, never reuse one): ' + list(20, 6) + ']');
  log('Players', r.text); return r.text;
}
const WAKE = /^\s*["']?\s*lantern\b/i;
const ENDED = (t) => CAMPAIGN ? /```[^`]*LANTERN TABLE SAVE[^`]*```/.test(t) : (/start a new chat|new chat/i.test(t) && /Shards home/i.test(t));
const saveOf = (t) => { const m = [...t.matchAll(/```[a-z]*\n([\s\S]*?)```/g)].map(x => x[1].trim()), s = m.filter(x => /LANTERN TABLE SAVE/.test(x)); return s.length ? s[s.length - 1] : (m.length ? m[m.length - 1] : ''); };
const BL = /^\s*(ROLL |DAMAGE|HIT:|MISS:|CRIT:|ONE:|PASS:|FAIL:)/;
// each choice's line, and the roll block under it when the choice carries its roll
const picksOf = (text) => { const p = {}, b = {}; let cur = ''; for (const l of text.split(/\r?\n/)) { const m = /^\s*PICK ([A-D]):\s*(.+)$/.exec(l); if (m) { cur = m[1]; p[cur] = m[2].trim(); b[cur] = []; } else if (cur && BL.test(l)) b[cur].push(l.trim()); else if (l.trim() !== '') cur = ''; } for (const k of Object.keys(b)) if (!b[k].length || !/^ROLL /.test(b[k][0])) delete b[k]; else b[k] = b[k].join('\n'); p._blocks = b; return p; };
const stripPicks = (text) => { const out = []; let cur = false; for (const l of text.split(/\r?\n/)) { if (/^\s*PICK [A-D]:/.test(l)) { cur = true; continue; } if (cur && BL.test(l)) continue; if (l.trim() !== '') cur = false; out.push(l); } return out.join('\n'); };

// which lettered choice a short message picks, if exactly one: "Lantern, B", "Lantern, B. Hilda talks to Tilly", "Lantern, Pip takes C"
const pickLetter = (said) => { const t = said.trim(); if (t.split(/\s+/).length > 14 || /\?/.test(t)) return null; const m = [...t.matchAll(/(?:^[Ll]antern[,.:]?\s+(?:[Oo]ption\s+|[Cc]hoice\s+)?|\b(?:picks?|takes?|chooses?|option|choice|goes with|go with|goes for|go for)\s+)([A-D])(?=[.,!:;]|\s*$|\s+[-(])/g)]; const set = new Set(m.map(x => x[1])); return set.size === 1 ? [...set][0] : null; };
// one chat: from "Hello Lantern" to the end of the adventure (or the reply limit)
// ---- fight mode (fight=<card>): a fresh Lantern is put at the moment before one fight of a played run ----
// It is given what a cut gives it (the pages still needed, the save, its own handover note from the start of play) plus everything said since that note, word for word.
const spokenOnly = (text) => text.split(/\n(?=\*\*(?:Players|Lantern \d+):\*\*)/).map(p => /^\*\*Lantern/.test(p) ? p.split('\n')[0] + '\n\n' + spoken(p.split('\n').slice(1).join('\n')) : p.replace(/\n\[(?:handler|app)\][^\n]*/g, '')).join('\n\n');
const fightBase = { id: '', reply: '' };
function fightOpening() {
  const { kept } = keptPages();
  return ['[The app: the earlier part of this game has been put away to save space. You are Lantern, and the game is in progress: carry straight on, exactly as if nothing had happened. Never mention this message or the note. The pages below are word for word: do not fetch them again.]',
    kept.join('\n\n'), '=== THE SAVE THE PLAYERS PASTED WHEN THIS CHAT BEGAN ===\n' + FIGHT.save, '=== YOUR OWN HANDOVER NOTE, WRITTEN WHEN PLAY BEGAN ===\n' + FIGHT.note + (SCEN && SCEN.note_add ? '\n\n**Since this note was written.** ' + SCEN.note_add : ''),
    '=== EVERYTHING SAID SINCE THAT NOTE, WORD FOR WORD (the players\' messages and your own replies, hidden lines included) ===\n' + FIGHT.since, '=== THE PLAYERS NOW SAY ===\n' + FIGHT.say].join('\n\n');
}
async function playChat(saveText) {
  let done = '', reply = FIGHT ? fightBase.reply : await lantern('Hello Lantern', 'play'), queue = [], lastHeard = '', pending = '', lastOffer = '', firstExtra = FIGHT ? 'THIS IS A TEST OF ONE FIGHT. The game is already in play and a fight is about to start: do not start a game, choose an adventure or paste a save. Play your four heroes from here, as well as you can, until the fight is over.\n\nYOUR SAVE from the start of this adventure (your record of your heroes; what has changed since is in the notes below):\n' + FIGHT.save + '\n\nWHAT HAS HAPPENED IN THIS ADVENTURE SO FAR, as your table heard it:\n' + spokenOnly(FIGHT.since) : saveText ? 'YOUR SAVE from last time (for you to read; the app pastes it when you say "Lantern, PASTE SAVE"):\n' + saveText : '';
  outer: while (!done) {
    if (!queue.length) queue = reply.split(/^\s*\[PAUSE\]\s*$/m).map(p => p.trim()).filter(Boolean);
    const picks = PICKS ? picksOf(reply) : { _blocks: {} };
    let blocks = opt.dice === 'handler' ? blocksOf(stripPicks(reply)) : [], armed = null;
    const part = spoken(queue.shift() || '');
    let heard = ((pending ? pending + '\n\n' : '') + part).trim(); pending = '';
    if (blocks.length && blocks.every(b => /\(app rolls\)/i.test(b)) && !queue.length) {
      const h = askHandler(blocks, null); handled.dice += blocks.length;
      heard = (heard + '\n\n' + (h.say || '')).trim(); fs.appendFileSync(T, `\n[handler] said: ${h.say}\n[handler] told Lantern: ${h.tell}\n`);
      log('Table hears', heard);
      reply = await lantern(`[The app settled the rolls. ${h.tell}]`, 'after dice'); queue = [];
      if (replies - startReplies >= MAX) { done = 'reply limit reached'; break; }
      lastHeard = heard; continue;
    }
    if (part !== reply.trim()) log('Table hears', part || '(nothing)');
    lastOffer = part || lastOffer;
    lastHeard = heard || lastHeard;
    for (let guard = 0; guard < 8; guard++) {
      if (ENDED(reply)) { done = 'finished: the save was given'; break outer; }
      if (FIGHT && fightsEnded >= 1 && !wasFight) { done = 'finished: the fight ended'; break outer; }
      if (SCEN && ((SCEN.rounds && roundOf(reply) > SCEN.rounds) || (SCEN.replies && replies - startReplies >= SCEN.replies))) { done = 'finished: the scenario ran its length'; break outer; }
      if (SCRIPT && SCRIPT.n >= 1 && (replies - startReplies >= MOVEMAX || (!blocks.length && !armed && !/roll (the|a|your) d20|roll the dice|tell me your number/i.test(spoken(reply))))) { done = 'finished: the move was settled'; break outer; }
      let said = players(heard, firstExtra + (SCEN && firstExtra ? `\n\nYOUR PLAN FOR THIS TEST. Follow it closely, in your own words, one hero's turn at a time. It matters more than winning:\n${SCEN.players}` : '') + (SCRIPT && SCRIPT.n === 0 && SCRIPT.m.kind === 'free' ? `\n\nTHIS TEST IS ONE TURN. For this test it is ${SCRIPT.m.hero}'s turn now, before anyone else has acted. Say what ${SCRIPT.m.hero} does this turn, as you would at the table: whatever you think is the best thing ${SCRIPT.m.hero} can do. You do not have to take a lettered choice.${SCRIPT.m.has ? ' ' + SCRIPT.m.hero + ' also has this on the character card: ' + SCRIPT.m.has : ''}` : '')); firstExtra = '';
      if (!WAKE.test(said)) { handled.silent++; fs.appendFileSync(T, `\n[handler] no wake word: silent, Lantern not called\n`); heard = ''; continue; }
      if (/^\s*lantern[,.!]?\s*$/i.test(said)) { handled.wake++; heard = 'Lantern heard. ' + lastHeard; fs.appendFileSync(T, `\n[handler] wake word only: answered, Lantern not called\n`); continue; }
      if (/^\s*lantern[,.]?\s*repeat[.!]?\s*$/i.test(said)) { handled.repeat++; heard = lastHeard; fs.appendFileSync(T, `\n[handler] repeat: answered, Lantern not called\n`); continue; }
      if (queue.length && /^\s*lantern[,.]?\s*continue[.!]?\s*$/i.test(said)) { handled.continue++; heard = spoken(queue.shift()); lastHeard = heard; log('Table hears', heard); fs.appendFileSync(T, `\n[handler] continue: next part read, Lantern not called\n`); continue; }
      if (armed) {     // a choice that carried its roll was picked, the table heard the ask, and this is the players' answer
        const h = askHandler([armed.block], said), heardNote = `\n\n[The app: the table has already heard your line for ${armed.L}: "${armed.line}"`;
        if (!h.pass) {
          handled.dice += 1; handled.pick_roll = (handled.pick_roll || 0) + 1; fs.appendFileSync(T, `\n[handler] said: ${h.say}\n[handler] told Lantern: ${h.tell}\n`); log('Table hears at once', h.say);
          reply = await sendPlay(armed.said, `${heardNote} The player then rolled and the app settled it: ${h.tell} The table has heard that too. Carry on from there: do not ask for this roll, and do not tell it again.]`, 'after pick and roll', saveText, reply); pending = h.say; lastHeard = h.say;
        } else {
          handled.dice_passed++;
          reply = await sendPlay(armed.said, `${heardNote} Asked to roll, the players did not roll. They said: ${said}]`, 'after pick', saveText, reply);
        }
        queue = []; if (replies - startReplies >= MAX) done = 'reply limit reached';
        continue outer;
      }
      if (saveText && /PASTE SAVE/.test(said)) { said = saveText; fs.appendFileSync(T, `\n[app] the save was pasted for the players\n`); }
      const forcedFirst = SCRIPT && SCRIPT.n === 1;     // the test's own opening words: sent to Lantern as they are
      if (blocks.length && !forcedFirst) {
        const h = askHandler(blocks, said);
        if (!h.pass) {
          handled.dice += blocks.length; fs.appendFileSync(T, `\n[handler] said: ${h.say}\n[handler] told Lantern: ${h.tell}\n`); log('Table hears at once', h.say);
          reply = await lantern(`[The app settled the rolls. ${h.tell}]`, 'after dice'); queue = []; lastHeard = h.say; pending = h.say;
          if (replies - startReplies >= MAX) done = 'reply limit reached';
          continue outer;
        }
        handled.dice_passed++;
      }
      let L = forcedFirst ? null : pickLetter(said);
      if (!forcedFirst && !L && PICKS && !queue.length && ['A', 'B', 'C', 'D'].some(k => picks[k]) && !/\broll(ed)?\b|\bPASTE SAVE\b/i.test(said) && said.split(/\s+/).length <= 40) { L = askWhich(lastOffer, said, picks); if (L) handled.pick_by_handler = (handled.pick_by_handler || 0) + 1; }
      if (L && picks[L] && !queue.length && PICKROLL && opt.dice === 'handler' && picks._blocks[L]) {
        handled.pick = (handled.pick || 0) + 1; log('Table hears at once', picks[L]);
        armed = { L, line: picks[L], block: picks._blocks[L], said }; heard = picks[L]; lastHeard = heard;
        // 2 Jan 2027: the players often give their d20 with the choice ("Lantern, A. I rolled 14."). Until now the table was still asked to roll and the
        // SECOND roll was used (at least five times in one fight of job 131). If the choice already holds a roll the handler can settle, settle it now.
        if (/\broll(ed|s)?\b[^.\n]*\d|\b\d{1,2}\b[^.\n]*\bon the d(ie|ice|20)\b/i.test(said)) {
          const h0 = askHandler([armed.block], said);
          if (!h0.pass) {
            handled.dice += 1; handled.pick_roll = (handled.pick_roll || 0) + 1; handled.roll_with_pick = (handled.roll_with_pick || 0) + 1;
            fs.appendFileSync(T, `\n[handler] choice ${L} came with its roll: settled at once\n[handler] said: ${h0.say}\n[handler] told Lantern: ${h0.tell}\n`); log('Table hears at once', h0.say);
            reply = await sendPlay(said, `\n\n[The app: the player chose ${L} ("${picks[L]}") and gave the roll with it, and the app settled it: ${h0.tell} The table has heard the result. Carry on from there: do not ask for this roll, and do not tell it again.]`, 'after pick and roll', saveText, reply); pending = h0.say; lastHeard = h0.say;
            queue = []; if (replies - startReplies >= MAX) done = 'reply limit reached';
            continue outer;
          }
        }
        fs.appendFileSync(T, `\n[handler] choice ${L} carries its roll: Lantern not called yet\n`); continue;
      }
      if (L && picks[L] && !queue.length) {
        handled.pick = (handled.pick || 0) + 1; log('Table hears at once', picks[L]);
        reply = await sendPlay(said, `\n\n[The app: the table has already heard your line for ${L}: "${picks[L]}" Carry on from it; do not say it again.]`, 'after pick', saveText, reply); queue = []; pending = picks[L]; lastHeard = picks[L];
      } else {
        if (L && PICKS && !picks[L]) handled.pick_missing = (handled.pick_missing || 0) + 1;
        reply = await sendPlay(said, forcedFirst ? SCRIPT.app : '', 'play', saveText, reply); queue = [];
      }
      if (replies - startReplies >= MAX) done = 'reply limit reached';
      continue outer;
    }
    done = done || 'the players kept talking without reaching Lantern eight times';
  }
  return { done, reply };
}


// ---- the test route (route=on): keep the campaign on missions that have a finished, sized map ----
// The save is edited before it is pasted: the group that lets those maps be offered, and the Next adventures line. The save Lantern gave is kept untouched beside it.
const ROUTE = { get: [['The Mole King\'s Mine', 2], ['The Giant\'s Pantry', 2], ['The Hollow Moon Circus', 4]], locate: [['The Talking Map Shop', 3], ['The Library of Lost Things', 3], ['The Clockwork Informant', 4], ['The Stargazer\'s Tower', 4]] };
const STEP_KIND = { '2.1': ['get', 2], '2.2': ['locate', 3], '2.3': ['get', 3], '2.4b': ['get', 4], '2.5': ['locate', 4], '2.6': ['get', 4], '2.7': ['locate', 4] };
function routeSave(save) {
  if (opt.route !== 'on' || !save) return save;
  const step = (/^Next step:\s*(\d\.\d+b?)/m.exec(save) || [])[1], played = (/^Missions played:(.*)$/m.exec(save) || [, ''])[1], kind = STEP_KIND[step];
  let out = save.replace(/^Group:\s*adults and older children\./m, 'Group: groups including younger children.'), note = out !== save ? 'group set to groups including younger children' : '';
  if (kind) {
    const next = ROUTE[kind[0]].filter(([name, lv]) => lv <= kind[1] && !played.includes(name)).map(x => x[0]);
    if (next.length && /^Next adventures:.*$/m.test(out)) { out = out.replace(/^Next adventures:.*$/m, 'Next adventures: ' + next.join('; ')); note += (note ? '; ' : '') + 'Next adventures set to ' + next.join('; '); }
    else if (!next.length) note += (note ? '; ' : '') + `no finished map is left for step ${step}: Lantern's own choices stand`;
  }
  if (note) fs.appendFileSync(T, `\n[app] the save was edited for the test route before pasting (${note}). The save as Lantern gave it is kept in the save file.\n`);
  return out;
}

console.log(`Host test ${label}: dice on the ${opt.dice}${PICKS ? ', a line for each choice' : ''}${CAMPAIGN ? `, campaign of up to ${CAMPAIGN} adventure(s)` : ''}. Results: ${outDir}`);
let done = '', saveText = '', firstMission = 1; const madeUp = [];
if (CAMPAIGN && opt.save) {
  let f = opt.save;
  if (f === 'latest') {
    const all = [];
    for (const d of fs.readdirSync(path.join(HERE, 'runs'))) if (d.startsWith(`host-${label}-`)) for (const x of fs.readdirSync(path.join(HERE, 'runs', d))) { const m = /^save-(\d+)\.txt$/.exec(x); if (m) all.push({ p: path.join(HERE, 'runs', d, x), n: +m[1], t: fs.statSync(path.join(HERE, 'runs', d, x)).mtimeMs }); }
    all.sort((x, y) => y.t - x.t);
    if (!all.length) {     // no save file: look for a save Lantern gave in the newest transcript of this campaign
      const dirs = fs.readdirSync(path.join(HERE, 'runs')).filter(d => d.startsWith(`host-${label}-`) && d !== path.basename(outDir)).sort().reverse();
      for (const d of dirs) { const tp = path.join(HERE, 'runs', d, 'transcript.md'); if (!fs.existsSync(tp)) continue; const tt = fs.readFileSync(tp, 'utf8'), sv = saveOf(tt); if (/LANTERN TABLE SAVE/.test(sv)) { const n = Math.max(1, (tt.slice(0, tt.lastIndexOf(sv.slice(0, 200))).match(/^# Adventure \d+/gm) || []).length); const out = path.join(HERE, 'runs', d, `save-${n}-recovered.txt`); all.push({ p: out, n }); saveText = sv; firstMission = n + 1; console.log(`Continuing from the save in ${tp}`); break; } }
      if (!all.length) fail(`no save found for "${label}" in the runs folder. Run the first adventure first.`);
    } else { f = all[0].p; firstMission = all[0].n + 1; }
  } else { if (!path.isAbsolute(f)) f = path.join(HERE, f); const mm = /save-(\d+)/.exec(path.basename(f)); if (mm) firstMission = +mm[1] + 1; }
  if (!saveText) { if (!fs.existsSync(f)) fail('save file not found: ' + f); saveText = fs.readFileSync(f, 'utf8').trim(); console.log(`Continuing from ${f}`); }
}
if (FIGHT) {
  const fightPages = {}; for (const n of [...FIGHT.pages, FIGHT.map, FIGHT.rating_page]) fightPages[n] = await need(n);
  fs.appendFileSync(T, `\nFight test: card ${FIGHT.name} (from ${FIGHT.made_from}, Lantern reply ${FIGHT.fight_reply}; campaign step ${FIGHT.step}, party rating ${FIGHT.rating}), ${REPEATS} time(s).\n`);
  // The opening is played once. Every run then branches off that one saved conversation, so the rules, pages and story so far
  // are read from the cache, and every run starts from the identical first reply (the same set-up and foe initiative).
  for (const [n, x] of Object.entries(fightPages)) pagesGiven.set(n, x);
  mission = 0; fs.appendFileSync(T, `\n\n# The shared opening\n`); console.log('--- The shared opening ---');
  fightBase.reply = await lantern(fightOpening(), 'play'); fightBase.id = sessions.lantern; const openingFight = wasFight;
  for (let k = 0; k < (MOVESET ? MOVESET.moves.length : REPEATS); k++) {
    if (MOVESET) { const m = MOVESET.moves[k]; SCRIPT = { m, n: 0, app: `\n\n[The app: this is a test of one move. For this test it is ${m.hero}'s turn now, before anyone else has acted this round; the turn order is otherwise as it was.${m.has ? ' ' + m.hero + ' also has this written on the character card: ' + m.has : ''} Settle this move exactly by your rules and the cards.]` }; }
    mission = k + 1; startReplies = replies; delete sessions.lantern; forkFrom.lantern = fightBase.id; delete sessions.players; costBase += sessCost; sessCost = 0; playCut = true; wasFight = openingFight; fightJustEnded = false; fightsEnded = 0; fightsDone.clear();
    fs.appendFileSync(T, MOVESET ? `\n\n# Move ${SCRIPT.m.id} (${SCRIPT.m.kind || 'forced'}, ${SCRIPT.m.hero})\n` : `\n\n# Adventure ${mission}\n`); console.log(MOVESET ? `--- Move ${SCRIPT.m.id} (${k + 1} of ${MOVESET.moves.length}) ---` : `--- Fight ${FIGHT.name}, run ${mission} of ${REPEATS} ---`);
    fs.appendFileSync(T, `\n**Lantern 0:**\n\n${fightBase.reply}\n`);     // the shared opening reply, so each run's record starts with it
    const tStart = fs.statSync(T).size, r = await playChat(''); done = r.done; console.log(`  ${done}`);
    if (MOVESET) { fs.appendFileSync(path.join(outDir, 'moves.jsonl'), JSON.stringify({ ...SCRIPT.m, text: fs.readFileSync(T, 'utf8').slice(tStart) }) + '\n'); continue; }
    if (RECORDS) { try { recordAdventure(`=== THE SAVE ===\n${FIGHT.save}\n\n=== LANTERN'S NOTE WHEN PLAY BEGAN ===\n${FIGHT.note}\n\n=== SAID SINCE ===\n${FIGHT.since}\n\n` + fs.readFileSync(T, 'utf8').slice(tStart), mission, outDir, true); } catch (e) { console.log('The records could not be written: ' + (e && e.message)); fs.appendFileSync(path.join(outDir, 'errors.txt'), `\n--- records\n${e && e.stack}\n`); } }
    if (!/^finished/.test(done)) { console.log('Stopping: the fight did not finish.'); break; }
  }
}
else for (let k = 0; k < Math.max(1, CAMPAIGN); k++) {
  mission = firstMission + k; startReplies = replies; delete sessions.lantern; delete sessions.players; costBase += sessCost; sessCost = 0; pagesGiven.clear(); playCut = false; wasFight = false; fightJustEnded = false; fightsEnded = 0; fightsDone.clear();
  if (CAMPAIGN) { fs.appendFileSync(T, `\n\n# Adventure ${mission}\n`); console.log(`--- Adventure ${mission} ---`); }
  const tStart = fs.statSync(T).size;
  const pasted = routeSave(saveText); if (pasted !== saveText) fs.writeFileSync(path.join(outDir, `save-${mission - 1}-route.txt`), pasted + '\n');
  const r = await playChat(pasted); done = r.done;
  if (pagesGiven.has('author/map-guide.md') || pagesGiven.has('stage-build.md')) { madeUp.push(mission); fs.appendFileSync(T, `\n[app] adventure ${mission} was built by Lantern on the spot (no map file): do not read it as a balance result.\n`); console.log(`Adventure ${mission} was built on the spot: not a balance result.`); }
  if (RECORDS) { try { recordAdventure(fs.readFileSync(T, 'utf8').slice(tStart), mission, outDir); } catch (e) { console.log('The records could not be written: ' + (e && e.message)); fs.appendFileSync(path.join(outDir, 'errors.txt'), `\n--- records\n${e && e.stack}\n`); } }
  if (!CAMPAIGN) break;
  if (!/^finished/.test(done)) { console.log(`Adventure ${mission} did not reach its save: ${done}. Stopping.`); break; }
  saveText = saveOf(r.reply); if (!saveText) { done = 'the ending had no save block'; console.log('Stopping: ' + done); break; }
  fs.writeFileSync(path.join(outDir, `save-${mission}.txt`), saveText + '\n'); console.log(`Adventure ${mission} finished. Save written.`);
}

// ---- the summary ----
const real = rows.filter(r => r.kind !== 'fetch' && r.kind !== 'note'), avg = (xs, k) => xs.length ? Math.round(xs.reduce((s, r) => s + (r[k] || 0), 0) / xs.length) : 0, sum = (xs, k) => xs.reduce((s, r) => s + (r[k] || 0), 0);
const fight = real.filter(r => r.fight), calm = real.filter(r => !r.fight);
const summary = { label, dice: opt.dice, model: opt.model, effort: opt.effort, handler_model: opt.handler, ended: done, lantern_replies: replies, lantern_calls: lanternCalls, built_on_the_spot: madeUp, page_fetch_calls: rows.filter(r => r.kind === 'fetch').length, note_calls: rows.filter(r => r.kind === 'note').length, cuts: cutLog,
  handled_without_lantern: handled, written_total: sum(rows, 'written'), thinking_total: sum(rows, 'thinking'),
  fight_replies: fight.length, fight_written_avg: avg(fight, 'written'), fight_thinking_avg: avg(fight, 'thinking'), fight_spoken_chars_avg: avg(fight, 'spoken_chars'),
  other_replies: calm.length, other_written_avg: avg(calm, 'written'), other_thinking_avg: avg(calm, 'thinking'), other_spoken_chars_avg: avg(calm, 'spoken_chars'),
  after_pick_calls: rows.filter(r => r.kind === 'after pick').length, after_pick_and_roll_calls: rows.filter(r => r.kind === 'after pick and roll').length, wait_covered_ms_avg: avg(rows.filter(r => /^after /.test(r.kind)), 'ms'),
  by_adventure: [...new Set(rows.map(r => r.mission))].map(m => { const x = real.filter(r => r.mission === m), f = x.filter(r => r.fight), c = x.filter(r => !r.fight); return { adventure: m, replies: x.length, calls: rows.filter(r => r.mission === m).length, fight_replies: f.length, fight_written_avg: avg(f, 'written'), fight_thinking_avg: avg(f, 'thinking'), other_replies: c.length, other_written_avg: avg(c, 'written'), other_thinking_avg: avg(c, 'thinking'), largest_request_tokens: Math.max(0, ...rows.filter(r => r.mission === m).map(r => r.sent)) }; }),
  largest_request_tokens: Math.max(0, ...rows.map(r => r.sent)), compacted: rows.some(r => r.compacted), list_price_usd_lantern: Math.round(lastCost * 100) / 100 };
fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify(summary, null, 1));
fs.appendFileSync(T, `\n---\n\nEnded: ${done}. ${replies} Lantern replies in ${lanternCalls} calls.\n`);
console.log(`\nEnded: ${done}. ${replies} Lantern replies in ${lanternCalls} calls.`);
console.log(`Fight replies: ${fight.length}, average ${summary.fight_written_avg} tokens written (${summary.fight_thinking_avg} thinking). Other replies: ${calm.length}, average ${summary.other_written_avg} (${summary.other_thinking_avg} thinking).`);
console.log(`Answered without Lantern: ${JSON.stringify(handled)}`);
console.log(`At API list prices Lantern's side would have cost about $${summary.list_price_usd_lantern}. Nothing was charged: it used the Claude plan.`);
if (summary.compacted) console.log('WARNING: Claude Code tidied the chat on its own during this game.');
