---
title: Presentation Production Workflow Map
layer: L1
role: workflow-map
status: active
description: Stage-by-stage (00-10) input/output contracts, responsible skills, automation tools, and transition gates.
---

# Presentation Production Workflow Map

Every project instantiated under `04_PROJECTS/<project>/` executes through stages `00` to `10` in order. A stage must not begin until the prior stage's outputs and validation checks pass.

> **Antigravity Note:** Workspace workflows live in `.agents/skills/<workflow-name>/SKILL.md` (invokable as `/<workflow-name>`) rather than the deprecated `.agents/workflows/*.md` format.

## Stage Matrix (00–10)

| Stage | Folder | Skills / Rules | Required Inputs | Expected Outputs | Validation Gate (`## Check`) | Next |
|---|---|---|---|---|---|---|
| **00** | `00_BRIEF` | `presentation-factory`, `system-rules` | User request, topic, audience, format, constraints | `output/presentation_brief.md` | All mandatory brief fields + `presentation_mode` populated; assumptions logged | `01` |
| **01** | `01_SOURCE_INGESTION` | Extraction scripts, `research-integrity` | Raw files (`raw/` untouched) + `00_BRIEF/output/presentation_brief.md` + optional Obsidian search | `output/source_inventory.md`, `output/extracted/` | Every raw file hashed/inventoried with Source ID; original files unmodified | `02` |
| **02** | `02_RESEARCH` | `research-integrity`, Obsidian lookup | `01_SOURCE_INGESTION/output/*` | `output/research_dossier.md`, `output/claim_ledger.md` | Facts, interpretations, assumptions, recommendations separated; claims linked to sources; no unverified stats | `03` |
| **03** | `03_SYNTHESIS` | `academic-pptx` | `00_BRIEF` + `02_RESEARCH/output/*` | `output/synthesis_argument.md`, `output/narrative_outline.md` | Central question, thesis, MECE structure, counterarguments, implications coherent | `04` |
| **04** | `04_STORYBOARD` | `academic-pptx`, `presentation-quality` | `03_SYNTHESIS/output/*` + `02_RESEARCH/output/claim_ledger.md` | `output/storyboard.md`, `output/ghost_deck_check.md` | Ghost-deck test passes + **HUMAN APPROVAL GATE (Gate A)** | `05` |
| **05** | `05_CREATIVE_DIRECTION` | `antialgorithm` (`SKILL.md`, `visuals.md`) | `00_BRIEF`, `01_SOURCE_INGESTION/output/source_inventory.md`, `02_RESEARCH/output/research_dossier.md`, `04_STORYBOARD/output/storyboard.md` | `output/creative-direction.md`, `output/decision_record.md` | 3 materially distinct project-grounded concepts; `moves.py` checked & recorded + **HUMAN APPROVAL GATE (Gate B1)** | `06` |
| **06** | `06_VISUAL_DIRECTION` | `ui-ux-pro-max`, `frontend-slides`, `design-standards` | `00_BRIEF` + `04_STORYBOARD/output/storyboard.md` + `05_CREATIVE_DIRECTION/output/creative-direction.md` | `output/design_direction.md`, `output/tokens.json`, `output/tokens.css`, `output/previews/style-{a,b,c}.html` + PNGs | 3 materially distinct 1920x1080 previews rendered; 1 direction selected + **HUMAN APPROVAL GATE (Gate B2)** | `07` |
| **07** | `07_BUILD` | `pptx`, `humanizer` | `04_STORYBOARD/output/storyboard.md`, `06_VISUAL_DIRECTION/output/tokens.json`, `02_RESEARCH/output/claim_ledger.md` | `src/build_deck.js`, `output/draft_deck.pptx`, `output/speaker_notes.md`, `output/humanizer_log.md` | Editable `.pptx` built; theme applied; `validate_pptx.py` passes; `humanizer` applied without altering facts/numbers/quotes | `08` |
| **08** | `08_QUALITY_ASSURANCE` | `pptx`, `academic-pptx`, `presentation-quality` | `07_BUILD/output/draft_deck.pptx`, `05_CREATIVE_DIRECTION/output/creative-direction.md`, `04_STORYBOARD/output/storyboard.md`, `02_RESEARCH/output/claim_ledger.md` | `renders/slide-*.png`, `output/contact_sheet.jpg`, `output/slide_text.md`, `output/qa_report.md`, `output/check.md` | Content, creative groundedness, design, visual contact-sheet, text-overflow, citation, and OOXML checks pass (`pass` in `check.md`) | `09` |
| **09** | `09_DELIVERY` | `presentation-factory` | Verified `.pptx` + PDF + `04`, `02`, `05`, `06`, `07`, `08` artifacts | `output/<slug>.pptx`, `<slug>.pdf`, `speaker_notes.md`, `storyboard.md`, `source_ledger.md`, `design_spec.md`, `qa_report.md` | Clean final deliverables verified separate from working files; `STATUS.md` updated | `10` |
| **10** | `10_OBSIDIAN_SYNC` | `obsidian-markdown`, `obsidian-cli` | `09_DELIVERY/output/*`, `02_RESEARCH/output/*`, `03_SYNTHESIS/output/*` | `output/knowledge_capture_plan.md`, `output/sync_log.md` | Wikilink validation passes; **HUMAN APPROVAL GATE (Gate C)** before writing to external `OBSIDIAN_VAULT_PATH` | Done |

## Resuming & Revising Rules

- **Resume (`/resume-presentation`):** Read `04_PROJECTS/<project>/STATUS.md` and scan `NN_*/output/` + `check.md`. Resume at the first incomplete or failed stage without reloading earlier raw inputs.
- **Revise (`/revise-presentation`):** Identify the earliest affected stage (`03`/`04` for narrative, `05` for creative direction, `06` for visual system/prototypes, `07` for layout/copy), edit in place, and re-run every downstream check through `08` and `09`.
