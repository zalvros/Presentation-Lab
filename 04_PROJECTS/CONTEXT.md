---
title: Projects Record Library
layer: L1
role: catalog
status: active
description: Record library of presentation projects instantiated from _PROJECT_TEMPLATE.
---

# Presentation Projects (`04_PROJECTS/`)

Every presentation project lives in its own folder under `04_PROJECTS/<project-slug>/`, created strictly by copying [`_PROJECT_TEMPLATE/`](_PROJECT_TEMPLATE/CONTEXT.md) via `03_TOOLS/generation/new_project.py`.

See generated index: [`_index.md`](_index.md)

## Record Lifecycle

`briefed -> ingesting -> researching -> synthesizing -> storyboarding -> designing -> building -> qa -> delivered -> synced` (or `archived`).

## Creating & Inspecting Projects

```powershell
# Create a new project
.\.venv\Scripts\python.exe 03_TOOLS\generation\new_project.py <project-slug> --title "<Title>" --mode <structured_argument|visual_narrative>

# Check project status & active stage
.\.venv\Scripts\python.exe 03_TOOLS\shared\project_status.py 04_PROJECTS/<project-slug>

# Rebuild _index.md files
.\.venv\Scripts\python.exe 03_TOOLS\shared\update_indexes.py
```
