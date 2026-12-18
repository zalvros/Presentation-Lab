# 04_STORYBOARD — Slide-by-slide blueprint and Ghost-Deck Gate

**Purpose:** Produce a complete slide-by-slide storyboard with action titles, evidence links, visual specs, and speaker-note requirements, and pass the Ghost-Deck Test + Human Gate A.

## Inputs
- Working (this run): `../03_SYNTHESIS/output/synthesis_argument.md`
- Working (this run): `../03_SYNTHESIS/output/narrative_outline.md`
- Working (this run): `../02_RESEARCH/output/claim_ledger.md`
- Reference (every run): `../../../01_TEMPLATES/storyboard.md`
- Reference (every run): `../../../02_REFERENCE_LIBRARY/storytelling-frameworks/argument-structures.md`

Do NOT load: Stage 05 HTML code or Stage 06 pptxgenjs scripts.

## Process
1. Instantiate `storyboard.md` into `output/storyboard.md`. Every slide must specify all 9 required fields (number, action title, takeaway, purpose, supporting arguments, evidence, proposed visual, source refs, speaker-note requirements).
2. Extract all slide action titles in sequence into `output/ghost_deck_check.md` and verify that reading titles alone conveys the entire argument.
3. Run `.\.venv\Scripts\python.exe 03_TOOLS/validation/validate_citations.py 04_PROJECTS/<slug>` to verify storyboard `CLM-XX`/`SRC-XX` links.
4. **GATE A:** Present `output/storyboard.md` and `output/ghost_deck_check.md` to the user for approval (or log `[AUTO-SELECTED FOR TEST]` if running an automated smoke test).

## Outputs
- `storyboard.md` -> `output/`
- `ghost_deck_check.md` -> `output/`
- `check.md` -> `output/`

## Check
Human approval of Gate A recorded in `../STATUS.md` (`gate_a_storyboard: approved`) AND `validate_citations.py` passes (`pass` in `output/check.md`).

## Next Stage
Proceed to [`../05_CREATIVE_DIRECTION/CONTEXT.md`](../05_CREATIVE_DIRECTION/CONTEXT.md).
