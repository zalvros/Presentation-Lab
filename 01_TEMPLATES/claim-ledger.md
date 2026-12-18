---
title: Research Dossier & Claim Ledger Template
type: template
stage: 02_RESEARCH
description: Separates verified facts, interpretations, assumptions, and recommendations with source-linked claim IDs.
---

# Claim Ledger: {Project Title}

## 1. Obsidian Knowledge Reuse Check

- **Vault Configured:** `{yes | no (dry-run)}`
- **Reusable Vault Notes Found:** `{list or none}`
- **Knowledge Gaps Identified:** `{list of gaps requiring primary/external research}`

## 2. Claim Ledger (Mandatory Traceability)

| Claim ID | Class | Statement | Quantitative Data (Value, Unit, Date, Method) | Source ID | Status |
|---|---|---|---|---|---|
| `CLM-01` | `Verified Fact` | `{exact factual claim}` | `{e.g., 23.4% reduction, N=2400, 2024, OLS}` | `SRC-01 (p. 4)` | `verified` |
| `CLM-02` | `Interpretation` | `{analytical inference}` | `N/A` | `CLM-01` | `derived` |
| `CLM-03` | `Assumption` | `{explicit premise}` | `{e.g., 12% baseline growth}` | `Brief` | `assumed` |
| `CLM-04` | `Recommendation` | `{proposed action}` | `N/A` | `CLM-01, CLM-02` | `proposed` |

## 3. Unresolved Gaps (`[UNVERIFIED / GAP]`)

- `{Gap 1: missing data point -> do not fabricate}`
