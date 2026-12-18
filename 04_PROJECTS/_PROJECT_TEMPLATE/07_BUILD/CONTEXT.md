# 07_BUILD — Produce editable PPTX and refine prose

**Purpose:** Engineer the editable 16:9 PowerPoint presentation using `pptx` (`pptxgenjs` + `apply_theme.js`), write substantive speaker notes, and apply `humanizer` to natural-language copy without altering data or citations.

## Inputs
- Working (this run): `../04_STORYBOARD/output/storyboard.md`
- Working (this run): `../06_VISUAL_DIRECTION/output/design_direction.md`
- Working (this run): `../06_VISUAL_DIRECTION/output/tokens.json`
- Working (this run): `../02_RESEARCH/output/claim_ledger.md`
- Reference (every run): `../../../01_TEMPLATES/speaker-notes.md`
- Reference (every run): `../../../02_REFERENCE_LIBRARY/slide-patterns/pptxgenjs-layouts.md`
- Reference (every run): `../../../02_REFERENCE_LIBRARY/chart-patterns/native-charts-and-annotations.md`

Do NOT load: Stage 01 raw inputs or unchosen HTML previews.

## Process
1. Read `.agents/skills/pptx/SKILL.md` and `.agents/skills/humanizer/SKILL.md`.
2. Draft slide copy and `output/speaker_notes.md`, then apply `humanizer` rules to headlines, body copy, executive summaries, transitions, and speaker notes while strictly preserving every number, unit, date, quote, citation, and conclusion. Log refinements in `output/humanizer_log.md`.
3. Write `src/build_deck.js` using `pptxgenjs` (`LAYOUT_WIDE` 13.333"x7.5", `defineSlideMaster()`, `addSection()`, `isTextBox: true`, native `addChart()`, rasterized `react-icons` PNGs if `visual_narrative`, `slide.addNotes()`, and `applyTheme()`).
4. Execute `node 04_PROJECTS/<slug>/07_BUILD/src/build_deck.js` and validate with `.\.venv\Scripts\python.exe 03_TOOLS/validation/validate_pptx.py 04_PROJECTS/<slug>/07_BUILD/output/draft_deck.pptx`.

## Outputs
- `src/build_deck.js`
- `draft_deck.pptx` -> `output/`
- `speaker_notes.md` -> `output/`
- `humanizer_log.md` -> `output/`

## Check
`validate_pptx.py` exits `0` and all slides contain editable native text, shapes, charts (where applicable), citations, and non-trivial speaker notes. Write `output/check.md`.

## Next Stage
Proceed to [`../08_QUALITY_ASSURANCE/CONTEXT.md`](../08_QUALITY_ASSURANCE/CONTEXT.md).
