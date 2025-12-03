#!/usr/bin/env python3
"""Run `Multiple-newspaper-description-summarizer/main.py` then `ollama_models.py`.

Usage:
  python3 run_all.py        # runs both scripts in order
  python3 run_all.py --dry-run  # print commands without executing
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


def main(dry_run: bool) -> None:
    root = Path(__file__).resolve().parent
    main_script = root / "Multiple-newspaper-description-summarizer" / "main.py"
    ollama_script = root / "ollama_models.py"

    if not main_script.exists():
        print(f"ERROR: {main_script} not found")
        sys.exit(1)
    if not ollama_script.exists():
        print(f"ERROR: {ollama_script} not found")
        sys.exit(1)

    commands = [
        [sys.executable, str(main_script)],
        [sys.executable, str(ollama_script)],
    ]

    for cmd in commands:
        print("Running:", " ".join(cmd))
        if dry_run:
            continue
        try:
            proc = subprocess.run(cmd)
        except Exception as exc:  # pragma: no cover - runtime error handling
            print("Failed to start command:", exc)
            sys.exit(1)
        if proc.returncode != 0:
            print(f"Command exited with return code {proc.returncode}. Stopping.")
            sys.exit(proc.returncode)

    print("All scripts finished successfully.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run main then ollama_models in order")
    parser.add_argument("--dry-run", action="store_true", help="Print commands without executing them")
    args = parser.parse_args()
    main(args.dry_run)
