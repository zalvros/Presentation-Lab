#!/usr/bin/env python3
"""Extract headings, paragraphs, and tables from a DOCX file into Markdown.

Usage:
    python 03_TOOLS/extraction/extract_docx.py <input.docx> [-o OUTPUT.md]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from docx import Document


def extract_docx(docx_path: Path) -> str:
    """Convert DOCX paragraphs and tables cleanly to Markdown."""
    if not docx_path.is_file():
        raise FileNotFoundError(f"DOCX not found: {docx_path}")

    doc = Document(str(docx_path))
    props = doc.core_properties
    lines = [
        f"# Extracted DOCX: {docx_path.name}",
        "",
        f"- **Title:** {props.title or '(unset)'}",
        f"- **Author:** {props.author or '(unset)'}",
        "",
    ]
    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            continue
        style = (para.style.name if para.style else "").lower()
        if style.startswith("heading"):
            digits = "".join(c for c in style if c.isdigit())
            level = min(6, max(2, int(digits) + 1)) if digits else 2
            lines.append(f"{'#' * level} {text}")
        else:
            lines.append(text)
        lines.append("")

    for t_idx, table in enumerate(doc.tables, 1):
        lines.append(f"## Table {t_idx}")
        lines.append("")
        rows = [[" ".join(cell.text.split()).replace("|", "\\|") for cell in row.cells] for row in table.rows]
        if rows:
            lines.append("| " + " | ".join(rows[0]) + " |")
            lines.append("|" + " --- |" * len(rows[0]))
            for row in rows[1:]:
                lines.append("| " + " | ".join(row) + " |")
            lines.append("")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract DOCX paragraphs and tables to Markdown.")
    parser.add_argument("input_docx", help="Path to source DOCX")
    parser.add_argument("-o", "--output", default=None, help="Output Markdown path")
    args = parser.parse_args()

    try:
        md = extract_docx(Path(args.input_docx))
    except Exception as exc:
        print(f"Error extracting DOCX: {exc}", file=sys.stderr)
        return 1

    if args.output:
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(md, encoding="utf-8", newline="\n")
        print(f"Wrote {out}")
    else:
        print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
