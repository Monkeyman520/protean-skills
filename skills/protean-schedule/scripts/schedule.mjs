// Pure schedule calculation. Read a single JSON request from stdin.
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

const requestFields = ['tasks', 'source', 'strategy', 'max_parallel', 'worker_limit',
  'operation', 'progress', 'waves', 'source_fingerprint'];
const lists = ['depends_on', 'after', 'verification_requires', 'conflicts_with',
  'write_targets', 'shared_resources'];
const taskFields = [...lists, 'id', 'title', 'duration', 'priority', 'checkpoint'];
const runtime = ['operation', 'progress', 'waves', 'source_fingerprint'];

class InvalidSchedule extends Error {}

function check(condition, message) {
  if (!condition) throw new InvalidSchedule(message);
}

const record = x => x !== null && typeof x === 'object' && !Array.isArray(x);
const text = x => typeof x === 'string' && x.trim().length > 0;
const integer = (x, min = 1) => Number.isInteger(x) && x >= min && x <= 1e9;
const overlaps = (set, values) => values.some(value => set.has(value));
const subset = (values, set) => values.every(value => set.has(value));

function checkFields(obj, allowed, kind) {
  check(record(obj), 'invalid ' + kind);
  for (const key of Object.keys(obj)) {
    check(allowed.includes(key), 'unknown ' + kind + ' field: ' + key);
  }
}

function parse(data) {
  checkFields(data, requestFields, 'request');
  check(Array.isArray(data.tasks) && data.tasks.length, 'invalid tasks');
  check(!('source' in data) || typeof data.source === 'string', 'invalid source');
  for (const key of ['max_parallel', 'worker_limit']) {
    check(!(key in data) || integer(data[key]), 'invalid ' + key);
  }
  const tasks = new Map();
  for (const item of data.tasks) {
    checkFields(item, taskFields, 'task');
    const { id } = item;
    check(typeof id === 'string' && /^[A-Za-z0-9_-]+$/.test(id), 'invalid id');
    check(!tasks.has(id), 'duplicate: ' + id);
    for (const field of ['title', 'checkpoint']) {
      check(!(field in item) || text(item[field]), 'invalid ' + field + ': ' + id);
    }
    check(!('duration' in item) || integer(item.duration), 'invalid duration: ' + id);
    check(!('priority' in item) || integer(item.priority, 0), 'invalid priority: ' + id);
    const task = { ...item };
    for (const field of lists) {
      const values = field in item ? item[field] : [];
      check(Array.isArray(values) && values.every(text), 'invalid ' + field + ': ' + id);
      task[field] = [...new Set(values)];
    }
    tasks.set(id, task);
  }
  for (const [id, task] of tasks) {
    for (const field of lists.slice(0, 4)) {
      for (const ref of task[field]) {
        check(tasks.has(ref), 'missing: ' + id + ' -> ' + ref);
        check(ref !== id, 'self: ' + id);
      }
    }
  }
  return tasks;
}

function fingerprint(data) {
  const keys = [...new Set([...requestFields.filter(k => !runtime.includes(k)), ...taskFields])];
  const raw = JSON.stringify(data, keys.sort());
  return 'sha256:' + createHash('sha256').update(raw).digest('hex');
}

function conflict(a, b) {
  if (a.conflicts_with.includes(b.id) || b.conflicts_with.includes(a.id)
    || overlaps(new Set(a.shared_resources), b.shared_resources)) return true;
  const path = p => p.replaceAll('\\', '/').replace(/\/+$/, '') + '/';
  const right = b.write_targets.map(path);
  return a.write_targets.map(path).some(x => right.some(y => x.startsWith(y) || y.startsWith(x)));
}

function graph(tasks, ids) {
  const starts = new Map();
  const needs = new Map();
  const ancestors = new Map();
  for (const [id, t] of tasks) {
    starts.set(id, [...new Set([...t.depends_on, ...t.after])]);
    needs.set(id, [...starts.get(id), ...t.verification_requires]);
  }
  const expand = parents => [...new Set([...parents, ...parents.flatMap(p => ancestors.get(p))])];
  while (ancestors.size < ids.length) {
    const remaining = ids.filter(k => !ancestors.has(k));
    const layer = remaining.filter(k => subset(needs.get(k), ancestors));
    check(layer.length, 'cycle: ' + remaining.join(','));
    for (const id of layer) ancestors.set(id, expand(needs.get(id)));
  }
  // Verification gates consumers of a result, not the producer's own start.
  const release = new Map(ids.map(id => [id, expand(starts.get(id))]));
  return { starts, ancestors, release };
}

