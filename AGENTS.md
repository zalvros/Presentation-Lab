# Presentation Production System

An ICM-architected workspace that turns raw ideas, papers, datasets, or existing decks into verified, visually designed, editable PowerPoint presentations (`.pptx`).

## Where Things Live

| Folder / File | Purpose |
|---|---|
| [`00_SYSTEM/CONTEXT.md`](00_SYSTEM/CONTEXT.md) | L1 pipeline map, skill registry, quality gates, dependencies, Obsidian rules |
| [`.agents/skills/presentation-factory/SKILL.md`](.agents/skills/presentation-factory/SKILL.md) | Central orchestrator skill (new, resume, revise, audit, convert, Obsidian reuse) |
| [`.agents/rules/`](.agents/rules/system-rules.md) | Always-on operational, research, design, and presentation QA rules |
| [`01_TEMPLATES/`](01_TEMPLATES/CONTEXT.md) | Blank copyable templates for briefs, ledgers, storyboards, notes, QA |
| [`02_REFERENCE_LIBRARY/`](02_REFERENCE_LIBRARY/CONTEXT.md) | Stable factory knowledge (frameworks, slide/chart patterns, citations, design modes) |
| [`03_TOOLS/CONTEXT.md`](03_TOOLS/CONTEXT.md) | Python & Node CLI utilities (extraction, rendering, validation, generation) |
| [`04_PROJECTS/`](04_PROJECTS/CONTEXT.md) | Active and completed presentations (each instantiated from `_PROJECT_TEMPLATE`) |
| [`05_ARCHIVE/CONTEXT.md`](05_ARCHIVE/CONTEXT.md) | Retired projects and superseded drafts |

## Route by Task

| If you need to... | Go to |
|---|---|
| Start a new presentation | Run `/create-presentation` or read [`04_PROJECTS/CONTEXT.md`](04_PROJECTS/CONTEXT.md) |
| Resume an incomplete project | Run `/resume-presentation` -> read project `STATUS.md` |
| Revise an existing project | Run `/revise-presentation` -> edit earliest impacted stage, re-run QA |
| Audit any `.pptx` deck | Run `/audit-presentation` -> run `03_TOOLS/validation/` & visual QA |
| Convert or upgrade an existing deck | Run `/convert-existing-deck` -> ingest via Stage 01 |
| Configure or sync Obsidian vault | Read [`00_SYSTEM/OBSIDIAN_CONFIG.md`](00_SYSTEM/OBSIDIAN_CONFIG.md) |

## Non-Negotiable Rules

1. **Load only the active stage contract** (`04_PROJECTS/<project>/NN_*/CONTEXT.md`) and its named `Inputs`. Never bulk-load unrelated projects or non-adjacent stages.
2. **Never invent facts, statistics, or sources.** Every factual claim maps to Stage 02 `claim_ledger.md`.
3. **Never skip approval gates** (Stage 04 Storyboard + Ghost-Deck; Stage 05 Creative Direction; Stage 06 3-Option Visual Direction; Stage 10 external Obsidian writes).
4. **Deliver editable PowerPoint objects**, never flattened full-slide screenshots.
