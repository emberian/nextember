#!/usr/bin/env node
// ember-spirit loader: print the `always` orientation plus one decision slice.
// Zero dependencies. Runs on macOS/Linux `node` and Windows `node.exe`.
//
//   node spirit.mjs --list
//   node spirit.mjs mid-task-steer-arrives
//   node spirit.mjs --verify      (check files against VERIFY-REPORT.json)
import { createHash } from "node:crypto";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = dirname(fileURLToPath(import.meta.url));
const SLICES = join(ROOT, "slices");
const BUDGET = 16000; // bytes for always + one slice

const read = (path) => readFileSync(path, "utf8").replace(/\r\n/g, "\n");
const slicePath = (name) => join(SLICES, `${name}.md`);

function names() {
  const found = readdirSync(SLICES).filter((f) => f.endsWith(".md")).map((f) => f.slice(0, -3)).sort();
  return [...found.filter((n) => n === "always"), ...found.filter((n) => n !== "always")];
}

function title(name) {
  const line = read(slicePath(name)).split("\n").find((l) => l.startsWith("## "));
  if (!line) return "";
  const parts = line.slice(3).split(" — ");
  return parts[parts.length - 1];
}

function verify() {
  const report = JSON.parse(read(join(ROOT, "VERIFY-REPORT.json")));
  const bad = [];
  const files = Object.keys(report.sha256).sort();
  for (const rel of files) {
    const path = join(ROOT, ...rel.split("/"));
    const got = existsSync(path) ? createHash("sha256").update(read(path), "utf8").digest("hex") : "missing";
    if (got !== report.sha256[rel]) bad.push(rel);
  }
  process.stdout.write(JSON.stringify({
    files_checked: files.length,
    mismatched: bad,
    quotes_verified_at_build: report.quotes_verified,
    quotes_failed_at_build: report.quotes_failed,
  }, null, 2) + "\n");
  return bad.length ? 1 : 0;
}

function main(argv) {
  const usage = "usage: node spirit.mjs --list | --verify | <slice>\n";
  if (argv.length !== 1 || argv[0] === "-h" || argv[0] === "--help") {
    process.stdout.write(usage);
    return argv.length ? 0 : 2;
  }
  const arg = argv[0];
  if (arg === "--list") {
    for (const n of names()) process.stdout.write(`${n.padEnd(44)} ${title(n)}\n`);
    return 0;
  }
  if (arg === "--verify") return verify();
  if (!names().includes(arg)) {
    process.stderr.write(`unknown slice '${arg}'; try --list\n`);
    return 2;
  }
  let text = read(slicePath("always"));
  if (arg !== "always") text += "\n" + read(slicePath(arg));
  if (Buffer.byteLength(text, "utf8") > BUDGET) {
    process.stderr.write(`always + ${arg} exceeds the ${BUDGET}-byte budget\n`);
    return 1;
  }
  process.stdout.write(text.endsWith("\n") ? text : text + "\n");
  return 0;
}

process.exitCode = main(process.argv.slice(2));
