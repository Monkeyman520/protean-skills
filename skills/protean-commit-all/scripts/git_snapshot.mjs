// Read-only counterpart of git_snapshot.py. No shell, status refresh, or worktree filters.
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { existsSync, lstatSync, readFileSync, realpathSync } from "node:fs";
import { join } from "node:path";
import { pathToFileURL } from "node:url";

class Refusal extends Error {}
function requireState(ok, reason = "invalid_input") {
  if (!ok) throw new Refusal(reason);
}

const decoder = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true });
const order = (a, b) => Buffer.compare(Buffer.from(a), Buffer.from(b));
const same = (a, b) => a.length === b.length && a.every((v, i) => v === b[i]);

function git(args, optional = false) {
  const result = spawnSync("git", [
    "--no-optional-locks", "--no-replace-objects", "--no-lazy-fetch",
    "-c", "core.fsmonitor=false", "-c", "core.untrackedCache=false", ...args,
  ], {
    env: { ...process.env, GIT_TERMINAL_PROMPT: "0" },
    stdio: ["ignore", "pipe", "pipe"], timeout: 30000, windowsHide: true,
    maxBuffer: 64 * 1024 * 1024,
  });
  if (result.error) throw result.error;
  if (optional && result.status === 1) return null;
  requireState(result.status === 0, "git_error");
  return decoder.decode(result.stdout);
}

function records(...args) {
  const data = git(args);
  requireState(!data || data.endsWith("\0"), "unsupported_state");
  return data.split("\0").slice(0, -1);
}

function digest(fields) {
  const hash = createHash("sha256");
  for (const field of fields) hash.update(field).update("\0");
  return hash.digest("hex");
}

function fingerprint(entries) {
  return digest([...entries.keys()].sort(order).flatMap(p => [p, entries.get(p)]));
}

function legal(path) {
  return typeof path === "string" && path && !/[\0\\]|^[a-zA-Z]:/.test(path) &&
    path.isWellFormed() && path.split("/").every(part =>
      part && part !== "." && part !== ".." && part.toLowerCase() !== ".git");
}

function diskEntry(name, algo, trackedMode) {
  try {
    let parent = ".";
    for (const part of name.split("/").slice(0, -1)) {
      parent = join(parent, part);
      requireState(!lstatSync(parent).isSymbolicLink(), "unsupported_path");
    }
    const info = lstatSync(name);
    requireState(info.isFile(), "unsupported_path");
    requireState(info.size <= 64 * 1024 * 1024, "file_too_large");
    const data = readFileSync(name);
    requireState(info.size === data.length, "drift");
    let mode = info.mode & 0o100 ? "100755" : "100644";
    if (process.platform === "win32") mode = trackedMode || "100644";
    const blob = createHash(algo).update("blob " + data.length + "\0").update(data).digest("hex");
    return mode + ":" + blob;
  } catch (error) {
    if (["ENOENT", "ENOTDIR"].includes(error.code)) return null;
    throw error;
  }
}

function identity() {
  const branch = git(["symbolic-ref", "--quiet", "HEAD"], true);
  const head = git(["rev-parse", "--verify", "--quiet", "HEAD"], true);
  return [branch?.replace(/\n+$/, "") ?? null, head?.trim() ?? null];
}

