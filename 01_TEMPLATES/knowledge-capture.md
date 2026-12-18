---
title: Obsidian Knowledge Capture Plan Template
type: template
stage: 10_OBSIDIAN_SYNC
description: Staged plan for additive-only Obsidian note creation/updates with YAML frontmatter, wikilinks, and source attribution.
---

# Knowledge Capture Plan: {Project Title}

- **Target Vault (`OBSIDIAN_VAULT_PATH`):** `{path or UNCONFIGURED (staged dry-run)}`
- **Approval Status:** `{PENDING_APPROVAL | APPROVED | STAGED_ONLY}`
- **Deliverable Reference:** `{relative or absolute path to 08_DELIVERY/output/<slug>.pptx}`

## 1. Proposed Notes (Atomic — Never Dump Full Deck)

| Action (`CREATE` / `APPEND`) | Target Vault Note | Type | Linked Sources & Concepts |
|---|---|---|---|
| `CREATE` | `03_Projects/Presentations/{Project Title}.md` | `project` | `[[Concept A]]`, `[[Source 1]]` |
| `CREATE` | `01_Sources/{Source Title}.md` | `source` | `[[Concept A]]` |
| `CREATE` | `02_Concepts/{Concept Name}.md` | `concept` | `[[Source 1]]`, `[[Framework X]]` |

## 2. Draft Note Payloads

### Note 1: `03_Projects/Presentations/{Project Title}.md`
```markdown
---
title: "{Project Title}"
type: presentation-project
date: {YYYY-MM-DD}
tags:
  - presentation
  - {topic-tag}
deliverable: "{path to .pptx}"
---

# {Project Title}

- **Central Thesis:** {thesis}
- **Key Findings:** [[{Concept 1}]], [[{Concept 2}]]
- **Primary Sources:** [[{Source 1}]]
```
