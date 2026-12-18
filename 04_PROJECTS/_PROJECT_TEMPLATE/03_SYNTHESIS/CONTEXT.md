# 03_SYNTHESIS — Formulate thesis and MECE narrative

**Purpose:** Apply `academic-pptx` narrative discipline to select the central question, thesis, narrative spine (SCR / Pyramid / Funnel+Answer / Answer-First), MECE pillars, counterarguments, and recommendations.

## Inputs
- Working (this run): `../00_BRIEF/output/presentation_brief.md`
- Working (this run): `../02_RESEARCH/output/claim_ledger.md`
- Reference (every run): `../../../01_TEMPLATES/synthesis-argument.md`
- Reference (every run): `../../../01_TEMPLATES/narrative-outline.md`
- Reference (every run): `../../../02_REFERENCE_LIBRARY/storytelling-frameworks/argument-structures.md`

Do NOT load: raw documents in `01_SOURCE_INGESTION/raw/` or Stage 05–06 design/build templates.

## Process
1. Load `.agents/skills/academic-pptx/SKILL.md` and `content_guidelines.md`.
2. Define Central Question, Main Thesis, MECE Supporting Pillars (linked to `CLM-XX` IDs), Counterarguments/Limitations, and Implications/Recommendations in `output/synthesis_argument.md`.
3. Draft the section-level slide budget and arc in `output/narrative_outline.md`.

## Outputs
- `synthesis_argument.md` -> `output/`
- `narrative_outline.md` -> `output/`

## Check
Verify central question, thesis, MECE pillar independence, and logical flow without gaps before advancing to slide storyboarding. Write `output/check.md` (`pass` or `fail: <reason>`).

## Next Stage
Proceed to [`../04_STORYBOARD/CONTEXT.md`](../04_STORYBOARD/CONTEXT.md).
