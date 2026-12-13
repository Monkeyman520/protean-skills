// Run with node tests/test_schedule.mjs.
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
