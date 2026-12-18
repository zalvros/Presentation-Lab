---
title: Approved Baseline Example Reference
type: reference
layer: L3
description: Structural and visual criteria defining a passing Stage 07/08 deliverable.
---

# Approved Deliverable Benchmark

A presentation meets production quality when it demonstrates:
1. **End-to-End Traceability:** Every factual number on slides traces cleanly back through `storyboard.md` -> `claim_ledger.md` -> `source_inventory.md`.
2. **Ghost-Deck Clarity:** Reading slide titles alone tells the full Situation -> Complication -> Resolution arc.
3. **Dual-Mode Visual Craft:** Selected Stage 05 HTML direction tokens translate consistently into native editable `.pptx` masters, shapes, typography, and `addChart()` charts.
4. **Zero QA Defects:** `validate_pptx.py` exits `0`, `check_overflow.py` reports zero clipping/out-of-bounds shapes, `validate_citations.py` passes, and rendered PNG contact sheets show balanced whitespace and ≥ 4.5:1 contrast.
5. **Clean Delivery Separation:** `08_DELIVERY/output/` contains only clean end-user artifacts (`.pptx`, `.pdf`, `speaker_notes.md`, `storyboard.md`, `source_ledger.md`, `design_spec.md`, `qa_report.md`), separated from build scripts and temp files.
