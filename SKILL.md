---
name: academic-poster-layout
description: >-
  Designs, typesets, and renders publication-grade single-page vector academic exhibition
  posters (e.g., 80x100 cm, A0, 4:5 portrait) using an HTML5/CSS3 + inline SVG -> Headless
  Chromium/Edge -> PyMuPDF/pypdf workflow with automated 200-DPI zone-crop visual auditing.
  Use this skill whenever the user asks to create, lay out, typeset, redesign, or visually
  audit a research, course, or conference poster, especially two-column sidebar templates
  or parallel two-line / multi-track analytical narratives.
---

# Academic Exhibition Poster Layout & Typesetting Skill

Produces print-ready, **100% vector single-page PDF + editable SVG** academic posters with graphic-first visual hierarchy, exact millimeter aspect-ratio locking (zero SVG letterboxing), harmonized `tabular-nums` typography, and multi-pass high-DPI visual verification.

---

## Core Design Principles (What Makes Posters Look Publication-Grade)

1. **Graphic-First Sidebar — Never Pad Space with Prose or Nested Boxes**:
   - Do **not** wrap inner cards inside an outer `.left-box` container ("box-inside-box" clutter), and never place long paragraphs underneath small diagrams just to plug vertical gaps.
   - Place clean module cards (`.m-card`, `flex: 0 0 auto`) directly on the column canvas with `justify-content: space-between`, connected by minimalist centered circle-chevron SVG dividers (`make_step_chevron_svg()` in [svg_infographics.py](./scripts/svg_infographics.py)).
   - Convert abstract descriptions into **large-font vector infographics**: timeline strips, cohort composition donuts with orthogonal branching arrows (`┬`) into solid-header comparison cards, 2×2 count-badged feature grids, proportional cluster cards, and horizontal metric ladders.
2. **Parallel Visual Topology for Dual/Multi-Track Studies**:
   - When a study has two complementary lines (e.g., *Behavioural / Explanatory* vs. *Predictive / Operational*, or *Simulation* vs. *Experiment*), render them as **co-equal side-by-side vertical columns (`Track A || Track B`)** tinted with distinct semantic palettes (e.g., Teal `#0D7A75` vs. Purple `#5B0F78`), branching from one shared top ribbon and converging into one full-width **Bottom Convergence / Actionable Takeaway Bar**.
3. **Every Right-Canvas Chart Pairs with a `Result & Cause` Strip**:
   - Never drop bare plots without interpretation. Directly beneath each figure/table slot inside `.ev-card`, include a compact left-accented `.why-box` answering **(a) key quantitative result** and **(b) underlying mechanism / cause** (*Why?*).
4. **Strict Typography & Number Discipline**:
   - Use one clean sans-serif (`Helvetica Neue, Arial, sans-serif`) with `font-variant-numeric: tabular-nums` across all body bullets, cards, tables, `.why-box` explanations, and SVG labels.
   - **Never wrap plain numbers, percentages, CIs, or p-values in `<code>` monospace spans**—that creates noisy mid-sentence font jitter. Highlight key numbers using bold semantic color classes (`.n-teal`, `.n-purp`, `.n-fail`, `.n-ink`), reserving monospace (`code.id-code`) strictly for genuine code identifiers or filenames (`assert_no_future`, `post_both_weeks`).
   - Reserve serif (`Georgia`) strictly for the institutional top banner, italic subtitle, author line, and reference list.

---

## Step-by-Step Workflow

