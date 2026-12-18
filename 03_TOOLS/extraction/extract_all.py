#!/usr/bin/env python3
"""Batch-extract all raw files in Stage 01 raw/ without modifying originals and build source_inventory.

Usage:
    python 03_TOOLS/extraction/extract_all.py <raw_dir> <output_dir>
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from extraction.extract_docx import extract_docx
from extraction.extract_pdf import extract_pdf
from extraction.extract_pptx import extract_pptx
from extraction.extract_spreadsheet import extract_spreadsheet

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp", ".svg"}
TEXT_EXTS = {".txt", ".md", ".markdown", ".json", ".yaml", ".yml"}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


def process_raw_dir(raw_dir: Path, out_dir: Path) -> list[dict]:
    if not raw_dir.is_dir():
        raise FileNotFoundError(f"Raw directory not found: {raw_dir}")

    extracted_dir = out_dir / "extracted"
    assets_dir = out_dir / "assets"
    extracted_dir.mkdir(parents=True, exist_ok=True)

    records = []
    files = [p for p in sorted(raw_dir.rglob("*")) if p.is_file() and p.name != ".gitkeep"]
    for idx, src in enumerate(files, 1):
        src_id = f"SRC-{idx:02d}"
        ext = src.suffix.lower()
        rel_raw = src.relative_to(raw_dir).as_posix()
        digest = sha256_file(src)
        out_md = extracted_dir / f"{src_id}_{src.stem}.md"
        status = "extracted"
        summary_note = ""

        try:
            if ext == ".pdf":
                text = extract_pdf(src)
                out_md.write_text(text, encoding="utf-8", newline="\n")
            elif ext == ".docx":
                text = extract_docx(src)
                out_md.write_text(text, encoding="utf-8", newline="\n")
            elif ext in (".pptx", ".potx"):
                text = extract_pptx(src, assets_dir=assets_dir)
                out_md.write_text(text, encoding="utf-8", newline="\n")
            elif ext in (".xlsx", ".xlsm", ".csv"):
                text = extract_spreadsheet(src)
                out_md.write_text(text, encoding="utf-8", newline="\n")
            elif ext in TEXT_EXTS:
                raw_txt = src.read_text(encoding="utf-8-sig", errors="replace")
                out_md.write_text(f"# Extracted Text: {src.name}\n\n{raw_txt}\n", encoding="utf-8", newline="\n")
            elif ext in IMAGE_EXTS:
                if ext == ".svg":
                    summary_note = f"SVG graphic ({src.stat().st_size} bytes)"
                else:
                    with Image.open(src) as im:
                        summary_note = f"Image {im.width}x{im.height} ({im.format})"
                out_md.write_text(f"# Image Asset: {src.name}\n\n- **Metadata:** {summary_note}\n", encoding="utf-8", newline="\n")
            else:
                status = "unsupported_binary"
                out_md.write_text(f"# Unextracted Source: {src.name}\n\nFormat `{ext}` requires manual inspection.\n", encoding="utf-8", newline="\n")
        except Exception as exc:
            status = f"error: {exc}"

        records.append(
            {
                "source_id": src_id,
                "filename": src.name,
                "raw_relative_path": f"../raw/{rel_raw}",
                "extracted_path": f"extracted/{out_md.name}",
                "format": ext.lstrip(".") or "unknown",
                "sha256_prefix": digest,
                "bytes": src.stat().st_size,
                "status": status,
                "note": summary_note,
            }
        )

    return records


def write_inventory(records: list[dict], out_dir: Path) -> None:
    (out_dir / "source_inventory.json").write_text(json.dumps(records, indent=2), encoding="utf-8", newline="\n")
    lines = [
        "# Source Inventory (Stage 01 Extraction)",
        "",
        "> Raw files in `raw/` are immutable. Extracted Markdown copies sit in `extracted/`.",
        "",
        "| Source ID | Title / File | Format | SHA-256 (16) | Raw Ref | Extracted Ref | Status |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in records:
        lines.append(
            f"| `{r['source_id']}` | `{r['filename']}` | `{r['format']}` | `{r['sha256_prefix']}` | `{r['raw_relative_path']}` | `{r['extracted_path']}` | {r['status']} |"
        )
    if not records:
        lines.append("| _none_ | No files in `raw/` | - | - | - | - | - |")
    lines += [
        "",
        "## Reliability & Context Notes",
        "",
        "- Complete author, publication date, relevant pages, main findings, and reliability caveats for each Source ID before entering Stage 02.",
        "",
    ]
    (out_dir / "source_inventory.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Batch extract all raw files and generate source_inventory.md.")
    parser.add_argument("raw_dir", help="Path to 01_SOURCE_INGESTION/raw")
    parser.add_argument("output_dir", help="Path to 01_SOURCE_INGESTION/output")
    args = parser.parse_args()

    try:
        records = process_raw_dir(Path(args.raw_dir).resolve(), Path(args.output_dir).resolve())
        write_inventory(records, Path(args.output_dir).resolve())
    except Exception as exc:
        print(f"Error during batch extraction: {exc}", file=sys.stderr)
        return 1

    print(f"Processed {len(records)} source(s) -> {Path(args.output_dir) / 'source_inventory.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
