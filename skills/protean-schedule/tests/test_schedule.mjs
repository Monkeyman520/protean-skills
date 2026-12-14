// Run with node tests/test_schedule.mjs.
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { schedule } from '../scripts/schedule.mjs';

const cases = JSON.parse(readFileSync(new URL('cases.json', import.meta.url), 'utf8'));
for (const { name, input, expect } of cases) {
  const result = schedule(input);
  for (const [key, expected] of Object.entries(expect)) {
    assert.deepEqual(result[key], expected, name + ': ' + key);
  }
  if (!result.valid) continue;
  const replay = {
    ...input, operation: 'validate', waves: result.waves,
    source_fingerprint: result.source_fingerprint,
  };
  assert.equal(schedule(replay).valid, true, name + ': replay');
  replay.source = 'revised task definition';
  assert.deepEqual(schedule(replay).errors, ['stale fingerprint'], name + ': drift');
}
console.log(cases.length + ' shared cases passed');

const cliCases = JSON.parse(readFileSync(new URL('cli-cases.json', import.meta.url), 'utf8'));
for (const { name, raw, hex, valid } of cliCases) {
  const script = fileURLToPath(new URL('../scripts/schedule.mjs', import.meta.url));
  const result = spawnSync(process.execPath, [script], {
    input: hex ? Buffer.from(hex, 'hex') : raw, timeout: 10000,
  });
  assert.equal(result.status, valid ? 0 : 1, name);
  const data = JSON.parse(result.stdout);
  assert.equal(data.valid, valid, name);
  if (!valid) assert.deepEqual(data.errors, ['invalid JSON'], name);
}
console.log(cliCases.length + ' raw CLI cases passed');
