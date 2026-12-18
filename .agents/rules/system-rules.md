---
description: Core ICM architecture, context scoping, stage gate, and workspace hygiene rules.
---

# System Rules

1. **Follow ICM Context Scoping:** At every stage, read only the active stage's `CONTEXT.md` (L2), its explicitly listed `Inputs`, and the specific referenced L3/L4 files. Do not bulk-load unrelated projects, other stage folders, or raw vendor repos.
2. **Instantiate From Templates:** Create new presentations only via `03_TOOLS/generation/new_project.py` (copying `04_PROJECTS/_PROJECT_TEMPLATE/`) and copy artifact templates from `01_TEMPLATES/`. Never invent ad-hoc project trees.
3. **Preserve Original Inputs:** Never overwrite, rename, or edit files inside `01_SOURCE_INGESTION/raw/`. Extract derived text into `01_SOURCE_INGESTION/output/`.
4. **Enforce Sequential Gates:** Never advance past Stage 04 (Storyboard + Ghost-Deck), Stage 05 (Creative Direction), or Stage 06 (3-Option Visual Direction) without explicit approval recorded in `STATUS.md`. Never skip automated checks (`check.md`).
5. **Respect Skill Precedence & Separation:** Route multi-stage work through `presentation-factory`. Do not let skills duplicate work or bypass another skill's responsibility.
6. **Keep Obsidian Separate:** Never create a nested `.obsidian` vault inside `04_PROJECTS/`. Never write to `OBSIDIAN_VAULT_PATH` without explicit user approval and additive-only updates.
7. **State Truthfully:** Never claim a check passed or a skill executed unless its script/procedure actually ran and succeeded. Record host limitations and fallbacks explicitly.
