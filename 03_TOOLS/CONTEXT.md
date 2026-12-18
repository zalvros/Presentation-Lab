---
title: Automation Tooling Shelf
layer: L3
role: catalog
status: active
description: Reusable Python and Node.js CLI utilities for extraction, rendering, validation, generation, and Obsidian sync.
---

# Automation Tools (`03_TOOLS/`)

All scripts accept `--help`, document inputs/outputs, and return clear exit codes (`0` pass, non-zero fail). Run from the workspace root.

## Environment Manifests

- Python manifest: [`pyproject.toml`](pyproject.toml) / [`requirements.txt`](requirements.txt) (installed to `.venv/`)
- Node manifest: [`package.json`](package.json) (installed to `03_TOOLS/node_modules/`)
- Upstream clones: `vendor/` (read-only provenance; excluded from workspace link checks)

## Tool Catalog

### Shared (`shared/`)
- `env_check.py` — Audits Python `.venv`, Node `pptxgenjs`, Chrome, PowerPoint COM / LibreOffice, and `OBSIDIAN_VAULT_PATH`
- `config.py` — Loads `.env`, resolves `OBSIDIAN_VAULT_PATH` and project paths safely
- `project_status.py` — Scans `04_PROJECTS/<slug>/` outputs + `check.md`, prints status, updates `STATUS.md`
- `update_indexes.py` — Regenerates `_index.md` across `01_TEMPLATES/`, `02_REFERENCE_LIBRARY/`, and `04_PROJECTS/`
- `obsidian_sync.py` — Safe read-only search and approval-gated additive sync for `OBSIDIAN_VAULT_PATH`

### Extraction (`extraction/`)
- `extract_all.py` — Batch-extracts `.pdf`, `.docx`, `.pptx`, `.xlsx`, `.csv`, `.txt`/`.md`, and image metadata from `raw/` into `extracted/` + draft inventory JSON/MD
- `extract_pdf.py`, `extract_docx.py`, `extract_pptx.py`, `extract_spreadsheet.py` — Modular single-format extractors

### Rendering (`rendering/`)
- `render_slides.py` — Exports `.pptx` to PDF + per-slide PNGs via PowerPoint 16.0 COM (Windows) or LibreOffice + `pymupdf` (fallback)
- `contact_sheet.py` — Combines slide PNGs into a labeled full-deck JPEG contact sheet
- `render_html_preview.py` — Captures 1920x1080 headless Chrome screenshots of Stage 05 HTML prototypes

### Validation (`validation/`)
- `check_links.py` — ICM relative link & contract input validator (wraps `icm-architect` `links.py`)
- `validate_pptx.py` — OOXML schema, relationship, content-type, and chart validator (wraps Anthropic `office/validate.py` + `pptx` editability summary)
- `extract_slide_text.py` — Extracts slide text, tables, charts, notes, and scans for leftover placeholders
- `check_overflow.py` — Checks shape canvas bounds, negative/off-slide coordinates, and estimated text overflow/clipping
- `validate_citations.py` — Verifies storyboard/slide `CLM-XX` / `SRC-XX` references against `claim_ledger.md`
- `validate_wikilinks.py` — Validates YAML frontmatter, relative links, and `[[Wikilinks]]` in staged Obsidian notes
- Antialgorithm utilities (`.agents/skills/antialgorithm/scripts/`): `moves.py` (track creative moves), `seed.py` (optional divergence seed), `check.py` / `rough.py` (optional SVG checks/treatment)

### Generation (`generation/`)
- `new_project.py` — Instantiates `04_PROJECTS/<slug>/` from `_PROJECT_TEMPLATE/` and updates `_index.md`
- `export_tokens.py` — Normalizes Stage 05 `ui-ux-pro-max` DTCG/CSS tokens into 12-slot `apply_theme.js`-ready `tokens.json` + `tokens.css`
