---
title: Design Tokens & Presentation Modes
type: reference
layer: L3
description: Reconciles UI/UX Pro Max design intelligence, Frontend Slides presets, and Academic PPTX restraint modes.
---

# Design Tokens & Presentation Modes

## 1. Mode Selection (Set in Stage 00)

| Attribute | `structured_argument` (Academic / Analytical) | `visual_narrative` (Pitch / Keynote / Executive Story) |
|---|---|---|
| Primary Aesthetic Owner | `academic-pptx` + restrained `ui-ux-pro-max` | `ui-ux-pro-max` + `frontend-slides` + `pptx` Design Ideas |
| Content Background | White (`FFFFFF`) or crisp bone paper | Topic-matched light, dark, or sandwich contrast |
| Color Budget | Max 3 colors (primary, accent, neutral/alert) | 60% dominant + 30% secondary + 10% sharp accent |
| Fonts | Single safe sans-serif (Arial or Calibri) | Curated heading + body pair (Office-safe or Google Fonts in HTML) |
| Body Font Floor | **>= 20 pt** (titles 24–28 pt bold) | **>= 14 pt** (titles 32–44 pt bold; captions 10–12 pt) |
| Word Density | <= 40 words body text per content slide | Matched to `low_speaker_led` vs `high_reading_first` |
| Icons | None (avoid decorative icons) | High-DPI rasterized `react-icons` PNGs (≥ 256 px) when meaningful |
| Title Underlines / Edge Stripes | **Never** | **Never** |

## 2. Generating Tokens via UI/UX Pro Max

```powershell
# Generate tokens + MASTER.md for Stage 05
.\.venv\Scripts\python.exe .agents\skills\ui-ux-pro-max\scripts\search.py "<domain keywords>" --design-system --persist --tokens dtcg -p "<Project Name>" --output-dir "<stage05_output_dir>"
```

## 3. Office-Safe Fonts (Reliable Text-Fit Across PowerPoint & QA)

- **Safe Sans-Serif:** `Arial`, `Calibri`
- **Safe Serif (Headings):** `Cambria`, `Bookman Old Style`, `Century Schoolbook`
- **Safe Monospace:** `Courier New`
- **Avoid:** `Aptos` (missing on older installs), and treat `Georgia`/`Trebuchet MS`/`Garamond` as QA-approximate (leave +10% container width slack).

## 4. `apply_theme.js` 12-Slot Token Schema

Every `tokens.json` exported for Stage 06 must provide 6-digit hex strings **without `#`**:
`dk1`, `lt1`, `dk2`, `lt2`, `accent1`, `accent2`, `accent3`, `accent4`, `accent5`, `accent6`, `hlink`, `folHlink`.
