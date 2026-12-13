// Run with node tests/test_validate.mjs; actions remain inert.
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
