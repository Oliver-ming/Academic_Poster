# Academic_Poster

`academic-poster-layout` — An Agent Skill for designing, typesetting, and rendering publication-grade single-page vector academic exhibition posters (e.g., `800mm × 1000mm` / `80×100 cm`, A0, 4:5 portrait) using an HTML5/CSS3 + inline SVG → Headless Chromium/Edge → PyMuPDF/pypdf workflow with automated 200-DPI zone-crop visual auditing.

## Contents

- `SKILL.md` — Core design principles, millimeter-budget workflow, and visual verification checklist.
- `scripts/svg_infographics.py` — Reusable vector infographic generators (timeline strips, donut charts, orthogonal branching arrows, step chevrons, strata cards, stepwise bar ladders).
- `scripts/render_and_audit.py` — Headless Chromium/Edge PDF/SVG renderer and 200-DPI zone-crop visual auditor.
- `references/layout_math_and_audit_rubric.md` — Exact millimeter aspect-ratio math and 12-point visual audit rubric.
- `examples/starter_poster_builder.py` — Starter Python builder for an `800mm × 1000mm` two-column poster.

## Installation as an Agent Skill

Clone or copy this repository into your project's `.agents/skills/academic-poster-layout` directory (or global skills directory):

```bash
git clone https://github.com/Oliver-ming/Academic_Poster.git .agents/skills/academic-poster-layout
```
