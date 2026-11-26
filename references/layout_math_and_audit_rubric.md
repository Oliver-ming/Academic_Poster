# Exact Millimeter Aspect-Ratio Math & 12-Point Visual Audit Rubric

This reference documents the exact layout geometry, SVG `viewBox` locking equations, typography hierarchy, anti-patterns, and multi-pass subagent audit rubric distilled from building publication-grade `80 cm × 100 cm` academic exhibition posters.

---

## 1. Exact Millimeter Budget (`800mm × 1000mm` Portrait Reference)

Every top-level zone inside `.poster` (`width: 800mm; height: 1000mm; padding: 10mm 12mm 9mm 12mm; gap: 3.8mm; overflow: hidden;`) uses `flex: 0 0 <height>mm` so total vertical height equals `1000.0mm`:

| Zone | Height (`mm`) | Key Grid / Flex Rules |
| :--- | :--- | :--- |
| Top Padding + Bottom Padding | `10.0 + 9.0 = 19.0` | Outer margins around `.poster` |
| 4 Vertical Inter-Zone Gaps (`4 × 3.8mm`) | `15.2` | `.poster { display: flex; flex-direction: column; gap: 3.8mm; }` |
| **1. Institutional Top Banner** (`.top-banner-wrap`) | `48.0` | `44.2mm` gradient header + `2.8mm` silver/accent bar |
| **2. Title, Subtitle, Authors & Course** (`.title-zone`) | `67.0` | `grid-template-columns: 1fr 168mm; gap: 6.5mm;` |
| **3. 4-Box KPI Summary Ribbon** (`.kpi-ribbon`) | `32.0` | `grid-template-columns: 0.96fr 1.04fr 1.04fr 1.04fr; gap: 4mm;` |
| **4. Main Two-Column Body** (`.body-grid`) | `789.0` | `grid-template-columns: 244mm 1fr; gap: 9mm;` (Right width = `523mm`) |
| **5. Reference Footer** (`.footer-wrap`) | `29.0` | `grid-template-columns: 94mm 1fr` + `4.8mm` solid bottom rule |
| **Total** | **`999.2 mm`** | Safely `≤ 1000.0 mm` -> guaranteed **1 page** (`2267.72 × 2834.65 pt`) |

> **Scaling to Other Sizes (e.g., `900mm × 1200mm` or `841mm × 1189mm` A0)**: Keep the same 5-zone proportional structure (`~5%` top banner, `~7%` title, `~3.2%` KPI ribbon, `~79%` body grid, `~3%` footer) and recalculate the slot aspect ratios below.

---

## 2. Eliminating SVG Letterboxing via Exact `viewBox` Aspect-Ratio Locking

### Why Letterboxing Happens
An inline `<svg viewBox="0 0 W H" width="100%" height="100%">` defaults to `preserveAspectRatio="xMidYMid meet"`. If a landscape or square SVG (`340 × 340` = `1.00 : 1`) is placed inside a tall portrait `.svg-slot` (`120mm × 208mm` = `0.58 : 1`), the browser shrinks the SVG horizontally and leaves **`25–40mm` of blank white bands above and below** the plot!

### Exact Millimeter Subtraction Formula
Inside the Right Column (`523mm` wide × `789mm` tall):
1. Subtract `.sec-banner` (`14.2mm`), `.fork-banner` (`13.5mm`), `.converge-bar` (`40mm`), and 3 gaps (`3 × 2.6 = 7.8mm`):
   - **`.parallel-grid` height** = `789 - 14.2 - 13.5 - 40 - 7.8 = 713.5 mm`.
2. Each `.line-col` (`1fr` of `523 - 4.4 = 518.6mm`) is **`259.3mm` wide** (`253.3mm` inner width after `3mm` padding; `.ev-card` inner width = **`248.9mm`**).
3. Subtract `.line-col` padding (`5.2mm`), `.line-hdr` (`~10mm`), and 3 card gaps (`6.6mm`):
   - **Total height shared across the 3 `.ev-card`s** ≈ **`691 mm`**.
4. For any `.ev-card` with flex weight $f_i / \sum f$:
   - $\text{CardHeight}_i = 691 \times (f_i / \sum f)$
   - $\text{SlotHeight}_i = \text{CardHeight}_i - \text{CardPadding}(4\text{mm}) - \text{EvHead}(9\text{mm}) - \text{WhyBox}(28\text{–}36\text{mm}) - \text{TableHeight}(0 \text{ or } 42\text{–}49\text{mm}) - \text{Gaps}(3\text{–}4.5\text{mm})$.

### Validated Slot Aspect Ratios (`800mm × 1000mm` Reference)
- **Side-by-Side `.svg-pair` inside a `flex: 1.12–1.15` Card** (`~121mm × 208mm` inner):
  - Ratio `W : H ≈ 0.58 : 1` → Use **`viewBox="0 0 340 580"`** (`0.586`) or **`350 × 585`** (`0.598`).
