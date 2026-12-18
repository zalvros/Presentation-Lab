# 10_OBSIDIAN_SYNC — Distill and sync approved knowledge

**Purpose:** Distill reusable research findings, concepts, frameworks, sources, analytical methods, and lessons learned into atomic Obsidian notes and a project link note without dumping the full deck.

## Inputs
- Working (this run): `../09_DELIVERY/output/`
- Working (this run): `../02_RESEARCH/output/claim_ledger.md`
- Working (this run): `../03_SYNTHESIS/output/synthesis_argument.md`
- Reference (every run): `../../../01_TEMPLATES/knowledge-capture.md`
- Reference (every run): `../../../00_SYSTEM/OBSIDIAN_CONFIG.md`

Do NOT load: Stage 07 build scripts or raw binary source assets.

## Process
1. Read `.agents/skills/obsidian-markdown/SKILL.md` (and `obsidian-cli` if Obsidian app is open).
2. Draft `output/knowledge_capture_plan.md` and stage atomic note files under `output/staged_notes/` using YAML frontmatter, `[[Wikilinks]]`, and source attribution.
3. Validate staged notes: `.\.venv\Scripts\python.exe 03_TOOLS/validation/validate_wikilinks.py 04_PROJECTS/<slug>/10_OBSIDIAN_SYNC/output/staged_notes`.
4. **GATE C:** Check `OBSIDIAN_VAULT_PATH`. If unset or unapproved, stop after staging and record `STAGED_ONLY` in `output/sync_log.md`. Only after explicit user approval, run `obsidian_sync.py sync` (additive-only) and record every write in `output/sync_log.md`.

## Outputs
- `knowledge_capture_plan.md` -> `output/`
- `staged_notes/` -> `output/`
- `sync_log.md` -> `output/`

## Check
`validate_wikilinks.py` passes on staged notes; zero unapproved mutations occurred on any live Obsidian vault. Write `output/check.md`.

## Next Stage
Pipeline complete. Refresh `04_PROJECTS/_index.md` via `03_TOOLS/shared/update_indexes.py`.