function metrics(tasks, pending, ancestors, starts) {
  const weighted = pending.size > 0 && [...pending].every(k => 'duration' in tasks.get(k));
  const impact = Object.fromEntries([...tasks.keys()].map(k => [k, 0]));
  const paths = new Map();
  const lengths = new Map();
  function longest(options) {
    let best;
    for (const [key, n] of lengths) {
      if (options.includes(key) && n > (lengths.get(best) ?? 0)) best = key;
    }
    return best;
  }
  for (const [id, parents] of ancestors) {
    for (const p of parents) impact[p]++;
    if (!pending.has(id)) continue;
    const task = tasks.get(id);
    const parent = longest(starts.get(id));
    const gate = longest(task.verification_requires);
    const finish = (lengths.get(parent) ?? 0) + (weighted ? task.duration : 1);
    if (gate && lengths.get(gate) > finish) {
      lengths.set(id, lengths.get(gate));
      paths.set(id, paths.get(gate));
    } else {
      lengths.set(id, finish);
      paths.set(id, [...(paths.get(parent) ?? []), id]);
    }
  }
  const tip = longest([...pending]);
  return { impact, critical_path: paths.get(tip) ?? [],
    critical_duration: weighted ? lengths.get(tip) : null };
}

function calculate(data) {
  const tasks = parse(data);
  const ids = [...tasks.keys()];
  const { operation = 'generate', progress = {} } = data;
  let { strategy = 'barrier' } = data;
  check(['generate', 'validate', 'explain', 'reschedule'].includes(operation), 'invalid operation');
  check(['barrier', 'ready', 'serial', 'auto'].includes(strategy), 'invalid strategy');
  const digest = fingerprint(data);
  const warnings = [];
  if ('source_fingerprint' in data && data.source_fingerprint !== digest) {
    check(operation === 'reschedule', 'stale fingerprint');
    warnings.push('stale fingerprint replaced');
  }
  const { starts, ancestors, release } = graph(tasks, ids);
  const conflicts = new Map(ids.map(k => [k, new Set()]));
  for (const [i, a] of ids.entries()) {
    for (const b of ids.slice(i + 1)) {
      if (conflict(tasks.get(a), tasks.get(b))) {
        conflicts.get(a).add(b);
        conflicts.get(b).add(a);
      }
    }
  }
  check(record(progress), 'invalid progress');
  const state = new Map(Object.entries(progress));
  for (const [k, status] of state) {
    check(tasks.has(k) && ['pending', 'running', 'completed', 'failed', 'blocked', 'waiting']
      .includes(status), 'invalid progress: ' + k);
  }
  const done = new Set(ids.filter(k => state.get(k) === 'completed'));
  const busy = ids.filter(k => state.get(k) === 'running');
  const stopped = new Set(ids.filter(k => ['blocked', 'failed'].includes(state.get(k))));
  const affected = ids.filter(k => stopped.has(k) || overlaps(stopped, ancestors.get(k)));
  const verificationBlocked = affected.filter(k => busy.includes(k));
  const blocked = affected.filter(k => !busy.includes(k));
  for (const k of ids) {
    if (done.has(k)) check(subset(ancestors.get(k), done), 'inconsistent progress: ' + k);
    if (busy.includes(k) || state.get(k) === 'waiting') {
      check(subset(release.get(k), done) && !blocked.includes(k), 'inconsistent progress: ' + k);
    }
  }
  const pending = new Set(ids.filter(k => (!state.has(k) || state.get(k) === 'pending')
    && !blocked.includes(k)));
  const order = [...ids].sort((a, b) => (tasks.get(b).priority ?? 0) - (tasks.get(a).priority ?? 0));
  const checkpoints = Object.fromEntries(ids.filter(k => tasks.get(k).checkpoint)
    .map(k => [k, tasks.get(k).checkpoint]));
  let cap = Math.min(data.max_parallel ?? ids.length, data.worker_limit ?? ids.length);
  if (strategy === 'auto') {
    strategy = cap === 1 ? 'serial' : Object.keys(checkpoints).length ? 'barrier' : 'ready';
  }
  if (strategy === 'serial') cap = 1;

  function checkGroup(group) {
    check(group.length <= cap, 'wave over capacity');
    for (const [i, a] of group.entries()) {
      for (const b of group.slice(i + 1)) {
        check(!conflicts.get(a).has(b), 'conflict: ' + a + ',' + b);
      }
    }
  }
  function select(remaining, limit, active = []) {
    // Revisit skipped consumers once their verification peers have a slot.
    const group = [];
    const chosen = new Set(active);
    while (group.length < limit) {
      const before = group.length;
      for (const k of order) {
        if (group.length >= limit) break;
        if (chosen.has(k) || !remaining.has(k) || overlaps(remaining, release.get(k))) continue;
        if (overlaps(conflicts.get(k), [...chosen]) ||
            ancestors.get(k).some(p => remaining.has(p) && !chosen.has(p))) continue;
        group.push(k);
        chosen.add(k);
      }
      if (group.length === before) break;
    }
    return group;
  }
  function pack(limit) {
    const remaining = new Set(pending);
    const groups = [];
    while (remaining.size) {
      const group = select(remaining, limit);
      check(group.length, 'unschedulable');
      groups.push(group);
      for (const k of group) remaining.delete(k);
    }
    return groups;
  }

  checkGroup(busy);
  const unconstrained = pack(ids.length);
  const logical = unconstrained.reduce((n, group) => Math.max(n, group.length), 0);
  let waves;
  if (operation === 'validate' || (operation === 'explain' && 'waves' in data)) {
    waves = data.waves;
    check(Array.isArray(waves), 'invalid waves');
    const remaining = new Set(pending);
    for (const group of waves) {
      check(Array.isArray(group) && group.length, 'invalid wave');
      const seen = new Set();
      for (const k of group) {
        check(typeof k === 'string', 'invalid wave');
        check(remaining.has(k) && !seen.has(k), 'unexpected task: ' + k);
        check(!overlaps(remaining, release.get(k)), 'not ready: ' + k);
        seen.add(k);
      }
      checkGroup(group);
      for (const k of group) {
        check(ancestors.get(k).every(p => !remaining.has(p) || seen.has(p)),
          'verification deferred: ' + k);
      }
      for (const k of group) remaining.delete(k);
    }
    check(!remaining.size, 'incomplete schedule');
    if (!('source_fingerprint' in data)) warnings.push('source freshness not checked');
  } else {
    waves = cap >= logical ? unconstrained : pack(cap);
  }

  // Preview assumes current workers finish. Only 'next' accounts for live locks.
  let next = [];
  // Keep live consumers' slots and locks until their providers can finish.
  let stalled = busy.filter(k => overlaps(pending, ancestors.get(k)));
  while (strategy === 'ready' && stalled.length && stalled.length < cap &&
         !stalled.some(k => tasks.get(k).checkpoint)) {
    const held = stalled.filter(k => ancestors.get(k).some(p =>
      stalled.includes(p) || (pending.has(p) && stalled.some(a => conflicts.get(a).has(p)))));
    if (held.length === stalled.length) break;
    stalled = held;
  }
  if (stalled.length) warnings.push('verification stall: ' + stalled.join(','));
  else if (!Object.values(progress).includes('waiting') && !busy.some(k => tasks.get(k).checkpoint)) {
    if (strategy === 'ready') next = select(new Set([...pending, ...busy]), cap - busy.length, busy);
    else if (!busy.length && waves.length) next = waves[0];
  }
  const result = { valid: true, errors: [], warnings, source_fingerprint: digest,
    strategy, waves, next, blocked, verification_blocked: verificationBlocked, checkpoints, logical_parallel: logical,
    effective_parallel: Math.min(cap, logical), ...metrics(tasks, pending, ancestors, starts) };
  if (operation === 'explain') {
    result.reasons = Object.fromEntries(ids.map(k => [k, {
      requires: [...starts.get(k)].sort(),
      verification: [...tasks.get(k).verification_requires].sort(),
      conflicts: [...conflicts.get(k)].sort(),
    }]));
  }
  return result;
}

