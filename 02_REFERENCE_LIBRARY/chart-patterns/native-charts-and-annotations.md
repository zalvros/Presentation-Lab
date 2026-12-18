---
title: Native Chart & Visual Annotation Standards
type: reference
layer: L3
description: Standards for building editable PowerPoint native charts with direct focal annotations and zero OOXML corruption.
---

# Native Chart & Annotation Patterns

## 1. Native First Policy

Use `slide.addChart()` for Bar, Column, Line, Area, Pie/Doughnut, Scatter, and Combo charts so stakeholders can edit numbers and labels directly inside PowerPoint. Rasterize (`>= 300 DPI` PNG) **only** for chart types PowerPoint lacks natively (e.g., Sankey, chord, network force graphs).

## 2. Chart Styling Checklist

- **Consistent Frame:** Muted gridlines (`valGridLine: { color: "E2E8F0", size: 0.5 }`), `catGridLine: { style: "none" }`, consistent `catAxisLabelFontFace: "+mn-lt"` / `valAxisLabelFontFace: "+mn-lt"`.
- **Direct Data Labels:** Enable `showValue: true` on bar/column charts; hide redundant legends on single-series charts (`showLegend: false`).
- **Focal Highlighting:** Emphasize the key bar/series with the primary accent color and mute baseline series; overlay a native callout shape (`ROUNDED_RECTANGLE` or arrow + text box) stating the "so what" directly on the exhibit.
- **No Unreadable Paper Crops:** Never screenshot tiny multi-panel PDF charts; rebuild data natively from Stage 02 `claim_ledger.md`.

## 3. Critical `pptxgenjs` Chart Pitfalls

- **Stacked Bar/Column `dataLabelPosition`:** Must be `"ctr"`, `"inEnd"`, or `"inBase"`. Using `"outEnd"` **corrupts the `.pptx`**.
- **Combo Charts with Secondary Axes:** Must declare **both** `valAxes` (2 entries) and `catAxes` (2 entries). Missing `catAxes` causes PowerPoint to discard the chart.
- **Hex-Only Chart Options:** `valGridLine.color`, `catGridLine.color`, `shadow.color`, and multi-color `chartColors` on single-series bars require 6-digit hex strings (not `SchemeColor` enum values).
