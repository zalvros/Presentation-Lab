---
title: Source Inventory & Record Template
type: template
stage: 01_SOURCE_INGESTION
description: Catalogs every raw source with Source ID, provenance, extracted findings, and reliability limits.
---

# Source Inventory: {Project Title}

> Raw files in `01_SOURCE_INGESTION/raw/` are immutable. Never edit or overwrite them.

## Source Registry

| Source ID | Title | Author / Org | Publication Date | Type | File / URL Reference | Relevant Pages / Slides | Reliability & Limitations |
|---|---|---|---|---|---|---|---|
| `SRC-01` | `{title}` | `{author}` | `{YYYY-MM-DD}` | `{PDF/DOCX/PPTX/XLSX/CSV/Web/Image}` | `../raw/{filename}` | `{pp. 1-5}` | `{scope, sample size, date caveats}` |

## Extracted Source Records

### SRC-01: {Title}

- **File / URL:** `{path or url}`
- **SHA-256 (local file):** `{hash}`
- **Extracted Text File:** `extracted/{filename}.md`
- **Main Findings:**
  - `{Finding 1}`
  - `{Finding 2}`
- **Reliability & Limitations:** `{caveats, bias, missing controls, stale date}`
