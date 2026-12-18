#!/usr/bin/env python3
"""Instantiate a new presentation project from 04_PROJECTS/_PROJECT_TEMPLATE.

Usage:
    python 03_TOOLS/generation/new_project.py <project-slug> --title "<Title>" [--mode visual_narrative|structured_argument] [--density low_speaker_led|high_reading_first]
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from shared.config import PROJECTS_ROOT
from shared.update_indexes import build_index

TEMPLATE_DIR = PROJECTS_ROOT / "_PROJECT_TEMPLATE"
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{1,63}$")


def substitute_placeholders(target_dir: Path, replacements: dict[str, str]) -> None:
    for md_file in target_dir.rglob("*.md"):
        text = md_file.read_text(encoding="utf-8-sig")
        updated = text
        for old, new in replacements.items():
            updated = updated.replace(old, new)
        if updated != text:
            md_file.write_text(updated, encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a new presentation project from _PROJECT_TEMPLATE.")
    parser.add_argument("slug", help="Lowercase project slug (e.g., q3-board-review)")
    parser.add_argument("--title", required=True, help="Human-readable presentation title")
    parser.add_argument(
        "--mode",
        choices=["visual_narrative", "structured_argument"],
        default="visual_narrative",
        help="Presentation design mode (default: visual_narrative)",
    )
    parser.add_argument(
        "--density",
        choices=["low_speaker_led", "high_reading_first"],
        default="low_speaker_led",
        help="Slide density mode (default: low_speaker_led)",
    )
    parser.add_argument("--description", default="Presentation project initialized from template.", help="Short description")
    args = parser.parse_args()

    if not SLUG_RE.match(args.slug):
        print("Error: slug must match ^[a-z0-9][a-z0-9_-]{1,63}$", file=sys.stderr)
        return 2
    if not TEMPLATE_DIR.is_dir():
        print(f"Error: project template missing at {TEMPLATE_DIR}", file=sys.stderr)
        return 2

    dest = PROJECTS_ROOT / args.slug
    if dest.exists():
        print(f"Error: project already exists at {dest}", file=sys.stderr)
        return 1

    shutil.copytree(TEMPLATE_DIR, dest)
    today = datetime.now().strftime("%Y-%m-%d")
    now_hm = datetime.now().strftime("%Y-%m-%d %H:%M")

    replacements = {
        "{Project Title}": args.title,
        "{project-slug}": args.slug,
        "{visual_narrative}": args.mode,
        "{low_speaker_led}": args.density,
        "{YYYY-MM-DD HH:MM}": now_hm,
        "{YYYY-MM-DD}": today,
        "{One-sentence presentation objective}": args.description,
    }
    substitute_placeholders(dest, replacements)
    build_index(PROJECTS_ROOT)

    print(f"Initialized project '{args.slug}' at {dest}")
    print(f"Next: complete {dest / '00_BRIEF' / 'output' / 'presentation_brief.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
