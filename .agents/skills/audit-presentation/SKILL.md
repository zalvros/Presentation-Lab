---
name: audit-presentation
description: >-
  Audit any .pptx deck (or project build) across content, argument structure,
  visual layout, text overflow, citations, and OOXML technical integrity.
---

# Audit Presentation Workflow

Perform a comprehensive three-axis (Content, Design, Technical) audit on any `.pptx` file.

## Steps

1. **Determine Target Scope:**
   - If auditing a workspace project, inspect `04_PROJECTS/<project-slug>/07_BUILD/output/` or `09_DELIVERY/output/` alongside `05_CREATIVE_DIRECTION/output/creative-direction.md`, `04_STORYBOARD/output/storyboard.md`, and `02_RESEARCH/output/claim_ledger.md`.
   - If auditing a standalone `.pptx` outside a project, initialize a temporary or dedicated audit project via `new_project.py <audit-slug>` and place the `.pptx` in `01_SOURCE_INGESTION/raw/`.
2. **Run Automated Checks:**
   ```powershell
   .\.venv\Scripts\python.exe 03_TOOLS\validation\extract_slide_text.py <deck.pptx> -o <out_dir>\slide_text.md
   .\.venv\Scripts\python.exe 03_TOOLS\validation\validate_pptx.py <deck.pptx>
   .\.venv\Scripts\python.exe 03_TOOLS\validation\check_overflow.py <deck.pptx>
   .\.venv\Scripts\python.exe 03_TOOLS\rendering\render_slides.py <deck.pptx> --out <renders_dir>
   .\.venv\Scripts\python.exe 03_TOOLS\rendering\contact_sheet.py <renders_dir> --out <out_dir>\contact_sheet.jpg
   ```
   *(If `claim_ledger.md` exists, also run `validate_citations.py`.)*
3. **Visual, Creative & Narrative Inspection:**
   Open `<out_dir>/contact_sheet.jpg` and key slide PNGs with `read_file`. Apply [`academic-pptx`](../academic-pptx/SKILL.md) (ghost-deck test, action titles, 1 exhibit/slide, citations, Conclusions ending), [`antialgorithm`](../antialgorithm/SKILL.md) groundedness checks (distinct from generic template without obscuring data), and `.agents/rules/design-standards.md` + `presentation-quality.md`.
4. **Emit QA Report:**
   Write findings using [`01_TEMPLATES/quality-checklist.md`](../../../01_TEMPLATES/quality-checklist.md) classified into **Critical**, **Major**, and **Minor**, with exact slide numbers and fixes.
