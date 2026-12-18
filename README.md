---
title: Presentation Production System
layer: L0
role: human-guide
status: active
description: Overview, installation, and step-by-step usage guide for creating, resuming, auditing, and converting presentations.
---

# Presentation Production System

A self-contained, reusable **ICM (Interpretable Context Methodology)** workspace for producing evidence-backed, visually crafted, fully editable `.pptx` presentations from raw ideas, papers, business cases, documents, spreadsheets, or legacy decks.

## Quick Start

### 1. Environment Setup (First Run)

```powershell
# Create isolated Python 3.12 virtual environment and install dependencies
uv venv .venv --python 3.12
uv pip install --python .venv\Scripts\python.exe -r 03_TOOLS\requirements.txt

# Install Node.js dependencies for pptxgenjs and icon rasterization
npm --prefix 03_TOOLS install

# Verify environment & dependencies
.\.venv\Scripts\python.exe 03_TOOLS\shared\env_check.py
```

### 2. Optional Obsidian Second Brain Configuration

Copy `.env.example` to `.env` and set `OBSIDIAN_VAULT_PATH` to your persistent Obsidian vault directory (keep it separate from this workspace root):

```ini
OBSIDIAN_VAULT_PATH=D:\Path\To\Your\ObsidianVault
```

See [Obsidian Integration Guide](00_SYSTEM/OBSIDIAN_CONFIG.md) for safe discovery, taxonomy, and non-destructive sync rules.

## How to Start a New Presentation

1. Invoke `/create-presentation` in Antigravity (or run the generator script directly):
   ```powershell
   .\.venv\Scripts\python.exe 03_TOOLS\generation\new_project.py <project-slug> --title "Deck Title" --mode visual_narrative
   ```
   *(Use `--mode structured_argument` for academic papers, thesis defenses, or analytical research briefings.)*
2. Follow the stage contracts inside `04_PROJECTS/<project-slug>/` in order (`00_BRIEF` -> `10_OBSIDIAN_SYNC`), pausing at:
   - **Gate A (Stage 04):** Storyboard & Ghost-Deck approval
   - **Gate B1 (Stage 05):** Antialgorithm Creative Direction approval
   - **Gate B2 (Stage 06):** Visual Direction (3 HTML prototypes) selection
   - **Gate C (Stage 10):** External Obsidian sync approval

## How to Resume an Existing Presentation

1. Invoke `/resume-presentation` or run:
   ```powershell
   .\.venv\Scripts\python.exe 03_TOOLS\shared\project_status.py 04_PROJECTS/<project-slug>
   ```
2. Read `04_PROJECTS/<project-slug>/STATUS.md` and open the active stage's `CONTEXT.md`.
3. Continue directly from that stage without re-running prior passing stages.

## Workspace Map

- [`AGENTS.md`](AGENTS.md) — Concise agent entry router
- [`00_SYSTEM/`](00_SYSTEM/CONTEXT.md) — System architecture, skill registry, workflow map, quality gates, dependencies
- [`01_TEMPLATES/`](01_TEMPLATES/CONTEXT.md) — Blank templates copied into projects
- [`02_REFERENCE_LIBRARY/`](02_REFERENCE_LIBRARY/CONTEXT.md) — Stable storytelling, design, slide, chart, and citation standards
- [`03_TOOLS/`](03_TOOLS/CONTEXT.md) — Extraction, rendering, validation, and generation tools + `vendor/` upstream repos
- [`04_PROJECTS/`](04_PROJECTS/CONTEXT.md) — Record library of presentation projects + `_PROJECT_TEMPLATE/`
- [`05_ARCHIVE/`](05_ARCHIVE/CONTEXT.md) — Archived drafts and retired projects
