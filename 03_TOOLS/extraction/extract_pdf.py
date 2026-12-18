#!/usr/bin/env python3
"""Extract text and page structure from a PDF file to Markdown without modifying the source.

Usage:
    python 03_TOOLS/extraction/extract_pdf.py <input.pdf> [-o OUTPUT.md]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def extract_pdf(pdf_path: Path) -> str:
    """Extract page-by-page text from PDF using PyMuPDF, falling back to pypdf."""
    if not pdf_path.is_file():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    lines: list[str] = [f"# Extracted PDF: {pdf_path.name}", ""]
    try:
        import pymupdf  # type: ignore

        with pymupdf.open(pdf_path) as doc:
            meta = doc.metadata or {}
            lines += [
                f"- **Pages:** {doc.page_count}",
                f"- **Title:** {meta.get('title') or '(unset)'}",
                f"- **Author:** {meta.get('author') or '(unset)'}",
                "",
            ]
            for idx, page in enumerate(doc, 1):
                lines.append(f"## Page {idx}")
                lines.append("")
                text = (page.get_text("text") or "").strip()
                lines.append(text or "_[no extractable text on page]_")
                lines.append("")
        return "\n".join(lines)
    except ImportError:
        from pypdf import PdfReader

        reader = PdfReader(str(pdf_path))
        lines.append(f"- **Pages:** {len(reader.pages)}")
        lines.append("")
        for idx, page in enumerate(reader.pages, 1):
            lines.append(f"## Page {idx}")
            lines.append("")
            lines.append((page.extract_text() or "").strip() or "_[no extractable text]_")
            lines.append("")
        return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract text from a PDF file into Markdown.")
    parser.add_argument("input_pdf", help="Path to source PDF")
    parser.add_argument("-o", "--output", default=None, help="Output Markdown path")
    args = parser.parse_args()

    try:
        md = extract_pdf(Path(args.input_pdf))
    except Exception as exc:
        print(f"Error extracting PDF: {exc}", file=sys.stderr)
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
