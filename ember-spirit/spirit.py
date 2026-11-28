#!/usr/bin/env python3
"""ember-spirit loader: print the `always` orientation plus one decision slice.

    python3 spirit.py --list
    python3 spirit.py mid-task-steer-arrives
    python3 spirit.py --verify      # check files against VERIFY-REPORT.json
"""
import hashlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
SLICES = ROOT / "slices"
BUDGET = 16000  # bytes for always + one slice


def read(path):
    return path.read_bytes().decode("utf-8").replace("\r\n", "\n")


def names():
    found = sorted(p.stem for p in SLICES.glob("*.md"))
    return [n for n in found if n == "always"] + [n for n in found if n != "always"]


def title(name):
    for line in read(SLICES / f"{name}.md").split("\n"):
        if line.startswith("## "):
            return line[3:].split(" — ", 1)[-1]
    return ""


def out(text):
    sys.stdout.buffer.write(text.encode("utf-8"))


def verify():
    report = json.loads(read(ROOT / "VERIFY-REPORT.json"))
    bad = []
    for rel, want in sorted(report["sha256"].items()):
        path = ROOT / rel
        got = hashlib.sha256(read(path).encode("utf-8")).hexdigest() if path.exists() else "missing"
        if got != want:
            bad.append(rel)
    out(json.dumps({"files_checked": len(report["sha256"]), "mismatched": bad,
                    "quotes_verified_at_build": report["quotes_verified"],
                    "quotes_failed_at_build": report["quotes_failed"]}, indent=2) + "\n")
    return 1 if bad else 0


def main(argv):
    if len(argv) != 1 or argv[0] in ("-h", "--help"):
        out(__doc__.strip() + "\n")
        return 0 if argv else 2
    arg = argv[0]
    if arg == "--list":
        for n in names():
            out(f"{n:44} {title(n)}\n")
        return 0
    if arg == "--verify":
        return verify()
    if arg not in names():
        sys.stderr.write(f"unknown slice {arg!r}; try --list\n")
        return 2
    text = read(SLICES / "always.md")
    if arg != "always":
        text += "\n" + read(SLICES / f"{arg}.md")
    if len(text.encode("utf-8")) > BUDGET:
        sys.stderr.write(f"always + {arg} exceeds the {BUDGET}-byte budget\n")
        return 1
    out(text if text.endswith("\n") else text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
