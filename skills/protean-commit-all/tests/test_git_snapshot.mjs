import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { mkdtempSync, readFileSync, readdirSync, rmSync, statSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const script = fileURLToPath(new URL("../scripts/git_snapshot.mjs", import.meta.url));
const cases = JSON.parse(readFileSync(new URL("cases.json", import.meta.url), "utf8"));
const root = mkdtempSync(join(tmpdir(), "protean snapshot "));
const env = Object.fromEntries(Object.entries(process.env).filter(([key]) => !/^GIT_/i.test(key)));
Object.assign(env, {
  GIT_CONFIG_NOSYSTEM: "1", GIT_CONFIG_GLOBAL: process.platform === "win32" ? "NUL" : "/dev/null",
  GIT_AUTHOR_NAME: "Fixture", GIT_AUTHOR_EMAIL: "test@example.invalid",
  GIT_COMMITTER_NAME: "Fixture", GIT_COMMITTER_EMAIL: "test@example.invalid",
  GIT_TERMINAL_PROMPT: "0",
});
const options = { cwd: root, env, encoding: "utf8", timeout: 45000 };
function git(...args) {
  const p = spawnSync("git", args, options);
  assert.equal(p.status, 0, p.stderr);
  return p.stdout.trim();
}

function files() {
  const hash = createHash("sha256");
  for (const path of readdirSync(root, { recursive: true }).sort()) {
    const file = join(root, path);
    const stat = statSync(file, { bigint: true });
    if (stat.isFile()) hash.update(path).update(String(stat.mtimeNs)).update(readFileSync(file));
  }
  return hash.digest("hex");
}

function call(data, error) {
  const before = files();
  const input = typeof data === "string" ? data : JSON.stringify(data);
  const p = spawnSync(process.execPath, [script], { ...options, input });
  assert.equal(files(), before, "unexpected write");
  assert.equal(p.status, error ? 1 : 0, input + ": " + p.stdout + p.stderr);
  const result = JSON.parse(p.stdout);
  if (error) assert.deepEqual(result, { ok: false, error });
  else assert.equal(result.ok, true);
  return result;
}

function state(i) {
  const { state } = call({ op: "snapshot" });
  for (const [key, value] of Object.entries(cases.states[i])) {
    if (key !== "label") assert.deepEqual(state[key], value, key);
  }
  return state;
}

try {
  git("init", "-q", "--template=", "-b", "main");
  git("config", "core.autocrlf", "false");
  for (const fixture of cases.invalid) call(fixture.raw, fixture.error);
  state(0);
  const a = join(root, "-a file");
  writeFileSync(a, "first\n");
  writeFileSync(join(root, "汉字.bin"), Buffer.from([0, 255]));
  git("add", "--", "-a file", "汉字.bin");
  writeFileSync(a, "second\n");
  writeFileSync(join(root, "outside"), "keep");
  const s = state(1);
  const compare = { op: "compare", fingerprint: s.fingerprint };
  call(compare);
  const candidate = { ...compare, op: "validate", paths: s.staged,
    message: 'feat: support "中文" files\n\nKeep binary contents.' };
  call({ ...candidate, paths: ["-a file"] }, "scope_mismatch");
  const { receipt } = call(candidate);
  git("commit", "-qm", candidate.message);
  call({ op: "verify", receipt });
  assert.equal(state(2).head, git("rev-parse", "HEAD"));
  call(compare, "drift");
  git("add", "--", "-a file");
  git("mv", "--", "-a file", "moved");
  git("rm", "-q", "汉字.bin");
  const next = state(3);
  const second = call({ op: "validate", fingerprint: next.fingerprint, paths: next.staged, message: "move" });
  git("commit", "-qm", "move");
  call({ op: "verify", receipt: second.receipt });
  call({ op: "verify", receipt }, "commit_mismatch");
  console.log(cases.invalid.length + " invalid inputs, 4 shared repository states, two commits and drift passed");
} finally {
  rmSync(root, { recursive: true, force: true });
}
