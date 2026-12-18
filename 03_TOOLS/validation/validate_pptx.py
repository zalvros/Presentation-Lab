#!/usr/bin/env python3
"""Validate PPTX OOXML integrity (via Anthropic office/validate.py) and slide editability.

Usage:
    python 03_TOOLS/validation/validate_pptx.py <deck.pptx> [--original <template.pptx>] [-v]
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
OFFICE_VALIDATE = WORKSPACE_ROOT / ".agents" / "skills" / "pptx" / "scripts" / "office" / "validate.py"


def audit_editability(pptx_path: Path) -> tuple[bool, list[str]]:
    """Verify slides contain native editable objects rather than flattened full-slide screenshots."""
    prs = Presentation(str(pptx_path))
    slide_area = float(prs.slide_width * prs.slide_height)
    warnings: list[str] = []
    critical: list[str] = []

    if len(prs.slides) == 0:
        critical.append("Deck has 0 slides.")
        return False, critical

    for idx, slide in enumerate(prs.slides, 1):
        text_shapes = 0
        charts = 0
        tables = 0
        large_pics = 0
        for shape in slide.shapes:
            if shape.has_text_frame and shape.text_frame.text.strip():
                text_shapes += 1
            if getattr(shape, "has_chart", False):
                charts += 1
            if getattr(shape, "has_table", False):
                tables += 1
            if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
                area_ratio = float(shape.width * shape.height) / max(slide_area, 1.0)
                if area_ratio > 0.85:
                    large_pics += 1
        has_notes = slide.has_notes_slide and bool(slide.notes_slide.notes_text_frame.text.strip())
        if large_pics > 0 and text_shapes == 0:
            critical.append(
                f"Slide {idx}: appears flattened into a full-slide image (0 editable text boxes)."
            )
        if not has_notes:
            warnings.append(f"Slide {idx}: missing speaker notes.")

    summary = [
        f"Slides={len(prs.slides)}, Dimensions={prs.slide_width.inches:.2f}\"x{prs.slide_height.inches:.2f}\""
    ]
    return len(critical) == 0, summary + critical + warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate PPTX OOXML integrity and editability.")
    parser.add_argument("deck", help="Path to .pptx deck")
    parser.add_argument("--original", default=None, help="Optional template .pptx/.potx for baseline")
    parser.add_argument("-v", "--verbose", action="store_true", help="Verbose XML output")
    args = parser.parse_args()

    deck_path = Path(args.deck).resolve()
    if not deck_path.is_file():
        print(f"Error: deck not found: {deck_path}", file=sys.stderr)
        return 2
    if not OFFICE_VALIDATE.is_file():
        print(f"Error: Anthropic validate.py missing at {OFFICE_VALIDATE}", file=sys.stderr)
        return 2

    cmd = [sys.executable, str(OFFICE_VALIDATE), str(deck_path)]
    if args.original:
        cmd.extend(["--original", str(Path(args.original).resolve())])
    if args.verbose:
        cmd.append("-v")

    res = subprocess.run(cmd)
    if res.returncode != 0:
        return res.returncode

    editable_ok, messages = audit_editability(deck_path)
    for msg in messages:
        print(f"[editability] {msg}")
    return 0 if editable_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
