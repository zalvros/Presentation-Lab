#!/usr/bin/env python3
"""Extract slides, tables, charts, speaker notes, and embedded images from PPTX/POTX.

Usage:
    python 03_TOOLS/extraction/extract_pptx.py <input.pptx> [-o OUTPUT.md] [--assets-dir DIR]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE


def _one_line(text: str) -> str:
    return " ".join(str(text).split())


def extract_pptx(pptx_path: Path, assets_dir: Path | None = None) -> str:
    """Extract readable Markdown structure and optional image assets from PPTX."""
    if not pptx_path.is_file():
        raise FileNotFoundError(f"PPTX not found: {pptx_path}")

    prs = Presentation(str(pptx_path))
    lines = [
        f"# Extracted Presentation: {pptx_path.name}",
        "",
        f"- **Slides:** {len(prs.slides)}",
        f"- **Slide Dimensions:** {round(prs.slide_width.inches, 2)}\" x {round(prs.slide_height.inches, 2)}\"",
        "",
    ]

    if assets_dir:
        assets_dir.mkdir(parents=True, exist_ok=True)

    for idx, slide in enumerate(prs.slides, 1):
        lines.append(f"<!-- Slide number: {idx} -->")
        lines.append(f"## Slide {idx}")
        lines.append("")
        img_counter = 0
        shapes = sorted(slide.shapes, key=lambda s: (s.top or 0, s.left or 0))
        for shape in shapes:
            if shape.has_text_frame and shape.text_frame.text.strip():
                txt = shape.text_frame.text.strip().replace("\v", "\n")
                is_title = shape.is_placeholder and shape.placeholder_format.idx == 0
                lines.append(f"### {txt}" if is_title else txt)
                lines.append("")
            if getattr(shape, "has_table", False):
                rows = [[_one_line(c.text).replace("|", "\\|") for c in r.cells] for r in shape.table.rows]
                if rows:
                    lines.append("| " + " | ".join(rows[0]) + " |")
                    lines.append("|" + " --- |" * len(rows[0]))
                    for r in rows[1:]:
                        lines.append("| " + " | ".join(r) + " |")
                    lines.append("")
            if getattr(shape, "has_chart", False):
                chart = shape.chart
                title = chart.chart_title.text_frame.text.strip() if chart.has_title else "Untitled Chart"
                lines.append(f"**Chart:** {_one_line(title)}")
                try:
                    cats = [c.label for c in chart.plots[0].categories]
                    for ser in chart.series:
                        lines.append(f"- `{ser.name}`: {list(ser.values)}")
                    lines.append(f"- Categories: {cats}")
                except Exception as exc:
                    lines.append(f"- [Chart series unreadable: {exc}]")
                lines.append("")
            if shape.shape_type == MSO_SHAPE_TYPE.PICTURE and assets_dir:
                img_counter += 1
                img = shape.image
                out_img = assets_dir / f"{pptx_path.stem}_s{idx}_img{img_counter}.{img.ext}"
                out_img.write_bytes(img.blob)
                lines.append(f"![Extracted image]({out_img.name})")
                lines.append("")

        if slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip():
            lines.append("**Speaker Notes:**")
            lines.append(slide.notes_slide.notes_text_frame.text.strip())
            lines.append("")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract PPTX text, tables, charts, notes, and assets.")
    parser.add_argument("input_pptx", help="Path to .pptx or .potx file")
    parser.add_argument("-o", "--output", default=None, help="Output Markdown path")
    parser.add_argument("--assets-dir", default=None, help="Optional directory to save embedded images")
    args = parser.parse_args()

    try:
        md = extract_pptx(Path(args.input_pptx), Path(args.assets_dir) if args.assets_dir else None)
    except Exception as exc:
        print(f"Error extracting PPTX: {exc}", file=sys.stderr)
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
