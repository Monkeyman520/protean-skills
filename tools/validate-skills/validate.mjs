// Read collection metadata and links as data. Do not load Skill code.
import { lstatSync, readdirSync, readFileSync } from 'node:fs';
import { dirname, join, posix, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const manager = 'skill-manager';
const children = text => new Set(Array.from(text.matchAll(/\x60(protean-[a-z0-9-]+)\x60/g), m => m[1]));
const compare = (a, b) => Buffer.compare(Buffer.from(a), Buffer.from(b));
const decoder = new TextDecoder('utf-8', { fatal: true, ignoreBOM: true });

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

function checkCycles(graph, add) {
  const active = new Set(), visited = new Set();
  for (const start of [...graph.keys()].sort(compare)) {
    const stack = [[start, false]];
    while (stack.length) {
      const [k, leaving] = stack.pop();
      if (leaving) active.delete(k);
      else if (active.has(k)) add(k + '/SKILL.md', 'cycle', k);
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

export function validate(root) {
  const base = resolve(root, 'skills');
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
          if (!rel && name !== '_shared') folders.add(name);
          walk(key);
        } else if (info.isFile()) {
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
  if (issue) add('.', issue);
  else {
    walk('');
    if (!folders.has(manager)) add(manager, 'missing-manager');
  }

  const graph = new Map(), names = new Set();
  for (const name of folders) {
    const path = name + '/SKILL.md';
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
    summary[type === 'atomic' ? 'atomic' : 'orchestrators']++;
    if (lines.length > (type === 'atomic' ? 60 : 100)) add(path, 'length', '', 'warning');
    for (const section of ['Inputs', 'Scope', 'Workflow', 'Outputs']) {
      if (!lines.includes('## ' + section)) add(path, 'missing-section', section);
    }
    const deps = children(lines.slice(lines.indexOf('---', 1) + 1).join('\n'));
    graph.set(name, deps);
    if (type === 'atomic' && deps.size) add(path, 'atomic-child');
    if (type === 'orchestrator' && !deps.size) add(path, 'no-children');
    for (const dep of deps) if (!files.has(dep + '/SKILL.md')) add(path, 'missing-child', dep);
  }
  checkCycles(graph, add);

  for (const [path, lines] of docs) {
    for (const line of lines) {
      if (!path.startsWith(manager + '/') && !path.includes('/assets/')) {
        if (/\{\{[^}]+\}\}|\b(?:TODO|FIXME|TBD)\b/.test(line)) add(path, 'placeholder');
        if (/(?:^\s*(?:[-*] |\d+\. )?(?:(?:always|automatically) )?(?:call|invoke|use|run|dispatch) |(?:->|\u2192)\s*|^\|[^|]*\|\s*)\x60?skill-manager\b/i.test(line)) {
          add(path, 'manager-call');
        }
      }
      for (const match of line.matchAll(/\]\(([^)]+)\)/g)) {
        const link = match[1].split('#')[0];
        if (!link || /^(?:https?:\/\/|mailto:)/.test(link)) continue;
        const target = posix.normalize(posix.join(posix.dirname(path), link));
        if (link.includes('\\') || link.includes(':') || link.startsWith('/') ||
            target.startsWith('../') || target === '..') add(path, 'outside-skills', link);
        else if (!files.has(target)) add(path, 'broken-link', link);
        else referenced.add(target);
      }
    }
  }
  for (const path of files) {
    if (path.includes('/') && !path.endsWith('/SKILL.md') && !referenced.has(path)) {
      add(path, 'unused-file', '', 'warning');
    }
  }
  if (graph.has('protean-loop')) {
    const path = 'protean-loop/references/workflow.md';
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
  if (process.argv.length > 3) {
    console.error('usage: validate.mjs [repository]');
    process.exitCode = 1;
  } else {
    const report = validate(process.argv[2] ?? resolve(dirname(fileURLToPath(import.meta.url)), '../..'));
    console.log(JSON.stringify(report));
    process.exitCode = report.valid ? 0 : 1;
  }
}
