---
description: Narrative coherence, editable PowerPoint construction, and multi-axis QA standards for Stages 03-08.
---

# Presentation Quality Rules

1. **Action Titles & Ghost-Deck Test:** Every content slide title must be a concise complete sentence stating the takeaway ("so what"), not a topic label. Reading only slide titles in order must communicate the complete argument (Pyramid / SCR / MECE).
2. **One Core Message & One Primary Exhibit Per Slide:** Split overloaded slides rather than shrinking body text below minimum floors (20 pt in `structured_argument`; 14 pt in `visual_narrative`).
3. **Fully Editable PowerPoint Deliverable:** Build `.pptx` with native editable text boxes (`isTextBox: true`), native shapes, and native `addChart()` charts (never flatten slides into full-slide images; rasterize only unsupported diagrams like Sankey/chord or SVG icons).
4. **PPTX Engineering Hygiene:** Never prefix hex colors with `#` or include 8-digit hex alpha; always run `apply_theme.js` + `validate_pptx.py` on generated decks; never leave placeholder strings (`TODO`, `lorem`, `XXX`, `[insert`).
5. **Substantive Speaker Notes:** Populate `slide.addNotes()` on every slide with presenter talking points, transitions, timing cues, and caveats—never copy-paste slide bullets verbatim.
6. **Mandatory Visual & Technical QA (Stage 08):** Render every slide to PNG, generate `contact_sheet.jpg`, visually inspect renders (`read_file`), confirm the deck is grounded and distinct without obscuring data or falling back to a generic template, run `check_overflow.py` and `validate_citations.py`, and fix critical defects before Stage 09 delivery.
7. **Academic Ending Discipline:** In `structured_argument` mode (and unless requested otherwise), end the main deck on a strong **Conclusions** slide (followed by **References** and **Appendix**), never a generic "Thank You" slide.
