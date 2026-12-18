#!/usr/bin/env python3
"""Check PPTX shapes for canvas out-of-bounds, tight margins, font floors, and estimated text overflow.

Usage:
    python 03_TOOLS/validation/check_overflow.py <deck.pptx> [--mode visual_narrative|structured_argument] [--strict]
"""

from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path
from pptx import Presentation

EMU_PER_INCH = 914400.0
PT_PER_INCH = 72.0


def _font_pt(para, run=None, default_pt: float = 14.0) -> float:
    if run is not None and run.font.size is not None:
        return run.font.size.pt
    if para.font.size is not None:
        return para.font.size.pt
    # Check XML <a:fld><a:rPr sz="..."/> or <a:defRPr sz="..."/> for placeholders/slideNumber
    for tag in ("rPr", "defRPr"):
        for elem in para._p.iter():
            if elem.tag.endswith(f"}}{tag}") and elem.get("sz"):
                try:
                    return int(elem.get("sz")) / 100.0
                except ValueError:
                    pass
    return default_pt


def estimate_text_height_inches(shape) -> tuple[float, float]:
    """Estimate wrapped paragraph height vs usable box height in inches."""
    tf = shape.text_frame
    w_in = shape.width / EMU_PER_INCH
    h_in = shape.height / EMU_PER_INCH
    m_l = tf.margin_left if tf.margin_left is not None else 91440
    m_r = tf.margin_right if tf.margin_right is not None else 91440
    m_t = tf.margin_top if tf.margin_top is not None else 45720
    m_b = tf.margin_bottom if tf.margin_bottom is not None else 45720
    pad_lr = (m_l + m_r) / EMU_PER_INCH
    pad_tb = (m_t + m_b) / EMU_PER_INCH
    usable_w = max(0.3, w_in - pad_lr)
    usable_h = max(0.1, h_in - pad_tb)

    total_h = 0.0
    paras = list(tf.paragraphs)
    for idx, para in enumerate(paras):
        text = para.text
        sizes = [_font_pt(para, r, 14.0) for r in para.runs] or [_font_pt(para, None, 14.0)]
        pt = max(sizes)
        # Conservative average glyph width ~0.52 * pt in points -> inches
        char_w_in = max(0.038, (pt * 0.52) / PT_PER_INCH)
        chars_per_line = max(3, int(usable_w / char_w_in))
        wrapped_lines = 0
        for segment in (text.splitlines() or [""]):
            wrapped_lines += max(1, math.ceil(max(1, len(segment)) / chars_per_line))
        line_h_in = (pt * 1.22) / PT_PER_INCH
        is_last = idx == len(paras) - 1
        space_after_in = (para.space_after.pt / PT_PER_INCH) if (para.space_after is not None and not is_last) else 0.0
        total_h += wrapped_lines * line_h_in + space_after_in
    return total_h, usable_h


def inspect_deck(pptx_path: Path, mode: str) -> tuple[list[str], list[str]]:
    prs = Presentation(str(pptx_path))
    sw = prs.slide_width / EMU_PER_INCH
    sh = prs.slide_height / EMU_PER_INCH
    body_floor = 19.5 if mode == "structured_argument" else 11.5

    errors: list[str] = []
    warnings: list[str] = []

    for s_idx, slide in enumerate(prs.slides, 1):
        for sh_idx, shape in enumerate(slide.shapes, 1):
            x = (shape.left or 0) / EMU_PER_INCH
            y = (shape.top or 0) / EMU_PER_INCH
            w = (shape.width or 0) / EMU_PER_INCH
            h = (shape.height or 0) / EMU_PER_INCH
            label = f"Slide {s_idx} ({shape.name or f'shape-{sh_idx}'})"

            if x < -0.05 or y < -0.05 or (x + w) > sw + 0.05 or (y + h) > sh + 0.05:
                errors.append(
                    f"{label}: extends outside slide canvas ({x:.2f},{y:.2f} {w:.2f}x{h:.2f} vs {sw:.2f}x{sh:.2f})"
                )

            if not shape.has_text_frame or not shape.text_frame.text.strip():
                continue

            est_h, box_h = estimate_text_height_inches(shape)
            if est_h > box_h * 1.18:
                errors.append(
                    f"{label}: likely vertical text overflow (est {est_h:.2f}\" > box {box_h:.2f}\")"
                )
            elif est_h > box_h * 1.02:
                warnings.append(
                    f"{label}: tight vertical fit (est {est_h:.2f}\" vs box {box_h:.2f}\")"
                )

            # Check minimum font size on non-footer/non-caption text (y < sh - 0.8)
            if y < sh - 0.85:
                for para in shape.text_frame.paragraphs:
                    for run in para.runs:
                        if run.text.strip():
                            pt = _font_pt(para, run, 16.0)
                            if pt < body_floor:
                                warnings.append(
                                    f"{label}: font {pt:.1f}pt below {mode} recommended floor ({body_floor}pt)"
                                )
                                break
    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect PPTX canvas bounds and estimated text overflow.")
    parser.add_argument("deck", help="Path to .pptx deck")
    parser.add_argument(
        "--mode",
        choices=["visual_narrative", "structured_argument"],
        default="visual_narrative",
        help="Typography floor mode",
    )
    parser.add_argument("--strict", action="store_true", help="Fail on warnings as well as errors")
    args = parser.parse_args()

    deck = Path(args.deck).resolve()
    if not deck.is_file():
        print(f"Error: deck not found: {deck}", file=sys.stderr)
        return 2

    errors, warnings = inspect_deck(deck, args.mode)
    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")

    print(f"Overflow check complete: {len(errors)} error(s), {len(warnings)} warning(s)")
    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
