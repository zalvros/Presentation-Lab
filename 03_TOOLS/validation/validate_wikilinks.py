#!/usr/bin/env python3
"""Validate YAML frontmatter, relative links, and [[Wikilinks]] in staged Obsidian notes.

Usage:
    python 03_TOOLS/validation/validate_wikilinks.py <notes_dir> [--vault <vault_dir>]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
import yaml

WIKILINK_RE = re.compile(r"!?\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")
MDLINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def parse_yaml_frontmatter(text: str, rel: str) -> list[str]:
    errors = []
    if not text.startswith("---"):
        return [f"{rel}: missing YAML frontmatter"]
    end = text.find("\n---", 3)
    if end == -1:
        return [f"{rel}: unclosed YAML frontmatter"]
    raw_yaml = text[3:end]
    try:
        data = yaml.safe_load(raw_yaml)
        if not isinstance(data, dict):
            errors.append(f"{rel}: YAML frontmatter must parse as a mapping")
        else:
            for req in ("title", "type"):
                if not data.get(req):
                    errors.append(f"{rel}: missing frontmatter key '{req}'")
    except yaml.YAMLError as exc:
        errors.append(f"{rel}: invalid YAML frontmatter ({exc})")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Obsidian staged notes YAML and wikilinks.")
    parser.add_argument("notes_dir", help="Directory containing staged .md notes")
    parser.add_argument("--vault", default=None, help="Optional live vault path to include existing note names")
    args = parser.parse_args()

    notes_dir = Path(args.notes_dir).resolve()
    if not notes_dir.is_dir():
        print(f"Error: notes directory not found: {notes_dir}", file=sys.stderr)
        return 2

    staged_notes = [p for p in sorted(notes_dir.rglob("*.md")) if p.name != ".gitkeep"]
    known_stems = {p.stem.lower() for p in staged_notes}
    if args.vault and Path(args.vault).is_dir():
        known_stems |= {p.stem.lower() for p in Path(args.vault).rglob("*.md")}

    errors: list[str] = []
    warnings: list[str] = []
    wikilink_count = 0

    for note in staged_notes:
        rel = note.relative_to(notes_dir).as_posix()
        text = note.read_text(encoding="utf-8-sig", errors="replace")
        errors.extend(parse_yaml_frontmatter(text, rel))

        for m in WIKILINK_RE.finditer(text):
            target = m.group(1).strip()
            wikilink_count += 1
            if Path(target).stem.lower() not in known_stems:
                warnings.append(f"{rel}: unresolved wikilink [[{target}]] (stub/external note)")

        for m in MDLINK_RE.finditer(text):
            href = m.group(1)
            if re.match(r"^[a-z]+:", href) or href.startswith("#"):
                continue
            target_path = (note.parent / href.split("#")[0]).resolve()
            if not target_path.exists():
                errors.append(f"{rel}: broken relative markdown link ({href})")

    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")

    print(
        f"Obsidian validation: {len(staged_notes)} note(s), {wikilink_count} wikilink(s), "
        f"{len(errors)} error(s), {len(warnings)} warning(s)"
    )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
