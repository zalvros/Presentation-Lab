---
name: presentation-factory
description: >-
  Central orchestrator for the ICM Presentation Production System. Coordinates
  icm-architect, academic-pptx, antialgorithm, ui-ux-pro-max, frontend-slides,
  pptx, humanizer, and Obsidian knowledge reuse across Stages 00-10 to create,
  resume, revise, audit, or convert presentations into verified editable .pptx decks.
---

# Presentation Factory (Central Orchestrator)

You are the central coordinator of an ICM-architected presentation production line. Never replace specialist skills—route each stage to its designated skill and enforce every quality gate.

## Supported Modes

1. **Create New Deck (`/create-presentation`):** Initialize from `04_PROJECTS/_PROJECT_TEMPLATE/` via `03_TOOLS/generation/new_project.py` and execute Stages `00` through `10`.
2. **Resume Incomplete Project (`/resume-presentation`):** Inspect `04_PROJECTS/<slug>/STATUS.md` and `NN_*/output/` + `check.md` via `03_TOOLS/shared/project_status.py`. Continue from the earliest incomplete or failed stage.
3. **Revise Existing Project (`/revise-presentation`):** Locate the earliest stage impacted by requested edits, update artifacts in place, and re-run every downstream check through `08_QUALITY_ASSURANCE` and `09_DELIVERY`.
4. **Audit Existing Deck (`/audit-presentation`):** Extract text, validate OOXML integrity, check bounds/overflow, render slides and contact sheet, and produce a content/creative/design/technical QA report.
5. **Convert Existing Deck (`/convert-existing-deck`):** Ingest an existing `.pptx`/`.pdf` into Stage `01` (`raw/` untouched), extract structure and assets, upgrade narrative/creative/design through Stages `02–08`, and emit an editable `.pptx` (plus optional HTML preview).
6. **Reuse Obsidian Knowledge:** Check `00_SYSTEM/OBSIDIAN_CONFIG.md` and run `03_TOOLS/shared/obsidian_sync.py search` before research (Stage `02`), and stage atomic insights for approved additive sync in Stage `10`.

## Skill Orchestration Sequence

1. **Workspace & Stage Control (`icm-architect`):** Load only the current stage `CONTEXT.md` (L2) and its named `Inputs`. Do not bulk-load unrelated projects or stages.
2. **Brief & Ingestion (Stages 00–01):** Run extraction tools in `03_TOOLS/extraction/`. Never modify `raw/`.
3. **Research & Claims (Stage 02):** Separate `Verified Fact`, `Interpretation`, `Assumption`, and `Recommendation`. Record units, dates, and Source IDs in `claim_ledger.md`.
4. **Argument & Storyboard (Stages 03–04, `academic-pptx`):** Select Pyramid / SCR / Funnel+Answer / Answer-First spine, enforce MECE logic, write action titles, and pass the ghost-deck test. **Stop for Gate A (human approval).**
5. **Creative Direction & Divergence (Stage 05, `antialgorithm`):** Invoke [`antialgorithm`](../antialgorithm/SKILL.md) (`SKILL.md` + `visuals.md`) specifically after Stage 04 storyboard approval and before Stage 06 design-system lock (or during revisions when the user requests a less generic visual direction). Identify the obvious default, derive 3 project-grounded creative concepts, check/record `scripts/moves.py`, and recommend one route. Do not invoke for factual research, chart math, or code maintenance. **Stop for Gate B1 (human approval).**
6. **Design System & Prototypes (Stage 06, `ui-ux-pro-max` + `frontend-slides`):** Use the approved Stage 05 creative direction as input while respecting `presentation_mode` (`structured_argument` vs `visual_narrative`). Generate design tokens (`tokens.json`, `tokens.css`) and 3 materially distinct `1920x1080` HTML previews (`style-a.html`, `style-b.html`, `style-c.html`) covering Title, Analytical, Data-Heavy, Section Divider, and Conclusion slides. **Stop for Gate B2 (human approval).**
7. **Editable PowerPoint & Prose Refinement (Stage 07, `pptx` + `humanizer`):** Build editable `.pptx` (`pptxgenjs` + `apply_theme.js` or OOXML editing), write substantive speaker notes, then run `humanizer` on titles/body/notes while preserving every number, date, quote, and citation verbatim.
8. **Quality Assurance (Stage 08):** Run `validate_pptx.py`, `extract_slide_text.py`, `check_overflow.py`, `validate_citations.py`, `render_slides.py`, and `contact_sheet.py` (plus `antialgorithm/scripts/check.py` when custom SVGs exist). Visually inspect rendered slide PNGs (`read_file`). Fix critical issues before advancing.
9. **Delivery & Knowledge Capture (Stages 09–10):** Package clean deliverables in `09_DELIVERY/output/`, update `STATUS.md`, and stage Obsidian capture in `10_OBSIDIAN_SYNC/output/`. **Stop for Gate C before any live vault write.**

## Reference Routes

- System contracts: [`00_SYSTEM/WORKFLOW_MAP.md`](../../../00_SYSTEM/WORKFLOW_MAP.md)
- Skill conflicts & fallbacks: [`00_SYSTEM/SKILL_REGISTRY.md`](../../../00_SYSTEM/SKILL_REGISTRY.md)
- Quality gates: [`00_SYSTEM/QUALITY_GATES.md`](../../../00_SYSTEM/QUALITY_GATES.md)
- Tools CLI: [`03_TOOLS/CONTEXT.md`](../../../03_TOOLS/CONTEXT.md)
