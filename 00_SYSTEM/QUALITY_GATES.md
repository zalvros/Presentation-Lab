---
title: Quality Gates Specification
layer: L1
role: quality-gates
status: active
description: Mandatory human approval gates and automated validation scripts enforced across the presentation pipeline.
---

# Quality Gates Specification

A stage cannot advance until its validation gate produces `pass`. Automated checks write `check.md` beside the stage output with `pass` or `fail: <reason>` on line 1.

## 1. Hard Human Approval Gates

| Gate | Trigger Stage | What Must Be Reviewed | Cannot Proceed Until |
|---|---|---|---|
| **Gate A: Argument & Storyboard** | Stage 04 (`04_STORYBOARD`) | `storyboard.md` + `ghost_deck_check.md` (action titles alone tell the full argument) | User approves storyboard & slide count |
| **Gate B1: Creative Direction** | Stage 05 (`05_CREATIVE_DIRECTION`) | `creative-direction.md` (3 project-grounded concepts + `moves.py` anti-repetition check) | User approves creative direction before design-system lock |
| **Gate B2: Visual Direction** | Stage 06 (`06_VISUAL_DIRECTION`) | 3 materially distinct HTML prototypes (`style-a.html`, `style-b.html`, `style-c.html`) + rendered PNGs | User selects 1 visual direction (or approves blend) |
| **Gate C: External Vault Sync** | Stage 10 (`10_OBSIDIAN_SYNC`) | `knowledge_capture_plan.md` diff/preview | User sets `OBSIDIAN_VAULT_PATH` and approves additive notes |

*(During automated smoke tests or explicitly autonomous runs requested by the user, Gates A, B1, and B2 decisions are logged explicitly as `[AUTO-SELECTED FOR TEST]` in `STATUS.md` and `run_log.md`; Gate C NEVER writes to a user's live Obsidian vault without explicit permission.)*

## 2. Automated Stage Gates

| Gate | Script | Pass Criteria |
|---|---|---|
| **Workspace Integrity** | `python -I 03_TOOLS/validation/check_links.py` | 0 broken markdown links or missing reference inputs |
| **Citation & Claim Traceability** | `python 03_TOOLS/validation/validate_citations.py <project_dir>` | Every factual slide/storyboard claim maps to a Source ID in `claim_ledger.md` with status `verified` |
| **OOXML & PPTX Schema** | `python 03_TOOLS/validation/validate_pptx.py <deck.pptx>` | Valid ZIP, valid OOXML schema (`validate.py`), editable text/shapes, no `#` hex or corrupt chart tags |
| **Slide Text & Placeholder Scan** | `python 03_TOOLS/validation/extract_slide_text.py <deck.pptx>` | Speaker notes present, 0 leftover placeholder tokens (`TODO`, `lorem`, `XXX`, `[insert`) |
| **Text Overflow & Bounds Check** | `python 03_TOOLS/validation/check_overflow.py <deck.pptx>` | 0 shapes outside slide canvas bounds, estimated text line-wrap fits within container height |
| **Visual Render & Contact Sheet** | `python 03_TOOLS/rendering/render_slides.py` + `contact_sheet.py` | PDF + all slide PNGs rendered; full-deck contact sheet generated and visually inspected |
| **Creative SVG Check (Optional)** | `python .agents/skills/antialgorithm/scripts/check.py <file.svg>` | Run only when custom SVG illustrations/diagrams are generated; verifies SVG bounds, overlap, contrast, text size |

| **Obsidian Wikilink Check** | `python 03_TOOLS/validation/validate_wikilinks.py <dir>` | No broken relative links, valid YAML frontmatter, wikilinks listed and checked against target scope |

## 3. Content, Design & Technical QA Rubric (Stage 08)

- **Content:** Central thesis clear; action titles pass ghost-deck test; 1 core takeaway per slide; quantitative figures carry units/dates/sources; Conclusions slide ends main deck (References + Appendix after).
- **Design:** Selected visual direction is grounded in the actual subject/audience, recognisably distinct without novelty for its own sake, does not fall back into an unexamined generic template, and creative devices never obscure evidence or navigation; margins ≥ 0.5"; consistent title placement; contrast ≥ 4.5:1; readable font floors (≥ 14 pt body in `visual_narrative`, ≥ 20 pt body in `structured_argument`); zero accent bars under titles or decorative edge stripes; chart data labels styled consistently.
- **Technical:** Zero text overflow or clipping; zero broken images or missing fonts; editable PowerPoint objects (never flattened full-slide screenshots); speaker notes add presenter explanation rather than repeating bullets.
