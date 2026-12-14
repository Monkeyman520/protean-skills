// Run with node tests/test_validate.mjs; actions remain inert.
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { validate } from '../scripts/validate.mjs';

const cases = JSON.parse(readFileSync(new URL('cases.json', import.meta.url), 'utf8'));
for (const { name, input, expect } of cases) {
  const result = validate(input);
  for (const [key, expected] of Object.entries(expect)) {
    assert.deepEqual(result[key], expected, name + ': ' + key);
  }
}

const steps = Array.from({ length: 1500 }, (_, i) => ({
  id: String(i), action: 'inspect', on_success: String(i + 1),
}));
delete steps.at(-1).on_success;
const flow = { entry: '0', steps, max_steps: steps.length };
assert.equal(validate(flow).valid, true);
steps.at(-1).on_failure = '0';
assert.deepEqual(validate(flow).errors, ['unbounded cycle']);
console.log(cases.length + ' shared cases plus long-chain checks passed');

const cliCases = JSON.parse(readFileSync(new URL('cli-cases.json', import.meta.url), 'utf8'));
for (const { name, raw, hex, valid } of cliCases) {
  const script = fileURLToPath(new URL('../scripts/validate.mjs', import.meta.url));
  const result = spawnSync(process.execPath, [script], {
    input: hex ? Buffer.from(hex, 'hex') : raw, timeout: 10000,
  });
  assert.equal(result.status, valid ? 0 : 1, name);
  const data = JSON.parse(result.stdout);
  assert.equal(data.valid, valid, name);
  if (!valid) assert.deepEqual(data.errors, ['invalid JSON'], name);
}
console.log(cliCases.length + ' raw CLI cases passed');
