---
title: Visual Direction Specification Template
type: template
stage: 06_VISUAL_DIRECTION
description: Documents the three generated HTML visual directions, design tokens, and the approved selection for Stage 07.
---

# Visual Direction Specification: {Project Title}

- **Presentation Mode:** `{structured_argument | visual_narrative}`
- **Density Mode:** `{low_speaker_led | high_reading_first}`
- **Selected Direction:** `{Style A | Style B | Style C | Pending Approval}`

## 1. Three Explored Directions

| Option | Aesthetic Name | Preview File | Palette Summary (60 / 30 / 10) | Typography Pairing | Rationale for This Deck |
|---|---|---|---|---|---|
| **Style A** | `{Name}` | `previews/style-a.html` | `{bg / secondary / accent}` | `{Display + Body}` | `{Why it fits}` |
| **Style B** | `{Name}` | `previews/style-b.html` | `{bg / secondary / accent}` | `{Display + Body}` | `{Why it fits}` |
| **Style C** | `{Name}` | `previews/style-c.html` | `{bg / secondary / accent}` | `{Display + Body}` | `{Why it fits}` |

*Each preview demonstrates: Title slide, Analytical slide, Data-heavy slide, Section divider, and Conclusion slide at 1920x1080.*

## 2. Approved Design Tokens (`tokens.json` / `tokens.css`)

- **Typography:** Heading `{font}` (`{size}pt`), Body `{font}` (`{size}pt`), Caption `{size}pt`
- **Colors (no `#` for pptxgenjs):** `dk1`, `lt1`, `dk2`, `lt2`, `accent1`..`accent6`
- **Layout & Spacing:** 16:9 `LAYOUT_WIDE` (`13.333" x 7.5"`), margins `>= 0.5"`, inter-block gap `0.3"-0.5"`
- **Chart Style:** Direct data labels, muted gridlines, focal-series accent highlight, consistent axis font
- **Image & Icon Treatment:** `{Rounded containers / no decorative icons in academic mode / 256px+ PNG react-icons in narrative mode}`
- **Motion Principles:** `{Subtle fade/push transitions only where pacing benefits; zero distracting bounce}`
