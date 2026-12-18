# 02_RESEARCH — Verify evidence and build claim ledger

**Purpose:** Check Obsidian for reusable knowledge, fill factual gaps, separate Verified Facts / Interpretations / Assumptions / Recommendations, and lock quantitative provenance in `claim_ledger.md`.

## Inputs
- Working (this run): `../00_BRIEF/output/presentation_brief.md`
- Working (this run): `../01_SOURCE_INGESTION/output/source_inventory.md`
- Reference (every run): `../../../01_TEMPLATES/claim-ledger.md`
- Reference (every run): `../../../02_REFERENCE_LIBRARY/citation-guidelines/evidence-and-citations.md`

Do NOT load: Stage 05–08 visual/build assets or unrelated projects.

## Process
1. Check `OBSIDIAN_VAULT_PATH` via `.\.venv\Scripts\python.exe 03_TOOLS/shared/obsidian_sync.py search --query "<topic>"` if configured; reuse vetted dated notes.
2. Research missing facts without inventing sources or statistics; mark unfound data `[UNVERIFIED / GAP]`.
3. Separate every finding into `Verified Fact`, `Interpretation`, `Assumption`, or `Recommendation` in `output/research_dossier.md` and `output/claim_ledger.md` (with units, dates, calculation methods, and Source IDs).

## Outputs
- `research_dossier.md` -> `output/`
- `claim_ledger.md` -> `output/`

## Check
Verify every factual entry in `output/claim_ledger.md` carries a `SRC-XX` reference, units, and date, and zero fabricated statistics exist. Write `output/check.md` (`pass` or `fail: <reason>`).

## Next Stage
Proceed to [`../03_SYNTHESIS/CONTEXT.md`](../03_SYNTHESIS/CONTEXT.md).
