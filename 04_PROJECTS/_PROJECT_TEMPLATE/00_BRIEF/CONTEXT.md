# 00_BRIEF — Capture project scope and mode

**Purpose:** Capture topic, objective, audience, presentation type, mode (`structured_argument` vs `visual_narrative`), density, slide count, duration, format, constraints, materials, and visual preferences.

## Inputs
- Reference (every run): `../../../01_TEMPLATES/presentation-brief.md`
- Reference (every run): `../../../02_REFERENCE_LIBRARY/design-systems/design-tokens-and-modes.md`

Do NOT load: other projects, downstream stages, or upstream vendor repositories.

## Process
1. Copy `presentation-brief.md` to `output/presentation_brief.md`.
2. Populate all required brief parameters; determine `presentation_mode` (`structured_argument` or `visual_narrative`) and `density_mode` (`low_speaker_led` or `high_reading_first`).
3. Record explicit assumptions for any non-critical missing fields.
4. Update `../CONTEXT.md` frontmatter and `../STATUS.md`.

## Outputs
- `presentation_brief.md` -> `output/`

## Check
Verify `output/presentation_brief.md` contains zero unfilled `{...}` placeholders and explicitly declares `Presentation Mode` and `Density Mode`. Write `output/check.md` (`pass` or `fail: <reason>`).

## Next Stage
Proceed to [`../01_SOURCE_INGESTION/CONTEXT.md`](../01_SOURCE_INGESTION/CONTEXT.md).
