#!/usr/bin/env python3
"""Validate claim and source references across claim_ledger.md, storyboard.md, and extracted slide text.

Usage:
    python 03_TOOLS/validation/validate_citations.py <project_dir> [--check-slides]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

CLM_RE = re.compile(r"\b(CLM-\d{2,})\b")
SRC_RE = re.compile(r"\b(SRC-\d{2,})\b")


def parse_defined_ids(ledger_text: str, inventory_text: str) -> tuple[set[str], set[str]]:
    claims = set(CLM_RE.findall(ledger_text))
    sources = set(SRC_RE.findall(inventory_text)) | set(SRC_RE.findall(ledger_text))
    return claims, sources


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify claim and source citation traceability in a project.")
    parser.add_argument("project_dir", help="Path to 04_PROJECTS/<slug>")
    parser.add_argument("--check-slides", action="store_true", help="Also verify Stage 07 slide_text.md")
    args = parser.parse_args()

    proj = Path(args.project_dir).resolve()
    inv_path = proj / "01_SOURCE_INGESTION" / "output" / "source_inventory.md"
    ledger_path = proj / "02_RESEARCH" / "output" / "claim_ledger.md"
    storyboard_path = proj / "04_STORYBOARD" / "output" / "storyboard.md"

    if not ledger_path.is_file():
        print(f"Error: claim_ledger.md missing: {ledger_path}", file=sys.stderr)
        return 2

    inv_text = inv_path.read_text(encoding="utf-8-sig") if inv_path.is_file() else ""
    ledger_text = ledger_path.read_text(encoding="utf-8-sig")
    defined_claims, defined_sources = parse_defined_ids(ledger_text, inv_text)

    errors: list[str] = []
    warnings: list[str] = []

    targets = [("storyboard.md", storyboard_path)]
    if args.check_slides:
        p11 = proj / "08_QUALITY_ASSURANCE" / "output" / "slide_text.md"
        p10 = proj / "07_QUALITY_ASSURANCE" / "output" / "slide_text.md"
        slide_text_path = p11 if (p11.is_file() or (proj / "05_CREATIVE_DIRECTION").is_dir()) else p10
        targets.append(("slide_text.md", slide_text_path))

    for label, path in targets:
        if not path.is_file():
            errors.append(f"Missing target file for citation validation: {path}")
            continue
        content = path.read_text(encoding="utf-8-sig")
        if "[UNVERIFIED / GAP]" in content:
            errors.append(f"{label} still contains unresolved [UNVERIFIED / GAP] marker")
        used_clm = set(CLM_RE.findall(content))
        used_src = set(SRC_RE.findall(content))
        unknown_clm = sorted(used_clm - defined_claims)
        unknown_src = sorted(used_src - defined_sources)
        if unknown_clm:
            errors.append(f"{label} references undefined Claim ID(s): {', '.join(unknown_clm)}")
        if unknown_src:
            errors.append(f"{label} references undefined Source ID(s): {', '.join(unknown_src)}")
        if not used_clm and not used_src:
            warnings.append(f"{label} contains zero CLM-XX or SRC-XX citations")

    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")

    print(
        f"Citation check: {len(defined_claims)} claim(s), {len(defined_sources)} source(s) defined; "
        f"{len(errors)} error(s), {len(warnings)} warning(s)"
    )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
