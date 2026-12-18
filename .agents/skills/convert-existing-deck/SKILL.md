---
name: convert-existing-deck
description: >-
  Ingest an existing .pptx or .pdf presentation, preserve original files untouched,
  audit and strengthen its narrative and design, and produce an upgraded editable .pptx
  (or optional interactive HTML presentation).
---

# Convert Existing Deck Workflow

Transform an existing deck into a structured, visually cohesive, evidence-verified editable `.pptx` (or optional HTML preview).

## Steps

1. **Initialize & Preserve Original (Stages 00–01):**
   Create a project with `new_project.py <slug>` and copy the input `.pptx`/`.pdf` into `01_SOURCE_INGESTION/raw/` untouched. Run:
   ```powershell
   .\.venv\Scripts\python.exe 03_TOOLS\extraction\extract_all.py 04_PROJECTS/<slug>/01_SOURCE_INGESTION/raw 04_PROJECTS/<slug>/01_SOURCE_INGESTION/output
   ```
   If upgrading an existing `.pptx` in place via OOXML editing, also inspect its template layouts with [`pptx`](../pptx/SKILL.md).
2. **Evidence & Argument Audit (Stages 02–04):**
   Inventory extracted slides, verify statistics/claims into `02_RESEARCH/output/claim_ledger.md` (flagging unsourced numbers as `[UNVERIFIED / GAP]`), restructure narrative via [`academic-pptx`](../academic-pptx/SKILL.md) into `04_STORYBOARD/output/storyboard.md`, and pass the ghost-deck test (**Gate A**).
3. **Creative Divergence & Visual Upgrade (Stages 05–06):**
   Run [`antialgorithm`](../antialgorithm/SKILL.md) (`05_CREATIVE_DIRECTION`) to avoid generic template conversions (**Gate B1**), then [`ui-ux-pro-max`](../ui-ux-pro-max/SKILL.md) and [`frontend-slides`](../frontend-slides/SKILL.md) (including `extract-pptx.py` assets if building HTML previews) to present 3 materially distinct HTML visual directions (**Gate B2**).
4. **Rebuild Editable PPTX & QA (Stages 07–09):**
   Build clean editable `.pptx` via [`pptx`](../pptx/SKILL.md) (preserving reusable charts/images, adding missing speaker notes and citations), polish language with [`humanizer`](../humanizer/SKILL.md), and pass full Stage `08` QA before Stage `09` delivery.
   *(If the user explicitly requested a web HTML deck in addition to `.pptx`, export the Stage 06/07 HTML deck into `09_DELIVERY/output/` alongside the editable `.pptx`.)*
