---
name: revise-presentation
description: >-
  Revise an existing presentation project cleanly by scoping changes to the earliest
  affected stage and re-running downstream build, rendering, and QA checks.
---

# Revise Presentation Workflow

Apply targeted revisions without breaking claim traceability, visual consistency, or OOXML integrity.

## Steps

1. **Classify Revision Scope:**
   - **Audience / Objective / Slide Budget change:** Start at Stage `00_BRIEF` -> cascade `03`–`08`.
   - **New source / updated figures:** Start at Stage `01_SOURCE_INGESTION` -> `02_RESEARCH` -> `03`–`08`.
   - **Argument / slide order / title changes:** Start at Stage `03_SYNTHESIS` or `04_STORYBOARD` (re-check ghost-deck test).
   - **Creative concept / "less generic" / distinct visual direction:** Start at Stage `05_CREATIVE_DIRECTION` using [`antialgorithm`](../antialgorithm/SKILL.md) (`moves.py` check + 3 grounded directions).
   - **Visual theme / typography / palette changes:** Start at Stage `06_VISUAL_DIRECTION` (regenerate tokens & previews if major).
   - **Slide copy, layout fix, chart tweak, or speaker notes edit:** Start at Stage `07_BUILD` (preserve `humanizer` factual guardrails).
2. **Edit In Place at Earliest Affected Stage:**
   Load only that stage's `CONTEXT.md` and `Inputs`. Record the revision reason in `run_log.md`.
3. **Re-run Downstream Gates:**
   Rebuild `.pptx` in Stage `07`, re-run all Stage `08` QA tools (`validate_pptx.py`, `check_overflow.py`, `validate_citations.py`, `render_slides.py`, `contact_sheet.py`), inspect changed slide PNGs, and refresh `09_DELIVERY/output/`.
4. **Verify:**
   Confirm `08_QUALITY_ASSURANCE/output/check.md` starts with `pass` and update `STATUS.md`.
