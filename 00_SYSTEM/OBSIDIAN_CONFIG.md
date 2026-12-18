---
title: Obsidian Second Brain Integration Guide
layer: L1
role: obsidian-config
status: ready-unconfigured
description: Safe discovery, configuration, taxonomy, and additive sync protocol between the presentation workspace and an external Obsidian vault.
---

# Obsidian Second Brain Integration Guide

Obsidian serves as the **persistent knowledge repository**; this workspace (`<workspace-root>`) is the **execution environment**. Keep them strictly separate. Never create a nested Obsidian vault inside `04_PROJECTS/` or anywhere inside the presentation workspace.

## 1. Discovery & Configuration (`OBSIDIAN_VAULT_PATH`)

Resolution order used by [`shared/config.py`](../03_TOOLS/shared/config.py):
1. Explicit `--vault <path>` CLI argument (for approved tests or explicit runs).
2. Environment variable `OBSIDIAN_VAULT_PATH`.
3. Workspace `.env` file (`OBSIDIAN_VAULT_PATH=...`, ignored by Git — copy from [`.env.example`](../.env.example)).
4. Optional inspection of Obsidian's registry (`%APPDATA%\obsidian\obsidian.json` on Windows) — **read-only discovery only; never auto-select a personal vault for writes without explicit user approval.**

### Enabling Live Second-Brain Integration

By default, `OBSIDIAN_VAULT_PATH` is **unset** and the pipeline safely stages knowledge-capture notes locally in `10_OBSIDIAN_SYNC/output/`. To enable live second-brain integration, copy `.env.example` to `.env` at the workspace root and set:

```ini
OBSIDIAN_VAULT_PATH=/path/to/your/ObsidianVault
```

*(Never point `OBSIDIAN_VAULT_PATH` at the presentation workspace root itself, because it is the presentation production workspace.)*

## 2. Vault Taxonomy (Proposed for Empty Vaults Only)

If an approved vault already has folders, **respect its existing taxonomy** and map Stage 09 notes into its existing structure. If the configured vault is empty, initialize:

```text
<OBSIDIAN_VAULT_PATH>/
├── 00_Inbox/
├── 01_Sources/
├── 02_Concepts/
├── 03_Projects/
│   └── Presentations/
├── 04_Frameworks/
└── 05_Maps/
```

## 3. Pre-Research Lookup Protocol (Stage 01–02)

Before running external or deep research:
1. Search the configured vault (`obsidian_sync.py search` or `obsidian search`) for topic keywords.
2. Collect reusable source notes, verified figures, and frameworks.
3. Verify publication dates, units, and relevance to the brief.
4. Record knowledge gaps in `02_RESEARCH/output/research_dossier.md`.
5. Run new research only to fill identified gaps.

## 4. Post-Delivery Knowledge Capture Protocol (Stage 09)

1. Stage reusable insights (facts, concepts, frameworks, sources, analytical methods, lessons learned) in `04_PROJECTS/<project>/09_OBSIDIAN_SYNC/output/knowledge_capture_plan.md`.
2. **Never dump entire decks or raw slide dumps into the vault.** Distill atomic concept/source/framework notes and one concise project summary note linking to the final `.pptx` path.
3. Format every note with:
   - Valid YAML frontmatter (`title`, `type`, `created`, `updated`, `tags`, `source_project`, `sources`)
   - Obsidian `[[Wikilinks]]` to related concepts/sources/frameworks
   - Explicit source attribution and dates
4. Validate links and syntax using `python 03_TOOLS/validation/validate_wikilinks.py`.
5. Require **explicit user approval** before writing to `OBSIDIAN_VAULT_PATH`.
6. Apply **additive updates only** (append under dated `## Updates` sections or create new atomic notes; never blindly overwrite, delete, or move existing vault notes), and log every write in `sync_log.md`.
