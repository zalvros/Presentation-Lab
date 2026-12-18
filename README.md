---
title: Presentation Production System
layer: L0
role: human-guide
status: active
description: Overview, installation, and step-by-step usage guide for creating, resuming, auditing, and converting presentations.
---

# Presentation Production System

An AI-assisted, **ICM (Interpretable Context Methodology)** workspace for turning raw ideas, research papers, business case studies, spreadsheets, or existing decks into evidence-backed, visually crafted, **editable PowerPoint (`.pptx`)** presentations.

Instead of dumping everything into one massive prompt, the workspace organizes work into an **11-stage pipeline (`00_BRIEF` → `10_OBSIDIAN_SYNC`)** with strict source traceability, human approval gates, HTML visual prototyping, prose humanization, and automated OOXML + overflow QA.

---

## Why This Structure Works

- **Context-Isolated Stages (ICM):** Each stage loads only its own `CONTEXT.md` contract and named inputs, keeping token usage low and outputs predictable.
- **Evidence First:** Every factual claim is logged in `claim_ledger.md` and traced back to immutable source files in `raw/`.
- **Anti-Generic Visual Design:** Divergent creative exploration (`antialgorithm`) and 3 live `1920×1080` HTML prototypes (`ui-ux-pro-max` + `frontend-slides`) happen *before* locking PowerPoint styling.
- **Editable Native `.pptx` Output:** Slides are generated with `pptxgenjs` using native shapes, charts, tables, and speaker notes—never flattened full-slide screenshots.
- **Automated Quality Assurance:** Validates OOXML schema integrity, text overflow, canvas bounds, placeholder leaks, citation traceability, and rendered slide PNGs.
- **Optional Obsidian Second Brain:** Searches your external Obsidian vault before research and stages distilled atomic notes after delivery (additive-only, approval-gated).

---

## Quick Start

