---
title: PptxGenJS Layout & OOXML Engineering Patterns
type: reference
layer: L3
description: Canonical 16:9 WIDE (13.333x7.5) grid coordinates, structured master rules, and pptxgenjs pitfalls.
---

# Slide Layout & Engineering Patterns

## 1. Standard 16:9 Wide Canvas (`LAYOUT_WIDE`)

- **Dimensions:** `13.333"` wide × `7.5"` high (maps cleanly to `1920 × 1080` at `144 px/in`).
- **Margins:** Minimum `0.5"` from all edges (`0.6"` recommended); usable width `12.133"`, usable height `6.3"`.
- **Standard Zones:**
  - Title Zone: `x: 0.6, y: 0.4, w: 12.13, h: 0.85` (1–2 lines max, no period at end, no underline bar)
  - Body / Exhibit Top: `y: 1.45`
  - Exhibit Left + Commentary Right: Left `x: 0.6, w: 7.1, y: 1.45, h: 5.0` | Right `x: 8.05, w: 4.68, y: 1.45, h: 5.0`
  - Two-Column Split: Col 1 `x: 0.6, w: 5.85` | Col 2 `x: 6.88, w: 5.85` (`0.43"` gutter)
  - Three-Card Grid: Card W `3.82"`, Gutter `0.33"`, X positions `[0.60, 4.75, 8.90]`
  - Source Citation Footer: `x: 0.6, y: 6.88, w: 11.1, h: 0.32`
  - Slide Number Footer: `x: 11.8, y: 6.88, w: 0.93, h: 0.32`

*(If adapting `academic-pptx/slide_patterns.md` coordinates written for `10" × 5.625"`, multiply `x, y, w, h` by `1.333`.)*

## 2. Non-Negotiable `pptxgenjs` Rules

1. Set `pres.layout = "LAYOUT_WIDE"` before calling `addSlide()`.
2. Use 6-digit hex colors **without `#`** (never `"#1F4E79"`, never 8-digit RGBA hex).
3. Never reuse option/shadow objects across `add*` calls (`pptxgenjs` mutates options in place).
4. Always pass `isTextBox: true` on non-placeholder `addText()` calls; pass `margin: 0` when aligning text to edges.
5. Bullets: pass `bullet: true` and `breakLine: true` on every run except the last; space bullets with `paraSpaceAfter`, never literal `•` characters.
6. Escape `&` as `&amp;` in `pres.company` and `defineSlideMaster({ title })`.
7. Write deck -> run `applyTheme()` from `.agents/skills/pptx/scripts/apply_theme.js` -> run `validate_pptx.py`.