- **Full-Width Single `.svg-slot` inside a `flex: 1.12` Card** (`~248mm × 212mm` inner):
  - Ratio `W : H ≈ 1.17 : 1` → Use **`viewBox="0 0 680 580"`** (`1.172`).
- **Companion `.svg-slot` Below a 4–5 Row `table.clean-tbl` inside a `flex: 0.74–0.77` Card** (`~248mm × 82mm` inner):
  - Ratio `W : H ≈ 3.00 : 1` → Set `table.clean-tbl { flex: 0 0 auto; }` and use **`viewBox="0 0 680 226"`** (`3.01`).

---

## 3. Poster Typography & Anti-Pattern Rules

| Element | Recommended Spec | Anti-Pattern to Avoid |
| :--- | :--- | :--- |
| **Poster Main Title** | `43–46pt` `Helvetica Neue`, `font-weight: 800`, dual semantic accent words | Low-contrast grey or >3 lines |
| **Section Banners** | `24–25.5pt` bold white sans on institutional gradient (`14.2mm` tall) | Inconsistent banner heights between Left & Right columns |
| **Sidebar Bullets (`Intro`/`Conc`)** | `13.6–14.2pt` `Helvetica Neue`, `line-height: 1.38`, `tabular-nums` | Mixing `16pt` serif bullets with `10pt` sans method cards |
| **Sidebar Diagram Text** | `13–16px` bold headers, `12.5–14px` stats inside `660px`-wide SVGs | Tiny `9–10px` monospace text swimming inside oversized boxes |
| **Sidebar Card Stack** | Direct `.m-card` (`flex: 0 0 auto`) + `4.2mm` `make_step_chevron_svg()` | Outer `.left-box` wrapper ("套娃边框"), stretched `.stage-card { flex: 1 }` leaving `20mm` empty card bottoms, or wide `▼ ... ▼` text ribbons |
| **Inline Numbers & Stats** | Bold colored spans (`.n-teal`, `.n-purp`, `.n-fail`, `.n-ink`) in `tabular-nums` sans | Wrapping plain numbers (`4,768`, `96.4%`, `+0.0063`) in `<code>` monospace boxes |
| **Genuine Code Identifiers** | `<code class="id-code">post_both_weeks</code>` (`0.88em` subtle slate pill) | Using monospace for ordinary English badges or percentages |
| **Rotated Y-Axis Titles** | Place `translate(12, y_mid) rotate(-90)` with `x0 ≥ 56–58` when tick labels have signs (`+0.8`, `−0.4`) | `x0 ≤ 48`, which causes rotated descenders (`y, p, (, )`) to collide with `+`/`−` tick signs |

---

## 4. 12-Point Visual & Aesthetic Audit Checklist

Inspect all 200-DPI crops generated by `scripts/render_and_audit.py` using `read_file`:

1. **Exact Single-Page Physical Mediabox**: `1 page`, exact target `pt` (`2267.72 × 2834.65 pt` for `80 × 100 cm`).
2. **3-Meter Hierarchy**: Institutional header, dual-colored title, 4-box KPI ribbon, Left visual pipeline, Right parallel tracks (`Line A || Line B`), and Bottom Convergence Bar are immediately distinguishable.
3. **Zero Nested-Box Clutter in Sidebar**: `.m-card` modules sit cleanly on the column background with uniform `~3.5–4.5mm` chevron spacing and **zero** empty white pockets at the bottom of cards.
4. **Visual Overview Infographic Present**: Cohort composition (Donut + Legend) flows via a crisp orthogonal branching arrow into solid-header overview cards.
5. **Large Diagram Typography**: Every box/bar label inside Left-Column SVGs fills its shape comfortably without tiny unreadable text.
6. **Zero SVG Letterboxing in Right Column**: Every `.svg-slot` is filled within `≤3mm` top/bottom/left/right—no `20mm+` blank white bands.
7. **Zero Stretched HTML Table Rows**: All tables use `flex: 0 0 auto` with tight `1.7mm` cell padding.
8. **Every Evidence Card Has `Result & Cause`**: Each card pairs visual evidence with both *what happened* (numbers) and *why* (mechanism).
9. **Harmonious `tabular-nums` Typography**: Zero mid-sentence `<code>` patchwork on plain numbers; tables and SVG sub-tables share the same sans font family.
10. **Zero Micro-Collisions in Plots**: Check rotated y-axis labels vs. signed tick labels (`+0.4`, `−0.4`), right-edge bar callouts vs. SVG borders, and angled x-axis cohort labels.
11. **Flush Column Bottom Alignment**: Left Column `Conclusion` bottom edge aligns cleanly with Right Column `Convergence Bar` bottom edge.
12. **Preview Artifact Synced**: If presenting a preview image in an artifact, copy the latest `_preview.png` into the artifact directory on every build so the user never sees a stale draft.
