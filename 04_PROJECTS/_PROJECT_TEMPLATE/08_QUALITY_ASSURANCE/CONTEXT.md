# 08_QUALITY_ASSURANCE — Render, inspect, and remediate deck

**Purpose:** Render every slide, generate a full-deck contact sheet, run automated technical/content checks, visually inspect slides, and resolve critical defects before delivery.

## Inputs
- Working (this run): `../07_BUILD/output/draft_deck.pptx`
- Working (this run): `../05_CREATIVE_DIRECTION/output/creative-direction.md`
- Working (this run): `../04_STORYBOARD/output/storyboard.md`
- Working (this run): `../02_RESEARCH/output/claim_ledger.md`
- Reference (every run): `../../../01_TEMPLATES/quality-checklist.md`
- Reference (every run): `../../../00_SYSTEM/QUALITY_GATES.md`

Do NOT load: Stage 01 raw files or unrelated projects.

## Process
1. Extract text & scan placeholders: `.\.venv\Scripts\python.exe 03_TOOLS/validation/extract_slide_text.py 04_PROJECTS/<slug>/07_BUILD/output/draft_deck.pptx -o 04_PROJECTS/<slug>/08_QUALITY_ASSURANCE/output/slide_text.md`.
2. Validate OOXML integrity, text overflow/bounds, and citations:
   - `.\.venv\Scripts\python.exe 03_TOOLS/validation/validate_pptx.py 04_PROJECTS/<slug>/07_BUILD/output/draft_deck.pptx`
   - `.\.venv\Scripts\python.exe 03_TOOLS/validation/check_overflow.py 04_PROJECTS/<slug>/07_BUILD/output/draft_deck.pptx`
   - `.\.venv\Scripts\python.exe 03_TOOLS/validation/validate_citations.py 04_PROJECTS/<slug>`
3. Render PDF + slide PNGs (run with PowerPoint COM on Windows; requires host permission outside sandbox) and build contact sheet:
   - `.\.venv\Scripts\python.exe 03_TOOLS/rendering/render_slides.py 04_PROJECTS/<slug>/07_BUILD/output/draft_deck.pptx --out 04_PROJECTS/<slug>/08_QUALITY_ASSURANCE/renders --pdf 04_PROJECTS/<slug>/08_QUALITY_ASSURANCE/output/preview.pdf`
   - `.\.venv\Scripts\python.exe 03_TOOLS/rendering/contact_sheet.py 04_PROJECTS/<slug>/08_QUALITY_ASSURANCE/renders --out 04_PROJECTS/<slug>/08_QUALITY_ASSURANCE/output/contact_sheet.jpg`
4. Visually inspect `output/contact_sheet.jpg` and individual `renders/slide-*.png` files via `read_file`. Verify the design is grounded, distinct, and never obscures data or falls back to a generic template. Fix defects in Stage `07` and re-run Steps 1–4 until clean.
5. Write `output/qa_report.md` and `output/check.md`.

## Outputs
- `renders/` (individual PNGs)
- `preview.pdf` -> `output/`
- `contact_sheet.jpg` -> `output/`
- `slide_text.md` -> `output/`
- `qa_report.md` -> `output/`
- `check.md` -> `output/`

## Check
`output/check.md` line 1 is `pass`, zero Critical defects remain open, and visual inspection confirms clean alignment, contrast, and readability.

## Next Stage
Proceed to [`../09_DELIVERY/CONTEXT.md`](../09_DELIVERY/CONTEXT.md).
