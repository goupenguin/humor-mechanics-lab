#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
One-command synchronization pipeline for Humor Mechanics Lab.
Runs whenever new lectures, user feedback, ablation pairs, or pedagogy improvements are added:
1. Export SQLite tables -> data/exports/*.json & docs/PHASE1_ATLAS.md
2. Compile data/humor_lab.db -> SKILL.md & skill/humor-mechanics/SKILL.md
3. Assemble unified master coursebook -> course/HUMOR-301_COMPLETE_COURSEBOOK.md & workspace root copy
"""

import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

TOOLS_DIR = Path(__file__).resolve().parent
ROOT = TOOLS_DIR.parent


def run_step(script_name: str, *args: str) -> None:
    cmd = [sys.executable, str(TOOLS_DIR / script_name), *args]
    res = subprocess.run(cmd, cwd=ROOT, check=True)
    if res.returncode != 0:
        sys.exit(res.returncode)


def main() -> None:
    run_step("lab_cli.py", "export")
    run_step("compile_skill.py")
    run_step("build_coursebook.py")
    print("[OK] Full project sync complete (DB exports + SKILL.md + Master Coursebooks).")


if __name__ == "__main__":
    main()
