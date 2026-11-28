#!/usr/bin/env python3
"""Spawn the 3 write-enabled isolated-worktree gpt-6.2-astra experimental lanes (staggered 3s)."""
import os
import subprocess
import time
from pathlib import Path

OUT_DIR = Path("/Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24")

LANES = [
    {
        "slug": "01-exp-metatheory-core-joints",
        "wt": "/tmp/obend-astra-wt-1",
    },
    {
        "slug": "02-exp-vault-incremental-judge-and-epiphany",
        "wt": "/tmp/obend-astra-wt-2",
    },
    {
        "slug": "03-exp-dragonstyle-pancake-and-vault-durability",
        "wt": "/tmp/obend-astra-wt-3",
    },
]

def main() -> None:
    codex_home = subprocess.check_output(
        ["/Users/ember/.cargo/bin/tokeman", "codex", "best"], text=True
    ).strip()
    env = os.environ.copy()
    if codex_home:
        env["CODEX_HOME"] = codex_home

    for idx, lane in enumerate(LANES):
        if idx > 0:
            time.sleep(3.2)
        slug = lane["slug"]
        wt = lane["wt"]
        prompt_path = OUT_DIR / f"{slug}.prompt.md"
        last_msg_path = OUT_DIR / f"{slug}.last.md"
        out_log_path = OUT_DIR / f"{slug}.out.log"
        err_log_path = OUT_DIR / f"{slug}.err.log"
        pid_path = OUT_DIR / f"{slug}.pid"

        stdin_f = open(prompt_path, "rb")
        stdout_f = open(out_log_path, "wb")
        stderr_f = open(err_log_path, "wb")

        cmd = [
            "/opt/homebrew/bin/codex",
            "exec",
            "-m",
            "gpt-6.2-astra",
            "--dangerously-bypass-approvals-and-sandbox",
            "-C",
            wt,
            "-o",
            str(last_msg_path),
            "-",
        ]
        proc = subprocess.Popen(
            cmd,
            stdin=stdin_f,
            stdout=stdout_f,
            stderr=stderr_f,
            env=env,
            start_new_session=True,
            close_fds=True,
        )
        stdin_f.close()
        stdout_f.close()
        stderr_f.close()
        pid_path.write_text(f"{proc.pid}\n", encoding="utf-8")
        print(f"Spawned {slug}: pid={proc.pid} wt={wt} CODEX_HOME={env.get('CODEX_HOME')}")

if __name__ == "__main__":
    main()
