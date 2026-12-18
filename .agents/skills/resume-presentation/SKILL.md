---
name: resume-presentation
description: >-
  Resume an existing incomplete or interrupted presentation project by inspecting
  on-disk STATUS.md, stage outputs, and check.md verdicts without reloading old context.
---

# Resume Presentation Workflow

Resume any project under `04_PROJECTS/` strictly from its on-disk ICM state.

## Steps

1. **Locate Project & Inspect State:**
   Run from workspace root:
   ```powershell
   .\.venv\Scripts\python.exe 03_TOOLS\shared\project_status.py 04_PROJECTS/<project-slug>
   ```
   (If `<project-slug>` is omitted by the user, check `04_PROJECTS/_index.md` first.)
2. **Read Entry State Only:**
   Read `04_PROJECTS/<project-slug>/STATUS.md` and `04_PROJECTS/<project-slug>/CONTEXT.md`. Do NOT load earlier raw sources or unrelated stage directories.
3. **Determine Active Stage:**
   Find the first stage whose `output/` is missing required artifacts, whose `check.md` does not begin with `pass`, or which is waiting at a Human Gate (`Gate A`, `Gate B`, `Gate C`).
4. **Execute Active Stage Contract:**
   Open `04_PROJECTS/<project-slug>/<NN_STAGE>/CONTEXT.md`, load ONLY its declared `Inputs`, execute its `Process` via [`presentation-factory`](../presentation-factory/SKILL.md), and run its `Check`.
5. **Update Persistent State:**
   Update `STATUS.md`, append an entry to `run_log.md`, and refresh `04_PROJECTS/_index.md` via `03_TOOLS/shared/update_indexes.py`.
