# 09_DELIVERY — Package clean final deliverables

**Purpose:** Assemble the verified, clean final deliverable bundle in `09_DELIVERY/output/`, strictly separated from intermediate working scripts, logs, and temporary renders.

## Inputs
- Working (this run): `../07_BUILD/output/draft_deck.pptx`
- Working (this run): `../07_BUILD/output/speaker_notes.md`
- Working (this run): `../08_QUALITY_ASSURANCE/output/preview.pdf`
- Working (this run): `../08_QUALITY_ASSURANCE/output/qa_report.md`
- Working (this run): `../08_QUALITY_ASSURANCE/output/check.md`
- Working (this run): `../04_STORYBOARD/output/storyboard.md`
- Working (this run): `../02_RESEARCH/output/claim_ledger.md`
- Working (this run): `../05_CREATIVE_DIRECTION/output/creative-direction.md`
- Working (this run): `../06_VISUAL_DIRECTION/output/design_direction.md`

Do NOT load: Stage 01 raw files or Stage 07 source scripts into `output/`.

## Process
1. Verify `../08_QUALITY_ASSURANCE/output/check.md` reads `pass`. Stop if not `pass`.
2. Copy clean deliverables into `output/`:
   - `<slug>.pptx` (editable PowerPoint)
   - `<slug>.pdf` (PDF preview)
   - `speaker_notes.md`
   - `storyboard.md`
   - `source_ledger.md` (clean copy of `claim_ledger.md`)
   - `design_spec.md` (clean copy of `design_direction.md` + `tokens.json`)
   - `qa_report.md`
3. Update `../CONTEXT.md` (`status: delivered`), `../STATUS.md`, and `../run_log.md`.

## Outputs
- `<slug>.pptx` -> `output/`
- `<slug>.pdf` -> `output/`
- `speaker_notes.md`, `storyboard.md`, `source_ledger.md`, `design_spec.md`, `qa_report.md` -> `output/`

## Check
All 7 required deliverables exist in `output/`, `<slug>.pptx` passes `validate_pptx.py`, and no build scripts or temp files appear inside `output/`. Write `output/check.md`.

## Next Stage
Proceed to [`../10_OBSIDIAN_SYNC/CONTEXT.md`](../10_OBSIDIAN_SYNC/CONTEXT.md).
