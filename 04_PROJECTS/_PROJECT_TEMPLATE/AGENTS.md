# Project: {Project Title}

This folder is an isolated 11-stage ICM presentation pipeline.

## Route by State

1. Check [`STATUS.md`](STATUS.md) to see completed stages, active blockers, and the next stage to run.
2. Open ONLY the active stage's `CONTEXT.md` (listed in [`CONTEXT.md`](CONTEXT.md)).
3. Load ONLY the files listed under that stage's `## Inputs`. Never slurp all stages at once.

## Global Rules

- Original files in `01_SOURCE_INGESTION/raw/` are immutable.
- Stop at Gate A (`04_STORYBOARD`), Gate B1 (`05_CREATIVE_DIRECTION`), Gate B2 (`06_VISUAL_DIRECTION`), and Gate C (`10_OBSIDIAN_SYNC`).
- Update [`STATUS.md`](STATUS.md) and [`run_log.md`](run_log.md) after finishing each stage.
