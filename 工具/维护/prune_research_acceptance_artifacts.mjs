#!/usr/bin/env node
import { spawnSync } from "node:child_process";

const REPO = "dsle01250-max/bazi";
const BRANCH = "chatgpt/astrology-lineage";
const PREFIX = "research-acceptance-";
const CONFIRM = "DELETE_OLD_RESEARCH_ACCEPTANCE_ARTIFACTS";
const args = process.argv.slice(2);

function option(name, fallback) {
  const i = args.indexOf(name);
  return i >= 0 ? args[i + 1] : fallback;
}
function has(name) {
  return args.includes(name);
}
function runGh(argv, maxBuffer = 64 * 1024 * 1024) {
  const r = spawnSync("gh", argv, { encoding: "utf8", maxBuffer });
  if (r.error) throw r.error;
  if (r.status !== 0) {
    throw new Error("gh " + argv.join(" ") + " failed: " + (r.stderr || r.stdout).slice(-4000));
  }
  return r.stdout;
}
function listArtifacts() {
  const raw = runGh([
    "api", "--paginate", "--slurp",
    "repos/" + REPO + "/actions/artifacts?per_page=100"
  ]);
  const pages = JSON.parse(raw);
  const all = (Array.isArray(pages) ? pages : [pages]).flatMap(p => p.artifacts || []);
  return all.filter(a =>
    !a.expired &&
    typeof a.name === "string" &&
    a.name.startsWith(PREFIX) &&
    a.workflow_run?.head_branch === BRANCH
  );
}
function bytes(n) {
  return (n / 1024 / 1024).toFixed(2) + " MiB";
}

if (has("--help")) {
  console.log("Dry-run by default. Options: --keep-latest N --delete --confirm " + CONFIRM);
  process.exit(0);
}

const keepLatest = Number(option("--keep-latest", "2"));
if (!Number.isInteger(keepLatest) || keepLatest < 1 || keepLatest > 100) {
  throw new Error("--keep-latest must be an integer from 1 to 100");
}

const artifacts = listArtifacts().sort((a, b) =>
  b.created_at.localeCompare(a.created_at) || b.id - a.id
);
const keep = artifacts.slice(0, keepLatest);
const candidates = artifacts.slice(keepLatest).sort((a, b) =>
  a.created_at.localeCompare(b.created_at) || a.id - b.id
);
const candidateBytes = candidates.reduce((s, a) => s + (a.size_in_bytes || 0), 0);

console.log("Repository: " + REPO);
console.log("Branch filter: " + BRANCH);
console.log("Artifact prefix: " + PREFIX);
console.log("Active matching artifacts: " + artifacts.length);
console.log("Keep latest: " + keep.length);
console.log("Deletion candidates: " + candidates.length);
console.log("Candidate bytes: " + candidateBytes + " (" + bytes(candidateBytes) + ")");
console.log("\nKEEP:");
for (const a of keep) {
  console.log([a.id, a.created_at, bytes(a.size_in_bytes || 0), a.name].join("\t"));
}
console.log("\nOLDEST DELETION CANDIDATES (first 20):");
for (const a of candidates.slice(0, 20)) {
  console.log([a.id, a.created_at, bytes(a.size_in_bytes || 0), a.name].join("\t"));
}
if (candidates.length > 20) console.log("... " + (candidates.length - 20) + " more candidates not printed");

if (!has("--delete")) {
  console.log("\nDRY-RUN ONLY. No artifacts were deleted.");
  process.exit(0);
}
if (option("--confirm", "") !== CONFIRM) {
  throw new Error("Deletion refused. Supply --confirm " + CONFIRM);
}

let deleted = 0;
let deletedBytes = 0;
for (const a of candidates) {
  runGh(["api", "--method", "DELETE", "repos/" + REPO + "/actions/artifacts/" + a.id], 1024 * 1024);
  deleted++;
  deletedBytes += a.size_in_bytes || 0;
  if (deleted % 100 === 0 || deleted === candidates.length) {
    console.log("Deleted " + deleted + "/" + candidates.length);
  }
}

const remaining = listArtifacts().length;
console.log("\nDELETE COMPLETE");
console.log("Deleted artifacts: " + deleted);
console.log("Deleted bytes: " + deletedBytes + " (" + bytes(deletedBytes) + ")");
console.log("Matching active artifacts remaining: " + remaining);
console.log("No Git commits, branches, research files, workflow runs, or non-matching artifacts were modified.");
