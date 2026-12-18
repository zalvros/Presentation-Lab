#!/usr/bin/env python3
"""Render a .pptx deck to PDF and individual per-slide PNGs.

Uses Microsoft PowerPoint 16.0 COM on Windows (primary) with automatic fallback
to LibreOffice (soffice) + PyMuPDF (fitz) when available.

Usage:
    python 03_TOOLS/rendering/render_slides.py <input.pptx> --out <renders_dir> [--pdf <out.pdf>] [--dpi 150]
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from shared.config import find_libreoffice


def render_with_powerpoint_com(pptx_path: Path, renders_dir: Path, pdf_path: Path | None, width_px: int, height_px: int) -> list[Path]:
    """Export PDF and per-slide PNGs using Microsoft PowerPoint COM automation."""
    import win32com.client  # type: ignore

    app = None
    pres = None
    try:
        app = win32com.client.DispatchEx("PowerPoint.Application")
        # ReadOnly=True (-1), Untitled=False (0), WithWindow=False (0)
        pres = app.Presentations.Open(str(pptx_path), True, False, False)
        if pdf_path:
            pdf_path.parent.mkdir(parents=True, exist_ok=True)
            # 32 = ppSaveAsPDF
            pres.SaveAs(str(pdf_path), 32)
        renders_dir.mkdir(parents=True, exist_ok=True)
        for old in renders_dir.glob("slide-*.png"):
            old.unlink()
        exported: list[Path] = []
        total = pres.Slides.Count
        pad = max(2, len(str(total)))
        for idx in range(1, total + 1):
            out_png = renders_dir / f"slide-{idx:0{pad}d}.png"
            pres.Slides(idx).Export(str(out_png), "PNG", width_px, height_px)
            exported.append(out_png)
        return exported
    finally:
        if pres is not None:
            try:
                pres.Close()
            except Exception:
                pass
        if app is not None:
            try:
                app.Quit()
            except Exception:
                pass


def render_pdf_to_pngs(pdf_path: Path, renders_dir: Path, dpi: int) -> list[Path]:
    """Rasterize PDF pages into PNG images via PyMuPDF."""
    import pymupdf  # type: ignore

    renders_dir.mkdir(parents=True, exist_ok=True)
    for old in renders_dir.glob("slide-*.png"):
        old.unlink()
    exported: list[Path] = []
    zoom = dpi / 72.0
    mat = pymupdf.Matrix(zoom, zoom)
    with pymupdf.open(pdf_path) as doc:
        pad = max(2, len(str(doc.page_count)))
        for idx, page in enumerate(doc, 1):
            pix = page.get_pixmap(matrix=mat, alpha=False)
            out_png = renders_dir / f"slide-{idx:0{pad}d}.png"
            pix.save(str(out_png))
            exported.append(out_png)
    return exported


def render_with_libreoffice(pptx_path: Path, renders_dir: Path, pdf_path: Path | None, dpi: int) -> list[Path]:
    """Convert PPTX to PDF using LibreOffice soffice, then PNG via PyMuPDF."""
    soffice = find_libreoffice()
    if not soffice:
        raise RuntimeError("Neither PowerPoint COM nor LibreOffice (soffice) is available.")
    target_pdf = pdf_path or (renders_dir / f"{pptx_path.stem}.pdf")
    target_pdf.parent.mkdir(parents=True, exist_ok=True)
    res = subprocess.run(
        [soffice, "--headless", "--convert-to", "pdf", "--outdir", str(target_pdf.parent), str(pptx_path)],
        capture_output=True,
        text=True,
        timeout=120,
    )
    produced_pdf = target_pdf.parent / f"{pptx_path.stem}.pdf"
    if res.returncode != 0 or not produced_pdf.is_file():
        raise RuntimeError(f"LibreOffice conversion failed: {res.stderr or res.stdout}")
    if produced_pdf != target_pdf:
        produced_pdf.replace(target_pdf)
    return render_pdf_to_pngs(target_pdf, renders_dir, dpi)


def main() -> int:
    parser = argparse.ArgumentParser(description="Render PPTX slides to PDF and PNG images.")
    parser.add_argument("input_pptx", help="Path to .pptx deck")
    parser.add_argument("--out", required=True, help="Directory for slide-NN.png files")
    parser.add_argument("--pdf", default=None, help="Optional output PDF path")
    parser.add_argument("--dpi", type=int, default=150, help="Raster DPI for fallback or PNG export scale")
    args = parser.parse_args()

    pptx_path = Path(args.input_pptx).resolve()
    renders_dir = Path(args.out).resolve()
    pdf_path = Path(args.pdf).resolve() if args.pdf else None

    if not pptx_path.is_file():
        print(f"Error: PPTX not found: {pptx_path}", file=sys.stderr)
        return 1

    width_px = int(13.333 * args.dpi)
    height_px = int(7.5 * args.dpi)

    com_err = None
    if sys.platform == "win32":
        try:
            images = render_with_powerpoint_com(pptx_path, renders_dir, pdf_path, width_px, height_px)
            print(f"Rendered {len(images)} slide(s) via PowerPoint COM -> {renders_dir}")
            if pdf_path:
                print(f"Exported PDF -> {pdf_path}")
            return 0
        except Exception as exc:
            com_err = str(exc)

    try:
        images = render_with_libreoffice(pptx_path, renders_dir, pdf_path, args.dpi)
        print(f"Rendered {len(images)} slide(s) via LibreOffice -> {renders_dir}")
        return 0
    except Exception as lo_exc:
        print("Error: Could not render slides.", file=sys.stderr)
        if com_err:
            print(f"  PowerPoint COM error: {com_err}", file=sys.stderr)
            if "80070005" in com_err or "Access is denied" in com_err:
                print("  Hint: PowerPoint COM requires running outside the sandbox (BypassSandbox: true).", file=sys.stderr)
        print(f"  Fallback error: {lo_exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
