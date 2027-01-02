#!/usr/bin/env node
// Lantern Table: session runner. Start it once (double-click start-session.bat) and leave the window open.
// Claude drops small job files into tools\players\queue, this runs each one, and Claude reads the results itself.
// Everything runs on the Claude plan through Claude Code: no API key is used, and any key in this window is cleared first.
//
// It can ONLY run the test script cchost.mjs, fetched fresh from the rewrite-full branch, and only with checked options:
// it never runs any other command, whatever a job file says. A job file is JSON, named anything ending .sjob, for example:
//   { "label": "campaign", "missions": 1, "save": "latest" }            play one adventure from the newest save
//   { "record": "host-campaign-handler-2026-12-29T17-42-41" }           write the records for a finished run
//   { "label": "newheroes", "brief": "newheroes" }                      a new game with the players in v12/app/players-newheroes.md
//   { "fight": "dragon-f1-old", "moves": "l1-old-a" }                 single-move tests on a fight card (a set in v12/app/moves)
//   { "fight": "mine-f1", "repeats": 5 }                               one fight from a fixed start, five times (a card in v12/app/fights)
// A job file may also end .fjob (an older copy of this runner ignores those).
// Limits: at most MAX adventures since it was started (default 4; change with  node ccsession.mjs 8), at most 3 a job.
// To stop it: close the window, or put a file called STOP in the queue folder.
import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const Q = path.join(HERE, 'queue'), DONE = path.join(Q, 'done');
fs.mkdirSync(DONE, { recursive: true });
const MAX = Math.max(1, Math.min(30, parseInt(process.argv[2], 10) || 4));     // Joe, 31 December 2026: up to 30 adventures a window (was 12)
const RUNNER_URL = 'https://raw.githubusercontent.com/josephralee-oss/lantern-table/rewrite-full/v12/app/ccsession.mjs', SELF = fileURLToPath(import.meta.url);
const SCRIPT_URL = 'https://raw.githubusercontent.com/josephralee-oss/lantern-table/rewrite-full/v12/app/cchost.mjs';
const NAME = /^[a-z0-9][a-z0-9-]{0,39}$/;
const RUN = /^(host|recorder)-[A-Za-z0-9-]{1,80}$/;
const SAVE = /^(latest|save-\d{1,2}(-route)?\.txt)$/;
const ONE_OF = { dice: ['handler', 'lantern'], picks: ['off', 'on', 'roll'], cuts: ['off', 'on'], route: ['on', 'off'], records: ['on', 'off'],
  model: ['claude-sonnet-5-6', 'claude-sonnet-5-5'], effort: ['low', 'medium', 'high'], players: ['claude-sonnet-5-6', 'claude-haiku-5-5'],
  handler: ['claude-haiku-5-5', 'claude-sonnet-5-6'], recorder: ['claude-sonnet-5-6'] };
const BRIEFS = ['newheroes'];
const DEFAULTS = { dice: 'handler', picks: 'roll', cuts: 'on', players: 'claude-sonnet-5-6' };
const sleep = (ms) => new Promise(r => setTimeout(r, ms));
const now = () => new Date().toISOString().slice(0, 19).replace('T', ' ');
let used = Math.max(0, parseInt(process.env.LANTERN_SESSION_USED, 10) || 0), done = 0, failed = 0, last = '';
const status = (state, extra = {}) => { try { fs.writeFileSync(path.join(Q, 'session-status.json'), JSON.stringify({ time: now(), state, adventures_used: used, adventures_limit: MAX, jobs_done: done, jobs_failed: failed, last_job: last, ...extra }, null, 1)); } catch {} };
const log = (s) => { console.log(`[${now()}] ${s}`); try { fs.appendFileSync(path.join(Q, 'session-log.txt'), `[${now()}] ${s}\n`); } catch {} };

