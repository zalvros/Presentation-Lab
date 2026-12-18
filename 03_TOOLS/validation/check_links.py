#!/usr/bin/env python3
"""Check relative Markdown links and ICM contract inputs across the workspace.

Wraps .agents/skills/icm-architect/scripts/links.py while automatically skipping
third-party vendor clones, archive, templates, and virtualenv folders.

Usage:
    python 03_TOOLS/validation/check_links.py [ROOT] [--skip FOLDER ...]
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
LINKS_SCRIPT = WORKSPACE_ROOT / ".agents" / "skills" / "icm-architect" / "scripts" / "links.py"
DEFAULT_SKIPS = ["vendor", "05_ARCHIVE", "01_TEMPLATES", ".venv", "__pycache__"]


def main() -> int:
    if not LINKS_SCRIPT.is_file():
        print(f"Error: ICM links.py not found at {LINKS_SCRIPT}", file=sys.stderr)
        return 2

    user_args = sys.argv[1:]
    root = str(WORKSPACE_ROOT)
    extra: list[str] = []
    if user_args and not user_args[0].startswith("-"):
        root = user_args[0]
        extra = user_args[1:]
    else:
        extra = user_args

    cmd = [sys.executable, "-I", str(LINKS_SCRIPT), root]
    for s in DEFAULT_SKIPS:
        cmd.extend(["--skip", s])
    cmd.extend(extra)

    res = subprocess.run(cmd, capture_output=False)
    return res.returncode


if __name__ == "__main__":
    raise SystemExit(main())
