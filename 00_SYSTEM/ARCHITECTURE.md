---
title: ICM System Architecture
layer: L1
role: architecture-spec
status: active
description: Five-layer ICM architecture, context isolation rules, factory/product split, and directory contracts for the presentation production system.
---

# ICM System Architecture

This workspace implements **Interpretable Context Methodology (ICM)** (`RinDig/icm-architect`, arXiv:2603.16021). One agent, reading the right contract at the right moment, executes a repeatable multi-stage production pipeline without external multi-agent framework code.

## 1. ICM Primitives Applied

1. **Umbrella + Pipeline (`04_PROJECTS/<project>/`):** Each presentation project is instantiated from [`_PROJECT_TEMPLATE`](../04_PROJECTS/_PROJECT_TEMPLATE/CONTEXT.md) as a numbered 11-stage pipeline (`00_BRIEF` through `10_OBSIDIAN_SYNC`), where each stage's `output/` feeds the next stage's `Inputs`.
2. **Record Library (`04_PROJECTS/`):** All presentations live as uniform project folders tracked via frontmatter `status:` in each project's `CONTEXT.md` and aggregated automatically into `04_PROJECTS/_index.md`.
3. **Shelves (`01_TEMPLATES/`, `02_REFERENCE_LIBRARY/`):** Stable factory schemas, patterns, and blank templates live apart from per-run project artifacts.
4. **Catalogs (`AGENTS.md`, `CONTEXT.md`, `_index.md`):** Routing files stay concise and point down without storing payload content.

## 2. Five-Layer Context Hierarchy

| Layer | Files | Question Answered | Context Rule |
|---|---|---|---|
| **L0** | Root [`AGENTS.md`](../AGENTS.md), [`GEMINI.md`](../GEMINI.md) | Where am I and where do I route? | Under ~60 lines; routing only |
| **L1** | [`CONTEXT.md`](CONTEXT.md), [`WORKFLOW_MAP.md`](WORKFLOW_MAP.md), [`SKILL_REGISTRY.md`](SKILL_REGISTRY.md) | What is the system pipeline and governance? | Read at project start or architecture audit |
| **L2** | Stage `CONTEXT.md` inside `04_PROJECTS/<project>/NN_<stage>/` | What do I read, do, output, and check *right now*? | **Primary control surface**; explicit `Inputs` + `Do NOT load` |
| **L3** | [`01_TEMPLATES/`](../01_TEMPLATES/_index.md), [`02_REFERENCE_LIBRARY/`](../02_REFERENCE_LIBRARY/_index.md) | What schemas and design/storytelling constraints apply? | Load only the specific files named in L2 `Inputs` |
| **L4** | `04_PROJECTS/<project>/NN_<stage>/output/` | What per-run evidence, storyboard, or deck am I working on? | Never load unrelated projects or non-adjacent stages |

**Context Budget Target:** L0 + active L2 contract + referenced L3 + working L4 inputs stay under **~8,000 tokens** per stage step.

## 3. Factory vs. Product Separation

| Zone | Role | Mutability |
|---|---|---|
| `.agents/`, `00_SYSTEM/`, `01_TEMPLATES/`, `02_REFERENCE_LIBRARY/`, `03_TOOLS/` | **Factory** (rules, skills, schemas, patterns, tools) | Stable across all presentations |
| `04_PROJECTS/<project-slug>/` | **Product** (per-deck sources, research, drafts, `.pptx`, QA) | Isolated per project run |
| `OBSIDIAN_VAULT_PATH` (external) | **Second Brain** (reusable concepts, sources, frameworks) | Separate persistent repository; additive-only |

## 4. Workspace Directory Contracts

| Directory | Responsibility |
|---|---|
| `.agents/rules/` | Always-on operational guardrails (system, research integrity, design standards, presentation QA) |
| `.agents/skills/` | `presentation-factory` orchestrator, 5 slash-command workflow skills, and 6 specialist skills |
| `00_SYSTEM/` | System contracts, skill registry, workflow map, quality gates, dependencies, Obsidian config |
| `01_TEMPLATES/` | Blank copyable markdown/JSON templates for every deliverable and stage artifact |
| `02_REFERENCE_LIBRARY/` | Curated storytelling frameworks, slide/chart patterns, design system modes, citation standards |
| `03_TOOLS/` | Python & Node automation scripts (`extraction/`, `rendering/`, `validation/`, `generation/`, `shared/`) + upstream `vendor/` clones |
| `04_PROJECTS/` | Record library of presentation projects + `_PROJECT_TEMPLATE/` |
| `05_ARCHIVE/` | Retired drafts or superseded projects (never deleted silently) |

## 5. Validation & Gate Principle

Every stage ends at an explicit `## Check`:
- **Automated checks** run scripts in `03_TOOLS/` and write `check.md` beside the output (`pass` or `fail: <reason>` on line 1).
- **Human gates** (Stage 04 Storyboard + Ghost-Deck Test; Stage 05 Creative Direction & Divergence; Stage 06 Visual Direction HTML previews; Stage 10 external Obsidian write) pause execution until explicit user approval.
- A failed check or unapproved gate stops downstream stages from amplifying errors.