// 2 Jan 2027: a job may name the exact commit whose pages the test reads ("commit": 40 hex digits, a commit of this same repository). GitHub serves a
// branch's files up to five minutes late after a push; a commit's files at once. It only changes which copy of v12/ cchost.mjs reads: nothing else.
function check(j) {
  if (!j || typeof j !== 'object' || Array.isArray(j) || j.commit === undefined) return check0(j);
  if (typeof j.commit !== 'string' || !/^[0-9a-f]{40}$/.test(j.commit)) return 'bad commit';
  const { commit, ...rest } = j, r = check0(rest);
  if (typeof r === 'string' || r.args[0] === 'recorder') return r;
  return { ...r, args: [...r.args.filter(a => !/^branch=/.test(a)), 'branch=' + commit] };
}
// returns { args, adventures } or a string saying what is wrong
function check0(j) {
  if (!j || typeof j !== 'object' || Array.isArray(j)) return 'not a job';
  for (const k of Object.keys(j)) if (!['label', 'missions', 'save', 'max', 'seed', 'record', 'fight', 'repeats', 'brief', 'moves', 'scenario', ...Object.keys(ONE_OF)].includes(k)) return 'unknown option: ' + k;
  for (const k of Object.keys(ONE_OF)) if (j[k] !== undefined && !ONE_OF[k].includes(j[k])) return `bad ${k}`;
  if (j.record !== undefined) {
    if (typeof j.record !== 'string' || !RUN.test(j.record)) return 'bad record';
    if (!fs.existsSync(path.join(HERE, 'runs', j.record, 'transcript.md'))) return 'no such run';
    return { args: ['recorder', 'record=' + j.record], adventures: 0 };
  }
  if (j.fight !== undefined) {     // one fight from a fixed start: three runs count as one adventure towards the limit
    if (typeof j.fight !== 'string' || !NAME.test(j.fight)) return 'bad fight';
    if (j.moves !== undefined) {     // single-move tests on that fight card (v12/app/moves/<set>.json): about one or two Lantern replies a move
      if (typeof j.moves !== 'string' || !NAME.test(j.moves)) return 'bad moves';
      if (j.brief !== undefined && (typeof j.brief !== 'string' || !BRIEFS.includes(j.brief))) return 'bad brief';     // the players who hold that card's heroes
      const o = { ...DEFAULTS, ...j, max: 300, records: 'off' }; delete o.label; delete o.missions; delete o.save; delete o.record; delete o.repeats;
      return { args: [j.moves, ...Object.entries(o).map(([k, v]) => `${k}=${v}`)], adventures: 1 };
    }
    const repeats = j.repeats === undefined ? 3 : j.repeats;
    if (j.scenario !== undefined && (typeof j.scenario !== 'string' || !NAME.test(j.scenario))) return 'bad scenario';     // a plan for that fight card (v12/app/scenarios)
    if (j.brief !== undefined && (typeof j.brief !== 'string' || !BRIEFS.includes(j.brief))) return 'bad brief';
    if (!Number.isInteger(repeats) || repeats < 1 || repeats > 6) return 'repeats must be 1 to 6';
    if (j.seed !== undefined && (!Number.isInteger(j.seed) || j.seed < 0 || j.seed > 999999)) return 'bad seed';
    const o = { ...DEFAULTS, ...j, repeats, max: 300 }; delete o.label; delete o.missions; delete o.save; delete o.record;
    return { args: [j.fight, ...Object.entries(o).map(([k, v]) => `${k}=${v}`)], adventures: Math.ceil(repeats / 3) };
  }
  const label = j.label === undefined ? 'campaign' : j.label;
  if (typeof label !== 'string' || !NAME.test(label)) return 'bad label';
  if (j.brief !== undefined) {     // a new game with another set of players (v12/app/players-<brief>.md): one adventure, from setup and hero creation to the save
    if (typeof j.brief !== 'string' || !BRIEFS.includes(j.brief)) return 'bad brief';
    const max = j.max === undefined ? 260 : j.max;
    if (!Number.isInteger(max) || max < 10 || max > 300) return 'max must be 10 to 300';
    const o = { ...DEFAULTS, ...j, max, records: 'on' }; delete o.label; delete o.missions; delete o.save; delete o.record;
    return { args: [label, ...Object.entries(o).map(([k, v]) => `${k}=${v}`)], adventures: 1 };
  }
  const missions = j.missions === undefined ? 1 : j.missions;
  if (!Number.isInteger(missions) || missions < 1 || missions > 3) return 'missions must be 1 to 3';
  const max = j.max === undefined ? 260 : j.max;
  if (!Number.isInteger(max) || max < 10 || max > 300) return 'max must be 10 to 300';
  const save = j.save === undefined ? 'latest' : j.save;
  if (typeof save !== 'string' || !SAVE.test(save)) return 'bad save';
  if (j.seed !== undefined && (!Number.isInteger(j.seed) || j.seed < 0 || j.seed > 999999)) return 'bad seed';
  const o = { ...DEFAULTS, ...j, missions, max, save }; delete o.label; delete o.record;
  return { args: [label, ...Object.entries(o).map(([k, v]) => `${k}=${v}`)], adventures: missions };
}

