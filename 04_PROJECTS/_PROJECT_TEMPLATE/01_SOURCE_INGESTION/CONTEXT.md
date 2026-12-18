# 01_SOURCE_INGESTION — Extract and catalog raw sources

**Purpose:** Preserve original input materials untouched in `raw/`, extract structured text/tables/assets into `output/extracted/`, and record a complete source inventory.

## Inputs
- Working (this run): `../00_BRIEF/output/presentation_brief.md`
- Working (this run): `raw/`
- Reference (every run): `../../../01_TEMPLATES/source-record.md`

Do NOT load: Stage 03–09 files or other projects.

## Process
1. Place all provided source files (PDF, DOCX, PPTX, XLSX, CSV, TXT/MD, images) in `raw/`. Never modify files inside `raw/`.
2. Run `.\.venv\Scripts\python.exe 03_TOOLS/extraction/extract_all.py 04_PROJECTS/<slug>/01_SOURCE_INGESTION/raw 04_PROJECTS/<slug>/01_SOURCE_INGESTION/output` from workspace root.
3. Copy `source-record.md` to `output/source_inventory.md` and document Source ID (`SRC-01`...), title, author, date, location/pages, main findings, and reliability limitations.

## Outputs
- `source_inventory.md` -> `output/`
- `extracted/` -> `output/`

## Check
Confirm every file in `raw/` appears in `output/source_inventory.md` with SHA-256 hash, Source ID, and reliability notes. Write `output/check.md` (`pass` or `fail: <reason>`).

## Next Stage
Proceed to [`../02_RESEARCH/CONTEXT.md`](../02_RESEARCH/CONTEXT.md).
