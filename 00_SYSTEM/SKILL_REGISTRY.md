---
title: Skill Integration Registry
layer: L1
role: skill-registry
status: active
description: Canonical registry of the seven integrated skills (ICM-Architect + six specialists), presentation-factory orchestrator, and workflow slash-command skills.
---

# Skill Integration Registry

This registry defines the exact ownership, execution order, upstream provenance, and conflict-resolution rules for every skill in the system. Skills act as complementary specialists coordinated by `presentation-factory`—never as competing pipelines.

## 1. Orchestration Execution Sequence

```
00-01 Init & Ingestion  --> ICM Architect + Extraction Tools
02    Research & Claims --> Research Integrity Rules + Obsidian Lookup
03-04 Synthesis & Deck  --> Academic PPTX (argument, SCR/Pyramid, action titles, ghost-deck)
05    Creative Diverge  --> Antialgorithm (project-grounded visual concepts, moves.py)
06    Visual & Proto    --> UI/UX Pro Max (tokens) --> Frontend Slides (3 HTML previews)
07    PPTX & Language   --> Anthropic PPTX (editable .pptx) --> Humanizer (prose & notes polish)
08    Quality Assurance --> Anthropic Validate + Slide Text + Render + Visual/Creative/Overflow/Citation QA
09-10 Delivery & Sync   --> Clean Delivery Package --> Obsidian Second Brain (approved additive sync)
```

## 2. Specialist & Orchestrator Registry

| Skill | Workspace Path | Upstream Repo & Commit | Core Responsibility | Stages Active |
|---|---|---|---|---|
| **presentation-factory** | [SKILL.md](../.agents/skills/presentation-factory/SKILL.md) | Native orchestrator | Routes new, resume, revise, audit, convert, and Obsidian reuse workflows | 00–10 |
| **icm-architect** | [SKILL.md](../.agents/skills/icm-architect/SKILL.md) | `RinDig/icm-architect` (`8bc2f56`) | Folder-as-architecture, contracts, context scoping, link/index checks | System / All |
| **academic-pptx** | [SKILL.md](../.agents/skills/academic-pptx/SKILL.md) | `Gabberflast/academic-pptx-skill` (`9f2b703`) | Pyramid/SCR/MECE argument, action titles, ghost-deck test, citations, exhibits | 03, 04, 08 |
| **antialgorithm** | [SKILL.md](../.agents/skills/antialgorithm/SKILL.md) | `mankidev/antialgorithm` (`8e00a8e`) | Challenges generic defaults, develops 3 project-grounded creative directions, tracks `moves.py` | 05 (and creative revisions) |
| **ui-ux-pro-max** | [SKILL.md](../.agents/skills/ui-ux-pro-max/SKILL.md) | `nextlevelbuilder/ui-ux-pro-max-skill` (`b8120d2`) | Typography, color palettes, DTCG/CSS design tokens, contrast, chart/UX rules | 06, 08 |
| **frontend-slides** | [SKILL.md](../.agents/skills/frontend-slides/SKILL.md) | `zarazhangrui/frontend-slides` (`9906a34`) | 3 materially distinct 1920x1080 HTML visual previews, presets, density modes, PPTX-to-HTML | 06 |
| **pptx** | [SKILL.md](../.agents/skills/pptx/SKILL.md) | `anthropics/skills` (`c82f95b`) | Editable `.pptx` via `pptxgenjs`, `apply_theme.js`, native charts, OOXML XML edit & XSD `validate.py` | 01, 07, 08 |
| **humanizer** | [SKILL.md](../.agents/skills/humanizer/SKILL.md) | `blader/humanizer` (`a7d8ee0`) | Removes AI writing tells in titles, bullets, summaries, transitions, speaker notes | 07 |

## 3. Workflow Command Skills (Antigravity Native)

Because `.agents/workflows/*.md` is deprecated in this Antigravity runtime, workflows are exposed as native skills supporting `/slash-command` invocation:

| Command Skill | Path | Purpose |
|---|---|---|
| `/create-presentation` | [SKILL.md](../.agents/skills/create-presentation/SKILL.md) | End-to-end Stages 00–10 for a new presentation from idea, paper, or mixed files |
| `/resume-presentation` | [SKILL.md](../.agents/skills/resume-presentation/SKILL.md) | Inspects `STATUS.md` and stage `output/`/`check.md` files to resume cleanly |
| `/revise-presentation` | [SKILL.md](../.agents/skills/revise-presentation/SKILL.md) | Scopes edits to the impacted stage (narrative, creative, visual, build, or notes) and re-runs QA |
| `/audit-presentation` | [SKILL.md](../.agents/skills/audit-presentation/SKILL.md) | Runs content, narrative (ghost-deck), creative groundedness, visual, overflow, citation, and OOXML integrity QA on any `.pptx` |
| `/convert-existing-deck` | [SKILL.md](../.agents/skills/convert-existing-deck/SKILL.md) | Ingests `.pptx`/`.pdf`, extracts structure & assets, upgrades narrative/creative/design, outputs editable `.pptx` |

## 4. Inter-Skill Conflict Resolutions

1. **Creative Divergence vs. Brand, Academic, & Accessibility Constraints:** `antialgorithm` (Stage 05) proposes project-grounded creative directions for open visual choices only. User brand rules, `structured_argument` restraint (academic papers/defenses), accessibility (`>= 4.5:1` contrast), data legibility, and PPTX editability always outrank stylistic novelty.
2. **Antialgorithm Scope Boundary:** Invoke `antialgorithm` specifically in Stage 05 (after Stage 04 storyboard approval and before Stage 06 design system lock) or when a user requests a less generic visual direction during revision. Never invoke it for factual research, chart math, or code maintenance.
3. **Structured Argument vs. Visual Narrative Mode:** Stage 00 sets `presentation_mode` (`structured_argument` vs. `visual_narrative`). In `structured_argument`, `academic-pptx` design restraint (white/light canvas, ≤3 colors, single font, ≥20 pt body, ≤40 words/slide, no decorative icons, References + Conclusions final slide) governs.
4. **Slide Canvas Coordinate System:** Standardized on `LAYOUT_WIDE` (`13.333" × 7.5"`, matching 1920×1080 at 144 px/in) for new builds.
5. **Title Underlines:** Both `academic-pptx` `SKILL.md` and `anthropic/pptx` forbid accent bars under titles; use whitespace instead.
6. **Windows Rendering Fallback:** `anthropic/pptx` `soffice.py` + `pdftoppm` are unavailable on this host. [`render_slides.py`](../03_TOOLS/rendering/render_slides.py) uses Microsoft PowerPoint 16.0 COM export + `pymupdf`/`Pillow`, retaining LibreOffice/Poppler fallback for Linux hosts.
7. **Humanizer Factual Protection:** `humanizer` never alters numbers, units, dates, p-values, sample sizes, direct quotes, source keys, or conclusions. Post-humanizer prose is verified against Stage 02 `claim_ledger.md`.