### 1. Prerequisites
- **Python 3.12** (recommended via [`uv`](https://docs.astral.sh/uv/))
- **Node.js & npm** (for `pptxgenjs`, `react-icons`, `sharp`)
- **Slide Rendering:** Microsoft PowerPoint (Windows COM) *or* LibreOffice (`soffice`)
- **HTML Prototype Screenshots:** Google Chrome or Microsoft Edge

### 2. Install Dependencies

Run from the repository root:

```powershell
# Python environment
uv venv .venv --python 3.12
uv pip install --python .venv\Scripts\python.exe -r 03_TOOLS\requirements.txt

# Node.js dependencies
npm --prefix 03_TOOLS install

# Verify environment & installed tools
.\.venv\Scripts\python.exe 03_TOOLS\shared\env_check.py
```

*(On macOS/Linux, replace `.\.venv\Scripts\python.exe` with `.venv/bin/python`.)*

### 3. Optional: Connect an Obsidian Vault

Keep your Obsidian vault **separate** from this workspace:

```powershell
copy .env.example .env
```

Edit `.env` and set:

```ini
OBSIDIAN_VAULT_PATH=/path/to/your/ObsidianVault
```

See [Obsidian Integration Guide](00_SYSTEM/OBSIDIAN_CONFIG.md) for search and additive-sync rules.

---

## Slash-Command Workflows

Open this folder as an Antigravity workspace and invoke any workflow directly:

| Command | Purpose |
|---|---|
| `/create-presentation` | Run a full Stages `00`–`10` build from a raw idea, paper, or data files |
| `/resume-presentation` | Inspect `STATUS.md` and continue an interrupted project from the earliest incomplete stage |
| `/revise-presentation` | Apply targeted edits at the earliest impacted stage and re-run downstream QA |
| `/audit-presentation` | Validate any `.pptx` across OOXML schema, overflow, citations, and rendered visuals |
| `/convert-existing-deck` | Ingest an existing `.pptx`/`.pdf`, upgrade its narrative and design, and emit an editable `.pptx` |

Or initialize a project manually via CLI:

```powershell
.\.venv\Scripts\python.exe 03_TOOLS\generation\new_project.py <project-slug> --title "Deck Title" --mode visual_narrative
```

*(Use `--mode structured_argument` for academic papers, thesis defenses, or executive analytical briefings.)*

---

## The 11-Stage Pipeline & Approval Gates

| Stage | Folder | What Happens | Gate |
|---|---|---|---|
| **00** | `00_BRIEF` | Capture audience, mode, density, slide target, and assumptions | Automated check |
| **01** | `01_SOURCE_INGESTION` | Hash & extract `.pdf`, `.docx`, `.pptx`, `.xlsx`, `.csv` (keep `raw/` untouched) | Automated check |
| **02** | `02_RESEARCH` | Optional Obsidian lookup + separate facts, interpretations, and assumptions in `claim_ledger.md` | Automated check |
| **03** | `03_SYNTHESIS` | Build thesis and MECE / SCR / Pyramid narrative spine | Automated check |
| **04** | `04_STORYBOARD` | Draft slide-by-slide storyboard and pass the ghost-deck test | **Gate A (Human)** |
| **05** | `05_CREATIVE_DIRECTION` | Derive 3 project-grounded creative concepts (`antialgorithm`) | **Gate B1 (Human)** |
| **06** | `06_VISUAL_DIRECTION` | Export design tokens + render 3 distinct `1920×1080` HTML/PNG prototypes | **Gate B2 (Human)** |
| **07** | `07_BUILD` | Generate editable `.pptx` + speaker notes (`pptx`), then polish prose (`humanizer`) | Automated check |
| **08** | `08_QUALITY_ASSURANCE` | Run OOXML, overflow, citation, and contact-sheet visual QA | Automated check |
| **09** | `09_DELIVERY` | Package clean `.pptx`, `.pdf`, notes, ledger, and QA report + update `STATUS.md` | Automated check |
| **10** | `10_OBSIDIAN_SYNC` | Stage atomic concept/source notes and validate `[[Wikilinks]]` | **Gate C (Human)** |

---

## Workspace Structure

```text
.
├── AGENTS.md                  # Concise agent entry router (L0)
├── GEMINI.md                  # Agent rule pointer
├── .env.example               # Optional Obsidian & runtime configuration template
├── .agents/
│   ├── rules/                 # Always-on guardrails (system, research, design, QA)
│   └── skills/                # 13 workflow & specialist skills (pptx, academic-pptx, etc.)
├── 00_SYSTEM/                 # Pipeline architecture, workflow map, quality gates, dependencies
├── 01_TEMPLATES/              # Blank copyable templates for briefs, ledgers, storyboards, QA
├── 02_REFERENCE_LIBRARY/      # Storytelling frameworks, slide/chart patterns, citation rules
├── 03_TOOLS/                  # Python & Node CLI utilities + vendored upstream skills
├── 04_PROJECTS/
│   └── _PROJECT_TEMPLATE/     # 11-stage scaffold copied for each new presentation
└── 05_ARCHIVE/                # Retired projects and superseded drafts
```

---

## Included Specialist Skills & Upstream Credits

This system orchestrates skills adapted from and integrated with the following upstream open-source projects (pinned in [`03_TOOLS/vendor/`](03_TOOLS/CONTEXT.md) and documented in [`00_SYSTEM/DEPENDENCIES.md`](00_SYSTEM/DEPENDENCIES.md)):

- `icm-architect` — Interpretable Context Methodology (`RinDig/icm-architect`)
- `academic-pptx` — Evidence-driven academic & executive slide structuring (`Gabberflast/academic-pptx-skill`)
- `antialgorithm` — Creative divergence & anti-cliché tracking (`mankidev/antialgorithm`)
- `ui-ux-pro-max` — Design tokens, palettes, and typography intelligence (`nextlevelbuilder/ui-ux-pro-max-skill`)
- `frontend-slides` — HTML/CSS presentation prototyping (`zarazhangrui/frontend-slides`)
- `pptx` — Editable OOXML / `pptxgenjs` generation & schema validation (`anthropics/skills`)
- `humanizer` — Removing AI prose tells while preserving exact figures and citations (`blader/humanizer`)

---

## Deep-Dive Documentation

- [`AGENTS.md`](AGENTS.md) — Agent entry routing & non-negotiable rules
- [`00_SYSTEM/ARCHITECTURE.md`](00_SYSTEM/ARCHITECTURE.md) — 5-layer ICM context hierarchy
- [`00_SYSTEM/WORKFLOW_MAP.md`](00_SYSTEM/WORKFLOW_MAP.md) — Full Stage 00–10 input/output contracts
- [`00_SYSTEM/QUALITY_GATES.md`](00_SYSTEM/QUALITY_GATES.md) — Human gates & automated validation scripts
- [`00_SYSTEM/DEPENDENCIES.md`](00_SYSTEM/DEPENDENCIES.md) — Python, Node, rendering, and platform fallback guide
