---
title: Presentation Quality Assurance Checklist Template
type: template
stage: 08_QUALITY_ASSURANCE
description: Structured Content, Design, and Technical QA checklist with severity ratings and remediation tracking.
---

# Quality Assurance Report: {Project Title}

- **Target Deck:** `{path to .pptx}`
- **Renders Directory:** `{path to renders/}`
- **Contact Sheet:** `{path to contact_sheet.jpg}`
- **Overall Verdict:** `{PASS | FAIL}`

## 1. Automated Gate Outputs

| Check | Tool | Result | Notes |
|---|---|---|---|
| OOXML Schema & Integrity | `validate_pptx.py` | `{PASS/FAIL}` | `{summary}` |
| Slide Text & Placeholder Scan | `extract_slide_text.py` | `{PASS/FAIL}` | `{summary}` |
| Text Overflow & Canvas Bounds | `check_overflow.py` | `{PASS/FAIL}` | `{summary}` |
| Citation & Claim Traceability | `validate_citations.py` | `{PASS/FAIL}` | `{summary}` |
| Render & Contact Sheet | `render_slides.py` + `contact_sheet.py` | `{PASS/FAIL}` | `{slide count}` |

## 2. Three-Axis Inspection Checklist

### Content
- [ ] Central thesis and argument quality clear
- [ ] Ghost-deck test passes (action titles alone tell the story)
- [ ] Logical MECE / SCR sequencing without abrupt jumps
- [ ] Every statistic/quote accurately matches `claim_ledger.md`
- [ ] In-slide citations and full References slide complete
- [ ] Conclusions slide closes main deck clearly (no empty "Thank You")

### Design
- [ ] Selected visual direction is grounded in the actual subject and audience
- [ ] Design is recognisably distinct without relying on novelty for its own sake
- [ ] Deck does not fall back into an unexamined generic template
- [ ] Creative devices do not obscure evidence, data, or navigation
- [ ] Visual language is coherent across the deck while allowing purposeful layout variation
- [ ] Typography hierarchy consistent; meets mode floor (`>= 20pt` academic / `>= 14pt` narrative)
- [ ] Alignment and `>= 0.5"` margins respected across all slides
- [ ] Contrast >= 4.5:1; no low-contrast labels or icons
- [ ] Zero decorative title underlines or edge-bar filler
- [ ] Charts readable with direct focal annotations and consistent labels
- [ ] Spacing balanced; no cramped blocks or awkward voids

### Technical
- [ ] Zero text overflow, clipping, or broken words/units
- [ ] All images crisp and properly proportioned (no distortion)
- [ ] All slides, text, shapes, and charts remain editable PowerPoint objects
- [ ] Substantive speaker notes present on every slide

## 3. Defects Found & Remediation Log

| ID | Severity (`Critical/Major/Minor`) | Slide | Finding | Fix Applied | Re-Verified |
|---|---|---|---|---|---|
| `QA-01` | `{Severity}` | `{#}` | `{description}` | `{fix}` | `{yes/no}` |
