#!/usr/bin/env python3
"""Extract XLSX or CSV tabular datasets to Markdown tables with row/column summaries.

Usage:
    python 03_TOOLS/extraction/extract_spreadsheet.py <input.xlsx|csv> [-o OUTPUT.md] [--max-rows 200]
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path
import openpyxl


def _md_table(rows: list[list[str]], max_rows: int) -> list[str]:
    if not rows:
        return ["_[empty sheet]_"]
    width = max(len(r) for r in rows)
    norm = [r + [""] * (width - len(r)) for r in rows[:max_rows]]
    esc = [[str(c if c is not None else "").replace("\n", " ").replace("|", "\\|").strip() for c in r] for r in norm]
    out = ["| " + " | ".join(esc[0]) + " |", "|" + " --- |" * width]
    for r in esc[1:]:
        out.append("| " + " | ".join(r) + " |")
    if len(rows) > max_rows:
        out.append("")
        out.append(f"_[truncated: showing {max_rows} of {len(rows)} rows]_")
    return out


def extract_spreadsheet(path: Path, max_rows: int = 200) -> str:
    if not path.is_file():
        raise FileNotFoundError(f"Spreadsheet not found: {path}")

    lines = [f"# Extracted Dataset: {path.name}", ""]
    ext = path.suffix.lower()
    if ext == ".csv":
        with path.open("r", encoding="utf-8-sig", newline="") as fh:
            rows = list(csv.reader(fh))
        lines.append(f"- **Rows:** {len(rows)}")
        lines.append("")
        lines.extend(_md_table(rows, max_rows))
        lines.append("")
    elif ext in (".xlsx", ".xlsm"):
        wb = openpyxl.load_workbook(str(path), data_only=True, read_only=True)
        lines.append(f"- **Sheets:** {', '.join(wb.sheetnames)}")
        lines.append("")
        for sheet_name in wb.sheetnames:
            ws = wb[sheet_name]
            rows = [list(r) for r in ws.iter_rows(values_only=True)]
            lines.append(f"## Sheet: {sheet_name} ({len(rows)} rows)")
            lines.append("")
            lines.extend(_md_table([[str(c) if c is not None else "" for c in r] for r in rows], max_rows))
            lines.append("")
        wb.close()
    else:
        raise ValueError(f"Unsupported spreadsheet format: {ext}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract XLSX or CSV to Markdown.")
    parser.add_argument("input_file", help="Path to .xlsx, .xlsm, or .csv")
    parser.add_argument("-o", "--output", default=None, help="Output Markdown path")
    parser.add_argument("--max-rows", type=int, default=200, help="Max rows per sheet")
    args = parser.parse_args()

    try:
        md = extract_spreadsheet(Path(args.input_file), args.max_rows)
    except Exception as exc:
        print(f"Error extracting spreadsheet: {exc}", file=sys.stderr)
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
