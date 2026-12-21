// Read collection metadata and links as data. Do not load Skill code.
import { lstatSync, readdirSync, readFileSync } from 'node:fs';
import { dirname, join, posix, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const manager = 'skill-manager';
const children = text => new Set(Array.from(text.matchAll(/\x60(protean-[a-z0-9-]+)\x60/g), m => m[1]));
const compare = (a, b) => Buffer.compare(Buffer.from(a), Buffer.from(b));
const decoder = new TextDecoder('utf-8', { fatal: true, ignoreBOM: true });
const gates = ['test', 'review', 'check', 'verify'];
const core = new Map([
  ['protean-genesis', ['work', ...gates]],
  ['protean-work', ['implement', 'loop', ...gates]],
  ['protean-loop', ['implement', ...gates]],
]);
const contractSections = new Map([
  ['execution.md', ['Execution contract and handoffs']],
  ['orchestration.md', [
    'Classify before editing', 'Assign gates once', 'Invoke real Skills',
    'Preserve the route', 'Report evidence once',
  ]],
]);
const prefix = '_protean__skills__';

// Exclude HTML comments and fenced examples from contract declarations.
function* structure(lines) {
  const text = lines.join('\n').replace(/<!--.*?(?:-->|$)/gs, ' ');
  let fence = '';
  for (const line of text.split('\n')) {
    const marker = /^ {0,3}(\x60{3,}|~{3,})/.exec(line);
    if (fence) {
      if (marker && marker[1].startsWith(fence) && !line.slice(marker[0].length).trim()) fence = '';
    } else if (marker) fence = marker[1];
    else if (!/^(    |\t)/.test(line)) yield line;
  }
}

function hasLink(lines, expected) {
  for (const line of lines) {
    const prose = line.replace(/\x60+[^\x60]*\x60+/g, ' ');
    for (const match of prose.matchAll(/(?<![!\\])\[[^\[\]]+\]\(([^)]+)\)/g)) {
      if (match[1].split('#')[0] === expected) return true;
    }
  }
  return false;
}

function header(lines, report) {
  const end = lines.indexOf('---', 1);
  if (lines[0] !== '---' || end < 0) return report('invalid-header');
  const fields = new Map();
  const unsupported = () => report('unsupported-yaml', '', 'unverified');
  let nested = false;
  for (const line of lines.slice(1, end)) {
    if (!line.trim() || line.trimStart().startsWith('#')) continue;
    let key = 'metadata', value = '';
    if (line === 'metadata:') nested = true;
    else {
      const match = /^(name|description|  type): +(.*)$/.exec(line);
      if (!match || (match[1] === '  type' && !nested)) return unsupported();
      key = match[1].trim();
      value = match[2].trim();
      nested = key === 'type';
      if (value.startsWith('"')) {
        try {
          value = JSON.parse(value);
          if (!value.isWellFormed()) return unsupported();
        } catch {
          return unsupported();
        }
      } else if (value && (!/^[a-zA-Z][a-zA-Z0-9 .,;_()/+-]*$/.test(value) ||
          /^(null|true|false|yes|no|on|off)$/i.test(value))) return unsupported();
    }
    if (fields.has(key)) return report('duplicate-field', key);
    fields.set(key, value);
  }
  return fields;
}

function checkCycles(graph, locations, add) {
  const active = new Set(), visited = new Set();
  for (const start of [...graph.keys()].sort(compare)) {
    const stack = [[start, false]];
    while (stack.length) {
      const [k, leaving] = stack.pop();
      if (leaving) active.delete(k);
      else if (active.has(k)) add(locations.get(k) + '/SKILL.md', 'cycle', k);
      else if (!visited.has(k)) {
        visited.add(k);
        active.add(k);
        stack.push([k, true]);
        for (const dep of [...(graph.get(k) ?? [])].sort(compare)) stack.push([dep, false]);
      }
    }
  }
}

function inspectRoot(base) {
  const chain = [];
  for (let p = base; p !== dirname(p); p = dirname(p)) chain.push(p);
  try {
    for (const p of chain.reverse()) {
      const info = lstatSync(p);
      if (info.isSymbolicLink()) return 'unsafe-path';
      if (!info.isDirectory()) return 'missing-skills';
    }
  } catch (err) {
    return err.code === 'ENOENT' ? 'missing-skills' : 'unreadable';
  }
}