// Before each job: if a newer copy of this runner is on the branch, save it and carry on as that copy in this same window,
// keeping the count of adventures used. So a change to the runner never needs the window restarting.
async function selfUpdate() {
  try {
    const r = await fetch(RUNNER_URL, { cache: 'no-store' }); if (!r.ok) return;
    const t = await r.text(); if (t.length < 3000 || !t.includes('Lantern session runner') || t === fs.readFileSync(SELF, 'utf8')) return;
    fs.writeFileSync(SELF, t); log('A newer session runner was fetched. Carrying on as the new one, in this window.'); status('updating');
    const c = spawnSync(process.execPath, [SELF, String(MAX)], { cwd: HERE, env: { ...process.env, LANTERN_SESSION_USED: String(used) }, stdio: 'inherit' });
    process.exit(c.status === null ? 1 : c.status);
  } catch {}
}
async function fetchScript() {
  const r = await fetch(SCRIPT_URL, { cache: 'no-store' });
  if (!r.ok) throw new Error('GitHub answered ' + r.status);
  const t = await r.text();
  if (t.length < 20000 || !t.includes('recordAdventure')) throw new Error('the fetched file does not look like the test script');
  fs.writeFileSync(path.join(HERE, 'ccsession-run.mjs'), t);
}

const retried = new Set();
console.log(`Lantern session runner. Watching ${Q} for .sjob files. Limit: ${MAX} adventures. Close this window to stop.`);
status('waiting');
for (;;) {
  if (fs.existsSync(path.join(Q, 'STOP'))) { log('STOP file found. Stopping.'); status('stopped'); break; }
  const jobs = fs.readdirSync(Q).filter(f => f.endsWith('.sjob') || f.endsWith('.fjob')).sort();
  if (!jobs.length) { await sleep(5000); continue; }
  await selfUpdate();
  const f = jobs[0]; last = f; let j = null, c;
  try { j = JSON.parse(fs.readFileSync(path.join(Q, f), 'utf8')); c = check(j); } catch { c = 'not valid JSON'; }
  const stamp = now().replace(/[: ]/g, '-');
  if (typeof c === 'string' && /^unknown option|^bad (brief|moves|scenario)/.test(c) && !retried.has(f)) { retried.add(f); log(`${f}: not understood (${c}). Waiting a minute in case a newer runner is on its way.`); await sleep(60000); continue; }     // GitHub can serve the old runner for a few minutes after a push
  if (typeof c === 'string') { failed++; log(`${f}: REFUSED (${c}).`); fs.renameSync(path.join(Q, f), path.join(DONE, `${stamp}-refused-${f}`)); status('waiting', { last_result: 'refused: ' + c }); continue; }
  if (used + c.adventures > MAX) { failed++; log(`${f}: REFUSED (it would pass the limit of ${MAX} adventures for this window).`); fs.renameSync(path.join(Q, f), path.join(DONE, `${stamp}-refused-${f}`)); status('waiting', { last_result: 'refused: over the limit' }); continue; }
  try { await fetchScript(); } catch (e) { log(`${f}: could not fetch the test script (${e.message}). Trying again in a minute.`); status('waiting', { last_result: 'fetch failed' }); await sleep(60000); continue; }
  fs.renameSync(path.join(Q, f), path.join(DONE, `${stamp}-running-${f}`));
  log(`${f}: starting  node cchost.mjs ${c.args.join(' ')}`); status('running', { job: j, started: now() });
  const env = { ...process.env }; delete env.ANTHROPIC_API_KEY; delete env.ANTHROPIC_AUTH_TOKEN;
  const r = spawnSync(process.execPath, [path.join(HERE, 'ccsession-run.mjs'), ...c.args], { cwd: HERE, env, stdio: 'inherit' });
  used += c.adventures;
  if (r.status === 0) { done++; log(`${f}: finished.`); } else { failed++; log(`${f}: ended with code ${r.status}.`); }
  try { fs.renameSync(path.join(DONE, `${stamp}-running-${f}`), path.join(DONE, `${stamp}-${r.status === 0 ? 'done' : 'failed'}-${f}`)); } catch {}
  status('waiting', { last_result: r.status === 0 ? 'finished' : 'ended with code ' + r.status });
}
