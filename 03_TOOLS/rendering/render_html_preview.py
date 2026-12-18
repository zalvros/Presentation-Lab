#!/usr/bin/env python3
"""Render Stage 05 HTML presentation prototypes to 1920x1080 PNG screenshots via headless Chrome/Edge.

Usage:
    python 03_TOOLS/rendering/render_html_preview.py <input.html> [--out <preview.png>] [--slide 1]
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from shared.config import find_chrome


def render_html(html_path: Path, out_png: Path, slide_num: int | None = None, width: int = 1920, height: int = 1080) -> Path:
    chrome = find_chrome()
    if not chrome:
        raise RuntimeError("No Chrome or Edge executable found for HTML rendering.")
    if not html_path.is_file():
        raise FileNotFoundError(f"HTML preview not found: {html_path}")

    out_png.parent.mkdir(parents=True, exist_ok=True)
    uri = html_path.resolve().as_uri()
    if slide_num is not None:
        uri += f"#slide-{slide_num}"

    with tempfile.TemporaryDirectory(prefix="chrome_prof_") as profile_dir:
        cmd = [
            str(chrome),
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            f"--user-data-dir={profile_dir}",
            f"--window-size={width},{height}",
            "--virtual-time-budget=2500",
            f"--screenshot={out_png}",
            uri,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if res.returncode != 0 or not out_png.is_file():
            raise RuntimeError(f"Chrome headless render failed (code {res.returncode}): {res.stderr or res.stdout}")
    return out_png


def main() -> int:
    parser = argparse.ArgumentParser(description="Capture 1920x1080 screenshot of an HTML slide preview.")
    parser.add_argument("html_file", help="Path to HTML preview file")
    parser.add_argument("--out", default=None, help="Output PNG path (defaults next to HTML)")
    parser.add_argument("--slide", type=int, default=None, help="Optional slide index hash (#slide-N)")
    args = parser.parse_args()

    html_path = Path(args.html_file).resolve()
    out_png = Path(args.out).resolve() if args.out else html_path.with_suffix(".png")
    try:
        saved = render_html(html_path, out_png, slide_num=args.slide)
        print(f"Rendered HTML preview -> {saved}")
        return 0
    except Exception as exc:
        print(f"Error rendering HTML preview: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
