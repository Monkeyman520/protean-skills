import assert from 'node:assert/strict';
import { mkdirSync, mkdtempSync, readFileSync, realpathSync, rmSync, symlinkSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { validate } from '../validate.mjs';

const cases = JSON.parse(readFileSync(new URL('cases.json', import.meta.url), 'utf8'));
let count = 0;
for (const test of cases) {
  const root = realpathSync.native(mkdtempSync(join(tmpdir(), 'collection-')));
  const skills = join(root, test.packages ? 'packages' : 'skills');
  try {
    mkdirSync(skills);
    for (const [name, body] of Object.entries(test.files)) {
      const file = join(skills, name);
      mkdirSync(dirname(file), { recursive: true });
      if (body !== null) writeFileSync(file, body);
    }
    if (test.bytes) writeFileSync(join(skills, 'protean-alpha/SKILL.md'), Buffer.from([255]));
    if (test.link) symlinkSync(root, join(skills, test.link), 'junction');
    const report = test.packages ? validate(skills, true) : validate(root);
    if (test.details) {
      assert.deepEqual(report.findings.map(f => f.detail).sort(), [...test.details].sort(), test.name);
    }
    assert.deepEqual(new Set(report.findings.map(f => f.code)), new Set(test.codes), test.name);
    assert.equal(report.valid, test.codes.every(code =>
      ['unused-file', 'length', 'empty-directory'].includes(code)), test.name);
    count++;
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
}
console.log(count + ' fixture checks passed');
