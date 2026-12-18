#!/usr/bin/env python3
"""Extract readable slide text, tables, chart values, and speaker notes, and scan for placeholders.

Usage:
    python 03_TOOLS/validation/extract_slide_text.py <deck.pptx> [-o OUTPUT.md] [--fail-on-placeholder]
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
SLIDE_TEXT_SCRIPT = WORKSPACE_ROOT / ".agents" / "skills" / "pptx" / "scripts" / "slide_text.py"
PLACEHOLDER_RE = re.compile(r"\b(?:xxx+|lorem|ipsum|todo)\b|\[insert|this\s+(?:page|slide)\s+layout", re.I)


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract PPTX text and scan for leftover placeholders.")
    parser.add_argument("deck", help="Path to .pptx/.potx file")
    parser.add_argument("-o", "--output", default=None, help="Write extracted Markdown to file")
    parser.add_argument("--fail-on-placeholder", action="store_true", help="Exit 1 if placeholder text is detected")
    args = parser.parse_args()

    deck = Path(args.deck).resolve()
    if not deck.is_file():
        print(f"Error: file not found: {deck}", file=sys.stderr)
        return 2

    res = subprocess.run([sys.executable, str(SLIDE_TEXT_SCRIPT), str(deck)], capture_output=True, text=True)
    if res.returncode != 0:
        print(res.stderr or res.stdout, file=sys.stderr)
        return res.returncode

    text = res.stdout
    if args.output:
        out = Path(args.output).resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8", newline="\n")
        print(f"Extracted slide text -> {out}")
    else:
        print(text)

    hits = []
    for lineno, line in enumerate(text.splitlines(), 1):
        if PLACEHOLDER_RE.search(line):
            hits.append(f"line {lineno}: {line.strip()}")

    if hits:
        print(f"Warning: {len(hits)} placeholder match(es) found:", file=sys.stderr)
        for h in hits:
            print(f"  {h}", file=sys.stderr)
        if args.fail_on_placeholder:
            return 1
    else:
        print("Placeholder scan: 0 matches")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