export function schedule(data) {
  try {
    return calculate(data);
  } catch (err) {
    if (!(err instanceof InvalidSchedule)) throw err;
    return { valid: false, errors: [err.message] };
  }
}

function parseInput(bytes) {
  // Preserve a leading BOM so JSON.parse rejects it like Python's UTF-8 decoder.
  const raw = new TextDecoder('utf-8', { fatal: true, ignoreBOM: true }).decode(bytes);
  const data = JSON.parse(raw);
  // After syntax validation, scan complete string tokens before trusting the
  // collapsed object. Each object has its own set of decoded property names.
  const stack = [];
  for (const match of raw.matchAll(/"(?:[^"\\]|\\.)*"(\s*:)?|[{}]|-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?/g)) {
    const [token, colon] = match;
    if (token === '{') stack.push(new Set());
    else if (token === '}') stack.pop();
    else if (token.startsWith('"')) {
      const value = JSON.parse(colon ? token.slice(0, -colon.length) : token);
      if (/[\uD800-\uDFFF]/u.test(value)) throw new SyntaxError('invalid Unicode');
      if (colon) {
        const keys = stack.at(-1);
        if (keys.has(value)) throw new SyntaxError('duplicate key');
        keys.add(value);
      }
    } else if (!Number.isFinite(Number(token))) throw new SyntaxError('invalid number');
  }
  return data;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  let result;
  try {
    result = schedule(parseInput(readFileSync(0)));
  } catch (err) {
    if (!(err instanceof SyntaxError) && err.code !== 'ERR_ENCODING_INVALID_ENCODED_DATA') throw err;
    result = { valid: false, errors: ['invalid JSON'] };
  }
  console.log(JSON.stringify(result));
  process.exitCode = result.valid ? 0 : 1;
}
