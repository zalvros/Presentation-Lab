#!/usr/bin/env python3
"""Generate a labeled multi-slide contact sheet JPEG from rendered slide images.

Usage:
    python 03_TOOLS/rendering/contact_sheet.py <renders_dir> --out <contact_sheet.jpg> [--cols 3] [--thumb-width 560]
"""

from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def build_contact_sheet(images: list[Path], out_path: Path, cols: int = 3, thumb_width: int = 560) -> Path:
    if not images:
        raise ValueError("No slide images found to build contact sheet.")

    with Image.open(images[0]) as first:
        aspect = first.height / first.width
    thumb_height = int(thumb_width * aspect)

    pad = 24
    label_h = 34
    rows = math.ceil(len(images) / cols)
    canvas_w = cols * thumb_width + (cols + 1) * pad
    canvas_h = rows * (thumb_height + label_h) + (rows + 1) * pad

    sheet = Image.new("RGB", (canvas_w, canvas_h), "#F5F7FA")
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except Exception:
        font = ImageFont.load_default()

    for idx, img_path in enumerate(images):
        r, c = divmod(idx, cols)
        x = pad + c * (thumb_width + pad)
        y = pad + r * (thumb_height + label_h + pad)
        label = img_path.stem
        draw.text((x + 4, y + 4), label, fill="#1E293B", font=font)
        with Image.open(img_path) as im:
            resized = im.convert("RGB").resize((thumb_width, thumb_height), Image.Resampling.LANCZOS)
            sheet.paste(resized, (x, y + label_h))
            draw.rectangle(
                [(x - 1, y + label_h - 1), (x + thumb_width, y + label_h + thumb_height)],
                outline="#CBD5E1",
                width=2,
            )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(str(out_path), format="JPEG", quality=92)
    return out_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Combine rendered slide PNGs into a JPEG contact sheet.")
    parser.add_argument("renders_dir", help="Directory containing slide-*.png or *.jpg images")
    parser.add_argument("--out", required=True, help="Output JPEG path")
    parser.add_argument("--cols", type=int, default=3, help="Grid columns (default: 3)")
    parser.add_argument("--thumb-width", type=int, default=560, help="Thumbnail width in px")
    args = parser.parse_args()

    renders_dir = Path(args.renders_dir).resolve()
    images = sorted(
        list(renders_dir.glob("slide-*.png"))
        + list(renders_dir.glob("slide-*.jpg"))
    )
    if not images:
        print(f"Error: no slide-*.png/jpg images found in {renders_dir}", file=sys.stderr)
        return 1

    out = build_contact_sheet(images, Path(args.out).resolve(), cols=max(1, args.cols), thumb_width=args.thumb_width)
    print(f"Created contact sheet ({len(images)} slides) -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
