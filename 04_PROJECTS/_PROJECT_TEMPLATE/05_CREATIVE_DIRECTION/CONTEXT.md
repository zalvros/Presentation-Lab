# 05_CREATIVE_DIRECTION — Diverge from generic visual defaults (Gate B1)

**Purpose:** Invoke `antialgorithm` after storyboard approval and before locking the design system to develop three materially distinct, project-grounded creative directions.

## Inputs
- Working (this run): `../00_BRIEF/output/presentation_brief.md`
- Working (this run): `../01_SOURCE_INGESTION/output/source_inventory.md`
- Working (this run): `../02_RESEARCH/output/research_dossier.md`
- Working (this run): `../04_STORYBOARD/output/storyboard.md`
- Reference (every run): `../../../01_TEMPLATES/creative-direction.md`
- Reference (every run): `../../../.agents/skills/antialgorithm/SKILL.md`
- Reference (every run): `../../../.agents/skills/antialgorithm/visuals.md`

Do NOT load: Stage 06 HTML prototypes, Stage 07 build scripts, or unrelated projects.

## Process
1. Read `.agents/skills/antialgorithm/SKILL.md` and `visuals.md` in full.
2. Run `.\.venv\Scripts\python.exe .agents\skills\antialgorithm\scripts\moves.py show` (with `ANTIALGORITHM_HISTORY=03_TOOLS\shared\antialgorithm_history.jsonl` inside sandboxed runs) to inspect recent creative moves.
3. Document the obvious/default visual treatment (internal baseline—do not auto-select it).
4. Extract real visual clues from the brief, sources, and storyboard (never invent cultural/historical settings). Only run `scripts/seed.py visual` if the brief lacks sufficient context.
5. Copy `creative-direction.md` to `output/creative-direction.md`, develop 3 materially distinct concepts (differing in visual logic, composition, storytelling device, or evidence framing—not just palette), compare them, and write `output/decision_record.md` recommending one route.
6. Respect `structured_argument` mode, brand constraints, accessibility, and PPTX editability above novelty.
7. **GATE B1:** Get human approval (or log `[AUTO-SELECTED FOR TEST]` in smoke tests), then record the chosen move: `.\.venv\Scripts\python.exe .agents\skills\antialgorithm\scripts\moves.py add "<move summary>"`.

## Outputs
- `creative-direction.md` -> `output/`
- `decision_record.md` -> `output/`
- `check.md` -> `output/`

## Check
`output/creative-direction.md` documents the default baseline, 3 materially distinct grounded concepts, `moves.py` check/record, and Gate B1 approval in `../STATUS.md` (`gate_b1_creative_direction: approved`). Write `output/check.md`.

## Next Stage
Proceed to [`../06_VISUAL_DIRECTION/CONTEXT.md`](../06_VISUAL_DIRECTION/CONTEXT.md).
