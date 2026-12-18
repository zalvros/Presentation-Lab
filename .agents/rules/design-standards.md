---
description: Design tokens, Antialgorithm creative divergence, typography floors, mode-aware aesthetics, and anti-AI-slop rules for Stages 05-08.
---

# Design Standards

1. **Two Explicit Modes (Set in Stage 00):**
   - `structured_argument` (academic papers, thesis defenses, research/policy briefings): Follow `academic-pptx` restraint—white/light content canvas, max 3 colors (primary, accent, alert/neutral), single sans-serif font, body text >= 20 pt, max ~40 words/slide, figure left + bullets right, zero decorative icons.
   - `visual_narrative` (keynotes, pitches, executive stories, product launches): Follow `ui-ux-pro-max` + `frontend-slides` + `pptx` Design Ideas—distinctive curated palette (60-30-10 dominance), paired display/body typography, intentional layout variety, high-res `react-icons` PNGs (not emoji), atmospheric title/closer contrast.
2. **Creative Divergence Before System Lock (Stage 05):** Invoke `antialgorithm` (`SKILL.md` + `visuals.md`) after Stage 04 storyboard approval and before Stage 06 visual prototyping. Identify the obvious default, derive 3 project-grounded directions, check `scripts/moves.py` to avoid repeating creative moves, and obtain approval before locking tokens. Never force novelty over brand, accessibility, or data legibility.
3. **Always Generate 3 Materially Distinct HTML Visual Directions (Stage 06):** Build three `1920x1080` fixed-stage HTML previews (`style-a.html`, `style-b.html`, `style-c.html`) reflecting the approved creative direction and showcasing Title, Analytical, Data-Heavy, Section Divider, and Conclusion slides before PPTX production.
4. **Persist Machine-Readable Design Tokens:** Export selected direction tokens to `06_VISUAL_DIRECTION/output/tokens.json` and `tokens.css` before Stage 07.
5. **Hard Anti-Slop Visual Prohibitions:**
   - Never draw decorative accent bars/underlines beneath slide titles.
   - Never add full-width header/footer stripes or vertical edge bars on cards/slides.
   - Never use raw emoji as UI icons in slides.
   - Never default to unprompted purple-on-white gradients or `#6366F1` boilerplate.
6. **Accessibility & Contrast:** Maintain >= 4.5:1 text contrast, >= 0.5" slide margins, consistent title anchor positions, and redundant data encoding (labels/patterns alongside color).
7. **16:9 Canvas Default:** Use `LAYOUT_WIDE` (`13.333" x 7.5"`, matching 1920x1080) by default unless matching an existing 10" x 5.625" template.
