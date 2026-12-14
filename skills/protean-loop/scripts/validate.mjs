// Validate a JSON workflow graph. No actions, commands, or templates are executed.
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

const flowKeys = ['name', 'scope', 'entry', 'max_steps', 'steps', 'required_approvals'];
const stepKeys = ['id', 'action', 'params', 'on_success', 'on_failure',
  'max_attempts', 'requires_approval'];
const success = null; // Not a legal step ID.
const record = value => value !== null && typeof value === 'object' && !Array.isArray(value);
const identifier = value => typeof value === 'string' && /^[A-Za-z0-9_-]+$/.test(value);
const positive = value => Number.isSafeInteger(value) && value > 0;
const nonempty = value => typeof value === 'string' && value.trim().length > 0;

class InvalidWorkflow extends Error {}

function requireValid(condition, message) {
  if (!condition) throw new InvalidWorkflow(message);
}

function checkKeys(obj, keys, kind) {
  requireValid(record(obj), 'invalid ' + kind);
  for (const key of Object.keys(obj)) {
    requireValid(keys.includes(key), 'unknown ' + kind + ' field: ' + key);
  }
}

function parse(flow) {
  checkKeys(flow, flowKeys, 'workflow');
  requireValid(!('name' in flow) || nonempty(flow.name), 'invalid name');
  requireValid(!('scope' in flow) || ['task', 'wave', 'run'].includes(flow.scope), 'invalid scope');
  requireValid(!('max_steps' in flow) || positive(flow.max_steps), 'invalid max_steps');
  requireValid(identifier(flow.entry), 'invalid entry');
  requireValid(Array.isArray(flow.steps) && flow.steps.length, 'invalid steps');
  const steps = new Map();
  for (const step of flow.steps) {
    checkKeys(step, stepKeys, 'step');
    const { id } = step;
    requireValid(identifier(id), 'invalid id');
    requireValid(!steps.has(id), 'duplicate: ' + id);
    requireValid(nonempty(step.action), 'invalid action: ' + id);
    requireValid(!('params' in step) || record(step.params), 'invalid params: ' + id);
    requireValid(!('max_attempts' in step) || positive(step.max_attempts), 'invalid max_attempts: ' + id);
    steps.set(id, step);
  }
  requireValid(steps.has(flow.entry), 'missing entry: ' + flow.entry);
  for (const [id, step] of steps) {
    for (const field of ['on_success', 'on_failure']) {
      if (!(field in step)) continue;
      const target = step[field];
      requireValid(identifier(target), 'invalid ' + field + ': ' + id);
      requireValid(steps.has(target), 'missing: ' + id + ' -> ' + target);
    }
  }
  return steps;
}

function distances(graph, start) {
  const depth = new Map([[start, 0]]);
  const queue = [start];
  for (const id of queue) {
    for (const target of graph.get(id) ?? []) {
      if (depth.has(target)) continue;
      depth.set(target, depth.get(id) + 1);
      queue.push(target);
    }
  }
  return depth;
}

function checkCycles(graph, bounded) {
  // Removing capped vertices must destroy every cycle, not just one per component.
  const incoming = new Map();
  for (const id of graph.keys()) {
    if (!bounded.has(id)) incoming.set(id, 0);
  }
  for (const id of incoming.keys()) {
    for (const target of graph.get(id)) {
      if (incoming.has(target)) incoming.set(target, incoming.get(target) + 1);
    }
  }
  const queue = [...incoming.keys()].filter(id => !incoming.get(id));
  for (const id of queue) {
    for (const target of graph.get(id)) {
      if (!incoming.has(target)) continue;
      incoming.set(target, incoming.get(target) - 1);
      if (incoming.get(target) === 0) queue.push(target);
    }
  }
  requireValid(queue.length === incoming.size, 'unbounded cycle');
}

function checkApprovals(flow, steps, graph, humans) {
  const protectedTargets = new Map(humans.map(id => [id, []]));
  function assign(gates, destination, field) {
    requireValid(Array.isArray(gates) && gates.every(identifier)
      && gates.length === new Set(gates).size, 'invalid ' + field);
    for (const gate of gates) {
      requireValid(protectedTargets.has(gate), 'invalid gate: ' + gate);
      protectedTargets.get(gate).push(destination);
    }
  }
  for (const [id, step] of steps) {
    if ('requires_approval' in step) assign(step.requires_approval, id, 'requires_approval: ' + id);
  }
  assign('required_approvals' in flow ? flow.required_approvals : humans, success, 'required_approvals');
  for (const [gate, targets] of protectedTargets) {
    requireValid(targets.length, 'unassigned gate: ' + gate);
    // Keep the rejection edge: reaching a gate is not passing it.
    const withoutApproval = new Map(graph);
    withoutApproval.set(gate, graph.get(gate).slice(1));
    const reachable = distances(withoutApproval, flow.entry);
    for (const target of targets) {
      requireValid(!reachable.has(target), 'approval bypass: ' + gate + ' -> ' + (target ?? 'success'));
    }
  }
}

function analyze(flow) {
  const steps = parse(flow);
  const ids = [...steps.keys()];
  const graph = new Map();
  const reverse = new Map([...ids, success].map(id => [id, []]));
  for (const [id, step] of steps) {
    const targets = [step.on_success ?? success];
    if ('on_failure' in step) targets.push(step.on_failure);
    graph.set(id, targets);
    for (const target of targets) reverse.get(target).push(id);
  }
  const depth = distances(graph, flow.entry);
  const unseen = ids.filter(id => !depth.has(id));
  requireValid(!unseen.length, 'unreachable: ' + unseen.join(','));
  const bounded = ids.filter(id => 'max_attempts' in steps.get(id));
  checkCycles(graph, new Set(bounded));
  const canFinish = distances(reverse, success);
  const trapped = ids.filter(id => !canFinish.has(id));
  requireValid(!trapped.length, 'no success exit: ' + trapped.join(','));
  const budget = flow.max_steps ?? 50;
  requireValid(depth.get(success) <= budget, 'budget cannot reach success');
  const humans = ids.filter(id => steps.get(id).action === 'human');
  checkApprovals(flow, steps, graph, humans);
  return {
    valid: true, errors: [], entry: flow.entry, scope: flow.scope ?? 'task',
    max_steps: budget, stage_count: steps.size, bounded_steps: bounded, human_steps: humans,
  };
}

export function validate(flow) {
  try {
    return analyze(flow);
  } catch (err) {
    if (!(err instanceof InvalidWorkflow)) throw err;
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
    result = validate(parseInput(readFileSync(0)));
  } catch (err) {
    if (!(err instanceof SyntaxError) && err.code !== 'ERR_ENCODING_INVALID_ENCODED_DATA') throw err;
    result = { valid: false, errors: ['invalid JSON'] };
  }
  console.log(JSON.stringify(result));
  process.exitCode = result.valid ? 0 : 1;
}
