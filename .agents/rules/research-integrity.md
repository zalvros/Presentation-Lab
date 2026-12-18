---
description: Strict evidence separation, claim-ledger traceability, and zero-fabrication rules for Stages 01-09.
---

# Research & Evidence Integrity Rules

1. **Zero Fabrication:** Never invent sources, statistics, quotes, sample sizes, p-values, dates, or URLs. If evidence is missing, mark it `[UNVERIFIED / GAP]` in `research_dossier.md` and `claim_ledger.md` instead of filling it in.
2. **Separate Claim Classes:** In Stage 02 (`02_RESEARCH`), explicitly separate every statement into one of four categories:
   - `Verified Fact` (directly observed in a cited source)
   - `Interpretation` (analytical inference drawn from facts)
   - `Assumption` (explicit working premise recorded when data is missing)
   - `Recommendation` (action proposal derived from synthesis)
3. **Complete Quantitative Provenance:** Record every number with its exact metric definition, unit, time period / as-of date, calculation method (if derived), and Source ID.
4. **Claim Ledger Traceability:** Every factual claim on a storyboard or slide must link to a Source ID in `02_RESEARCH/output/claim_ledger.md`.
5. **Protect Data During Language Polish:** When running `humanizer` in Stage 06, preserve all figures, units, dates, confidence intervals, quotes, attributions, and causal qualifiers (`correlates` vs. `causes`).
6. **Verify Before Obsidian Sync:** Only `Verified Fact` findings, vetted frameworks, and attributed sources are eligible for Stage 09 Obsidian capture.
