# 06_VISUAL_DIRECTION — Design tokens and 3 HTML previews (Gate B2)

**Purpose:** Establish mode-appropriate design tokens using `ui-ux-pro-max` grounded in the approved Stage 05 creative direction, generate 3 materially distinct `1920x1080` HTML visual prototypes using `frontend-slides`, capture screenshots, and secure Gate B2 approval for 1 direction.

## Inputs
- Working (this run): `../00_BRIEF/output/presentation_brief.md`
- Working (this run): `../04_STORYBOARD/output/storyboard.md`
- Working (this run): `../05_CREATIVE_DIRECTION/output/creative-direction.md`
- Working (this run): `../05_CREATIVE_DIRECTION/output/decision_record.md`
- Reference (every run): `../../../01_TEMPLATES/design-direction.md`
- Reference (every run): `../../../02_REFERENCE_LIBRARY/design-systems/design-tokens-and-modes.md`

Do NOT load: Stage 01 raw files or Stage 02 research dossier.

## Process
1. Read `.agents/skills/ui-ux-pro-max/SKILL.md` and `.agents/skills/frontend-slides/SKILL.md` (including `viewport-base.css`, `STYLE_PRESETS.md`, and `bold-template-pack/selection-index.json`).
2. Run `.\.venv\Scripts\python.exe .agents\skills\ui-ux-pro-max\scripts\search.py "<query>" --design-system --persist --tokens dtcg -p "<Project Name>" --output-dir "04_PROJECTS/<slug>/06_VISUAL_DIRECTION/output"`.
3. Generate 3 materially distinct HTML prototypes in `output/previews/style-a.html`, `style-b.html`, and `style-c.html` (not merely recolored versions of one template), each demonstrating: Title slide, Analytical slide, Data-heavy slide, Section divider, and Conclusion slide.
4. Capture headless Chrome screenshots of the previews via `03_TOOLS/rendering/render_html_preview.py` and document options in `output/design_direction.md`.
5. **GATE B2:** Present previews to the user, record selected direction, and lock `output/tokens.json` (12-slot `apply_theme.js` + font schema) and `output/tokens.css`.

## Outputs
- `design_direction.md` -> `output/`
- `tokens.json` -> `output/`
- `tokens.css` -> `output/`
- `previews/` -> `output/`

## Check
All 3 HTML prototypes render cleanly at 1920x1080, Gate B2 selection is recorded in `../STATUS.md` (`gate_b2_visual_direction: approved`), and `output/tokens.json` validates against the 12-slot 6-hex schema. Write `output/check.md`.

## Next Stage
Proceed to [`../07_BUILD/CONTEXT.md`](../07_BUILD/CONTEXT.md).