export function validate(root, packages = false) {
  const base = packages ? resolve(root) : resolve(root, 'skills');
  const shared = packages ? 'references/shared/' : '_shared/references/';
  const orchestration = (packages ? '' : '../') + shared + 'orchestration.md';
  const contracts = new Map([...contractSections].map(([file, sections]) => [shared + file, sections]));
  const logicalName = folder => packages && folder.startsWith(prefix) ? folder.slice(prefix.length) : folder;
  const findings = [];
  const summary = { skills: 0, atomic: 0, orchestrators: 0, managers: 0, errors: 0, warnings: 0, unverified: 0 };
  function add(path, code, detail = '', level = 'error') {
    findings.push({ path, code, detail, level });
    summary[{ error: 'errors', warning: 'warnings', unverified: 'unverified' }[level]]++;
  }
  const files = new Set(), folders = new Set(), docs = new Map(), referenced = new Set();
  function walk(rel) {
    let entries;
    try {
      entries = readdirSync(join(base, rel)).sort(compare);
    } catch {
      add(rel || '.', 'unreadable');
      return;
    }
    if (!entries.length && rel.includes('/')) add(rel, 'empty-directory', '', 'warning');
    const seen = new Set();
    for (const name of entries) {
      const key = rel ? rel + '/' + name : name;
      const path = join(base, key);
      if (seen.has(name.toLowerCase())) add(key, 'name-collision');
      seen.add(name.toLowerCase());
      try {
        const info = lstatSync(path);
        if (info.isSymbolicLink()) add(key, 'unsafe-path');
        else if (info.isDirectory()) {
          if (packages && key === '_shared') {
            add(key, 'unexpected-shared');
            continue;
          }
          if (!rel && name !== '_shared') folders.add(name);
          walk(key);
        } else if (info.isFile()) {
          if (packages && name === 'SKILL.md' && (!rel || rel.includes('/'))) add(key, 'unexpected-entrypoint');
          files.add(key);
          if (key.endsWith('.md')) {
            const lines = decoder.decode(readFileSync(path)).split(/\r\n?|\n/);
            if (lines.at(-1) === '') lines.pop();
            docs.set(key, lines);
          }
        } else add(key, 'unsafe-path');
      } catch (err) {
        add(key, err.code === 'ERR_ENCODING_INVALID_ENCODED_DATA' ? 'invalid-utf8' : 'unreadable');
      }
    }
  }
  const issue = inspectRoot(base);
  if (issue) add('.', packages && issue === 'missing-skills' ? 'missing-packages' : issue);
  else {
    walk('');
    if (packages && !folders.size) add('.', 'missing-packages');
    if (!packages && !folders.has(manager)) add(manager, 'missing-manager');
  }

  const graph = new Map(), locations = new Map(), names = new Set();
  for (const folder of folders) {
    const name = logicalName(folder);
    const path = folder + '/SKILL.md';
    if (name !== manager && (name.length > 64 || !/^protean-[a-z0-9]+(-[a-z0-9]+)*$/.test(name))) {
      add(path, 'invalid-name');
    }
    if (!files.has(path)) {
      add(path, 'missing-skill');
      continue;
    }
    summary.skills++;
    if (!docs.has(path)) continue;
    const lines = docs.get(path);
    const fields = header(lines, (...args) => add(path, ...args));
    if (!fields) continue;
    const declared = fields.get('name') ?? '';
    if (declared !== name) add(path, 'name-mismatch');
    if (names.has(declared)) add(path, 'name-collision');
    names.add(declared);
    const desc = fields.get('description') ?? '';
    if (!desc.trim() || [...desc].length > 1024) add(path, 'invalid-description');
    if (name === manager) {
      summary.managers++;
      continue;
    }
    const type = fields.get('type');
    if (!['atomic', 'orchestrator'].includes(type)) {
      add(path, 'invalid-type');
      continue;
    }
    if (core.has(name) && type !== 'orchestrator') add(path, 'invalid-type', 'expected orchestrator');
    summary[type === 'atomic' ? 'atomic' : 'orchestrators']++;
    if (lines.length > (type === 'atomic' ? 60 : 100)) add(path, 'length', '', 'warning');
    for (const section of ['Inputs', 'Scope', 'Workflow', 'Outputs']) {
      if (!lines.includes('## ' + section)) add(path, 'missing-section', section);
    }
    const body = lines.slice(lines.indexOf('---', 1) + 1);
    const deps = children(body.join('\n'));
    locations.set(name, folder);
    graph.set(name, deps);
    if (type === 'atomic' && deps.size) add(path, 'atomic-child');
    if (type === 'orchestrator') {
      const visible = [...structure(body)];
      if (!hasLink(visible, orchestration)) add(path, 'missing-orchestration-link', orchestration);
      const declaredChildren = children(visible.join('\n'));
      if (!declaredChildren.size) add(path, 'no-children');
      for (const child of core.get(name) ?? []) {
        if (!declaredChildren.has('protean-' + child)) add(path, 'missing-core-child', 'protean-' + child);
      }
    }
    for (const dep of deps) if (!packages && !files.has(dep + '/SKILL.md')) add(path, 'missing-child', dep);
  }
  checkCycles(graph, locations, add);

  for (const [path, lines] of docs) {
    const folder = path.split('/')[0];
    const source = packages ? path.slice(folder.length + 1) : path;
    const scope = packages ? folder + '/' : '';
    const isManager = logicalName(folder) === manager;
    const sections = contracts.get(source);
    if (sections) {
      const headings = new Set(structure(lines));
      for (const section of sections) {
        if (!headings.has('## ' + section)) add(path, 'missing-section', section);
      }
    }
    for (const line of lines) {
      if (!isManager && !path.includes('/assets/')) {
        if (/\{\{[^}]+\}\}|\b(?:TODO|FIXME|TBD)\b/.test(line)) add(path, 'placeholder');
        if (/(?:^\s*(?:[-*] |\d+\. )?(?:(?:always|automatically) )?(?:call|invoke|use|run|dispatch) |(?:->|\u2192)\s*|^\|[^|]*\|\s*)\x60?skill-manager\b/i.test(line)) {
          add(path, 'manager-call');
        }
      }
      // A partial example earlier on the line must not swallow the next link.
      for (const tail of line.split('](').slice(1)) {
        const end = tail.indexOf(')');
        if (end < 0) continue;
        const link = tail.slice(0, end).split('#')[0];
        if (!link || /^(?:https?:\/\/|mailto:)/.test(link)) continue;
        const target = posix.join(posix.dirname(source), link).replace(/\/$/, '');
        if (link.includes('\\') || link.includes(':') || link.startsWith('/') ||
            target.startsWith('../') || target === '..') {
          add(path, packages ? 'outside-package' : 'outside-skills', link);
        } else if (!files.has(scope + target)) add(path, 'broken-link', link);
        else referenced.add(scope + target);
      }
    }
  }
  for (const path of files) {
    if (path.includes('/') && !path.endsWith('/SKILL.md') && !referenced.has(path)) {
      add(path, 'unused-file', '', 'warning');
    }
  }
  if (graph.has('protean-loop')) {
    const path = locations.get('protean-loop') + '/references/workflow.md';
    const mapped = new Set(), actions = new Set();
    for (const line of docs.get(path) ?? []) {
      if (!line.startsWith('| \x60')) continue;
      const cols = line.split('|');
      if (cols.length < 3) {
        add(path, 'action-mismatch');
        continue;
      }
      const keys = Array.from(cols[1].matchAll(/\x60([a-z0-9-]+)\x60/g), m => m[1]);
      const deps = children(cols[2]);
      const expected = new Set(keys.filter(k => k !== 'human').map(k => 'protean-' + (k === 'repair' ? 'implement' : k)));
      if (expected.size !== deps.size || [...expected].some(k => !deps.has(k)) ||
          keys.some(k => actions.has(k)) || new Set(keys).size !== keys.length) {
        add(path, 'action-mismatch', cols[1].trim());
      }
      for (const key of keys) actions.add(key);
      for (const dep of deps) mapped.add(dep);
    }
    const declared = graph.get('protean-loop');
    if (mapped.size !== declared.size || [...mapped].some(k => !declared.has(k))) add(path, 'action-mismatch');
  }
  findings.sort((a, b) => compare(a.path, b.path) || compare(a.code, b.code) || compare(a.detail, b.detail));
  return { valid: !summary.errors && !summary.unverified, summary, findings };
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const args = process.argv.slice(2);
  const packages = args[0] === '--packages';
  if (packages ? args.length !== 2 || !args[1] : args.length > 1 || args[0]?.startsWith('--')) {
    console.error('usage: validate.mjs [repository | --packages DIR]');
    process.exitCode = 1;
  } else {
    const root = args[packages ? 1 : 0] ?? resolve(dirname(fileURLToPath(import.meta.url)), '../..');
    const report = validate(root, packages);
    console.log(JSON.stringify(report));
    process.exitCode = report.valid ? 0 : 1;
  }
}