function snapshot() {
  for (const key of ["GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR",
    "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES"]) {
    requireState(process.env[key] === undefined, "repository_override");
  }
  const loc = git(["rev-parse", "--show-toplevel", "--absolute-git-dir", "--show-object-format"])
    .replace(/\n+$/, "").split("\n");
  const [root, directory, algo] = loc;
  requireState(loc.length === 3 && realpathSync.native(root) === realpathSync.native(".") &&
    ["sha1", "sha256"].includes(algo), "wrong_root");
  const [branch, head] = identity();
  requireState(branch || head, "git_error");
  const markers = ["MERGE_HEAD", "REBASE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD",
    "BISECT_START", "rebase-merge", "rebase-apply", "sequencer", "index.lock", "HEAD.lock"];
  const blocked = markers.filter(m => existsSync(join(directory, m)));
  if (!branch) blocked.push("detached");
  const base = new Map(), index = new Map(), work = new Map();
  if (head) {
    for (const row of records("ls-tree", "-r", "-z", head)) {
      const tab = row.indexOf("\t");
      const [mode, kind, oid] = row.slice(0, tab).split(" ");
      const name = row.slice(tab + 1);
      requireState(kind === "blob" && legal(name), "unsupported_tree");
      base.set(name, mode + ":" + oid);
    }
  }
  const untracked = [];
  for (const row of records("ls-files", "-v", "--stage", "-z", "--cached", "--others", "--exclude-standard")) {
    let name;
    if (row.startsWith("? ")) {
      name = row.slice(2);
      untracked.push(name);
    } else {
      const tab = row.indexOf("\t");
      name = row.slice(tab + 1);
      const [flag, mode, oid, stage] = row.slice(0, tab).split(" ");
      requireState(stage === "0", "conflict");
      requireState(flag === "H" && ["100644", "100755"].includes(mode), "unsupported_index");
      index.set(name, mode + ":" + oid);
    }
    requireState(legal(name), "unsupported_path");
    const entry = diskEntry(name, algo, index.get(name)?.slice(0, 6));
    if (entry !== null) work.set(name, entry);
    else requireState(index.has(name), "drift");
  }
  const staged = [...new Set([...base.keys(), ...index.keys()])]
    .filter(p => base.get(p) !== index.get(p)).sort(order);
  const selected = records("diff", "--cached", "--no-ext-diff", "--no-textconv", "--no-renames",
    "--ita-invisible-in-index", "--ignore-submodules=none", "--name-only", "-z", "--");
  requireState(same(staged, selected.sort(order)), "unsupported_index");
  const unstaged = [...index.keys()].filter(p => index.get(p) !== work.get(p)).sort(order);
  const residual = new Set([...unstaged, ...untracked]);
  const partial = staged.filter(p => residual.has(p));
  requireState(same([branch, head], identity()), "drift");
  const repo = digest([root, directory]), tree = fingerprint(index), disk = fingerprint(work);
  const token = digest([repo, branch ?? "", head ?? "", tree, disk, ...blocked]);
  return { repo, branch, head, blocked, index: tree, work: disk, fingerprint: token,
    staged, unstaged, untracked: untracked.sort(order), partial };
}

export function run(request) {
  requireState(request && typeof request === "object" && !Array.isArray(request));
  const { op, paths, message } = request;
  const shapes = { snapshot: [], compare: ["fingerprint"],
    validate: ["fingerprint", "paths", "message"], verify: ["receipt"] };
  requireState(typeof op === "string" && Object.hasOwn(shapes, op) &&
    same(Object.keys(request).sort(), ["op", ...shapes[op]].sort()));
  for (const key of ["fingerprint", "receipt"]) {
    if (Object.hasOwn(request, key)) {
      requireState(typeof request[key] === "string" && /^[0-9a-f]{64}$/.test(request[key]));
    }
  }
  if (op === "validate") {
    requireState(Array.isArray(paths) && paths.length && paths.every(legal) &&
      new Set(paths).size === paths.length);
    requireState(typeof message === "string" && message.isWellFormed() && message.trim() &&
      !/[\0\r]/.test(message) && !message.endsWith("\n"));
  }
  const state = snapshot();
  if (op === "compare") requireState(state.fingerprint === request.fingerprint, "drift");
  if (op === "validate" || op === "verify") requireState(!state.blocked.length, "blocked");
  if (op === "validate") {
    requireState(state.fingerprint === request.fingerprint, "drift");
    requireState(same([...paths].sort(order), state.staged), "scope_mismatch");
    return { ok: true, receipt: digest([state.fingerprint, message]), state };
  }
  if (op === "verify") {
    requireState(state.head && !state.staged.length, "commit_mismatch");
    const raw = git(["cat-file", "commit", state.head]);
    const split = raw.indexOf("\n\n");
    const parents = raw.slice(0, split).split("\n")
      .filter(line => line.startsWith("parent ")).map(line => line.slice(7));
    requireState(split >= 0 && parents.length <= 1, "commit_mismatch");
    const prior = digest([state.repo, state.branch, parents[0] ?? "", state.index, state.work]);
    const body = raw.slice(split + 2).replace(/\n$/, "");
    requireState(digest([prior, body]) === request.receipt, "commit_mismatch");
    requireState(same([state.branch, state.head], identity()), "drift");
  }
  return { ok: true, state };
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  try {
    const raw = decoder.decode(readFileSync(0));
    const request = JSON.parse(raw);
    // The request schema is flat. Count keys before JSON.parse can hide duplicates.
    const tokens = raw.match(/"(?:[^"\\]|\\.)*"\s*:?/g) ?? [];
    requireState(request && tokens.filter(t => t.endsWith(":")).length === Object.keys(request).length);
    console.log(JSON.stringify(run(request)));
  } catch (error) {
    const reason = error instanceof Refusal ? error.message :
      error instanceof SyntaxError || error instanceof TypeError ? "invalid_input" : "io_error";
    console.log(JSON.stringify({ ok: false, error: reason }));
    process.exitCode = 1;
  }
}
