---
name: create-presentation
description: >-
  Start and execute a new end-to-end presentation project from a raw idea, paper,
  case study, or source files using the 11-stage ICM pipeline (Stages 00-10).
---

# Create Presentation Workflow

Use [`presentation-factory`](../presentation-factory/SKILL.md) to drive a new presentation project from initialization to verified delivery.

## Steps

1. **Initialize Project Workspace (Stage 00):**
   Run from workspace root:
   ```powershell
   .\.venv\Scripts\python.exe 03_TOOLS\generation\new_project.py <project-slug> --title "<Title>" --mode <structured_argument|visual_narrative>
   ```
   Complete `04_PROJECTS/<project-slug>/00_BRIEF/output/presentation_brief.md`.
2. **Ingest Sources (Stage 01):**
   Place original inputs in `01_SOURCE_INGESTION/raw/` untouched, extract content via `03_TOOLS/extraction/extract_all.py`, and write `output/source_inventory.md`.
3. **Research & Claim Ledger (Stage 02):**
   Optionally query Obsidian (`03_TOOLS/shared/obsidian_sync.py search`). Separate facts, interpretations, assumptions, and recommendations in `02_RESEARCH/output/research_dossier.md` and `claim_ledger.md`.
4. **Synthesize & Storyboard (Stages 03–04):**
   Activate [`academic-pptx`](../academic-pptx/SKILL.md). Build `03_SYNTHESIS/output/synthesis_argument.md` and `04_STORYBOARD/output/storyboard.md`. Run ghost-deck check. **Pause at Gate A for approval.**
5. **Creative Direction & Divergence (Stage 05):**
   Activate [`antialgorithm`](../antialgorithm/SKILL.md) (`SKILL.md` + `visuals.md`). Check `.agents/skills/antialgorithm/scripts/moves.py show`, document the obvious default, develop 3 project-grounded creative concepts in `05_CREATIVE_DIRECTION/output/creative-direction.md`, recommend one, and record the chosen move via `moves.py add`. **Pause at Gate B1 for approval.**
6. **Visual Direction & Prototyping (Stage 06):**
   Activate [`ui-ux-pro-max`](../ui-ux-pro-max/SKILL.md) and [`frontend-slides`](../frontend-slides/SKILL.md) using the approved creative direction. Export design tokens (`tokens.json`, `tokens.css`) and generate 3 materially distinct HTML previews (`style-a.html`, `style-b.html`, `style-c.html`) + rendered screenshots. **Pause at Gate B2 for style selection.**
7. **Build & Humanize (Stage 07):**
   Activate [`pptx`](../pptx/SKILL.md) to generate editable `07_BUILD/output/draft_deck.pptx` with native charts/shapes and speaker notes. Activate [`humanizer`](../humanizer/SKILL.md) to refine prose and notes while keeping all figures/citations exact.
8. **QA, Delivery & Knowledge Capture (Stages 08–10):**
   Run Stage 08 validation & rendering tools, visually inspect renders, fix issues, package deliverables in `09_DELIVERY/output/`, and stage Stage 10 Obsidian notes (`10_OBSIDIAN_SYNC/output/`).
9. **Verify:**
   Run `.\.venv\Scripts\python.exe 03_TOOLS\shared\project_status.py 04_PROJECTS/<project-slug>` and confirm `STATUS.md` reflects completed stages and passing `check.md` files.