### 1. Plan the Exact Millimeter Budget (`800mm × 1000mm` Reference)
Start from [starter_poster_builder.py](./examples/starter_poster_builder.py) and allocate fixed millimeter heights so `sum(zones) + padding + gaps == PosterHeight`:
- **Outer `.poster`**: `800mm × 1000mm`, `padding: 10mm 12mm 9mm 12mm`, `gap: 3.8mm`, `overflow: hidden`.
- **Zone 1 — Institutional Top Banner (`48mm`)**: Gradient header (`44.2mm`) + crest + vector line-art + bottom accent rule (`2.8mm`).
- **Zone 2 — Title, Subtitle, Authors & Course/Group Box (`67mm`)**: `grid-template-columns: 1fr 168mm`, dual-accent `44.5pt` bold sans title.
- **Zone 3 — 4-Card KPI Summary Ribbon (`32mm`)**: Shared data checkpoint + Track A headline + Track B headline + Convergent outcome.
- **Zone 4 — Main Two-Column Body (`789mm`)**: `grid-template-columns: 244mm 1fr; gap: 9mm` with a `0.55mm` vertical divider rule:
  - **Left Column (`244mm × 789mm`)**: `Introduction` (2 crisp bullets + full-width `Timeline Strip` SVG) → `Methods · Visual Pipeline` (`[1]` Donut + Orthogonal Branching Solid-Header Cards → `[2]` 2×2 Badged Grid → `[3]` Strata SVG → `[4]` Stepwise Bar Ladder SVG → `[5]` Case Matrix with Risk Pills) → `Conclusion` (3 bullets + `Actionable Takeaway` strip).
  - **Right Column (`523mm × 789mm`)**: Section Banner (`14.2mm`) + Shared Fork Ribbon (`13.5mm`) + Side-by-Side `.parallel-grid` (`1fr 1fr`, 3 stacked `.ev-card`s per track) + Full-Width `.converge-bar` (`40mm`).
- **Zone 5 — Reference Footer (`29mm`)**: Badge + compact citations + `4.8mm` bottom solid bar.

### 2. Lock Every SVG `viewBox` to Its Exact Rendered Slot Aspect Ratio
Before finalizing any SVG figure, compute its rendered container's inner millimeter width and height (`W_mm : H_mm`) using the formulas in [layout_math_and_audit_rubric.md](./references/layout_math_and_audit_rubric.md):
- Set `viewBox="0 0 W_px H_px"` so `W_px / H_px ≈ W_mm / H_mm` (within `±3%`). This eliminates `15–30mm` white letterboxing bands above/below charts.
- Always set `table.clean-tbl { flex: 0 0 auto; }` (never `flex: 1`) so 4–5 table rows never stretch awkwardly; pair compact tables with a companion horizontal forest/sweep SVG (`flex: 1 1 0`) underneath.

### 3. Build Vector Infographics Using `svg_infographics.py`
Import or adapt the reusable SVG generators in [svg_infographics.py](./scripts/svg_infographics.py):
- `make_timeline_strip_svg(...)` — Window phases, deadline marker, and guardrail banner (`≥13–15px` labels).
- `make_donut_chart_svg(...)` — Multi-slice vector donut with white slice separators, slice `%` labels, and center KPI.
- `make_orthogonal_branch_arrow_svg(...)` — Crisp `┬` stem splitting into left/right color-coded arrowheads above solid-header overview cards.
- `make_step_chevron_svg(...)` — Minimalist `── ⌄ ──` pill-circle chevron divider (`4.2mm` height) between stacked sidebar modules.
- `make_strata_cards_svg(...)` — Proportional 3-stratum cards + bottom two-badge summary strip.
- `make_stepwise_bar_ladder_svg(...)` — Horizontal baseline-to-champion metric progression bars with dual-model overlays.

### 4. Render Vector PDF/SVG & Run the 200-DPI Zone-Crop Audit
Always back up any working prior version (`backup_vX/`) before major layout edits, then run [render_and_audit.py](./scripts/render_and_audit.py):

```bash
python3 .agents/skills/academic-poster-layout/scripts/render_and_audit.py \
  --html path/to/Poster_80x100cm.html \
  --pdf path/to/Poster_80x100cm.pdf \
  --svg path/to/Poster_80x100cm.svg \
  --preview path/to/Poster_80x100cm_preview.png \
  --crops-dir path/to/audit_crops \
  --width-mm 800 --height-mm 1000
```

Then **mandatory visual verification**:
1. Inspect `full_overview.png`, `left_col_top.png`, `left_col_bottom.png`, `right_track_a.png`, `right_track_b.png`, and `converge_bottom.png` via `read_file` at 200 DPI.
2. Check every item in the **12-Point Visual & Aesthetic Audit Checklist** in [layout_math_and_audit_rubric.md](./references/layout_math_and_audit_rubric.md) (exact 1 page, zero rotated y-axis vs. tick collisions, zero right-edge text clipping, uniform `~4mm` sidebar module spacing, flush bottom alignment between `Conclusion` and `Convergence Bar`).
3. For final polish, invoke a dedicated Aesthetic Director / Layout Auditor subagent to review the 200-DPI crops and directly refine micro-spacing or diagram font sizes.
