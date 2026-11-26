#!/usr/bin/env python3
"""
Reusable Publication-Grade Vector SVG Infographics for Academic Exhibition Posters.

Provides clean, dependency-free SVG generators with large, exhibition-readable typography:
  - make_timeline_strip_svg(): Shared timeline / observation window + guardrail banner
  - make_donut_chart_svg(): Multi-slice proportional donut chart with center KPI & slice labels
  - make_orthogonal_branch_arrow_svg(): Two-way color-coded orthogonal branching connector (┬)
  - make_step_chevron_svg(): Minimalist pill-circle chevron divider between stacked modules
  - make_strata_cards_svg(): Proportional 3-stratum clustering/subgroup cards + summary badges
  - make_stepwise_bar_ladder_svg(): Horizontal metric progression & two-model overlay ladder
"""

from __future__ import annotations

import html as html_lib
import math
from typing import Sequence

FONT_SANS = "'Helvetica Neue', Arial, sans-serif"
FONT_MONO = "'SFMono-Regular', Menlo, Consolas, monospace"


def esc(s: str) -> str:
    return html_lib.escape(str(s), quote=True)


def make_timeline_strip_svg(
    stages: Sequence[tuple[str, str, str, str, str]],
    cutoff_label: str = "Cutoff (d)",
    cutoff_x: float = 297.0,
    guardrail_text: str = "Strict As-Of Masking · Zero Future Leakage · Unit & Permutation Verified",
    c_primary: str = "#5B0F78",
    c_alert: str = "#C83E3B",
    c_ink: str = "#1F2937",
) -> str:
    """
    Build a 670x160 (4.19:1) 4-box timeline strip with a vertical cutoff marker and guardrail bar.

    `stages`: 4 tuples of (title, subtitle, fill_hex, stroke_hex_or_empty, text_hex_override_or_empty).
    """
    boxes = [
        (2, 126),
        (136, 152),
        (306, 174),
        (488, 180),
    ]
    elems: list[str] = []
    for (bx, bw), (title, sub, fill, stroke, txt_col) in zip(boxes, stages):
        cx = bx + bw / 2.0
        t_main = txt_col if txt_col else ("#FFFFFF" if not stroke else c_ink)
        t_sub = "#EBDDF3" if not stroke and txt_col == "#FFFFFF" else (stroke if stroke else "#6B7280")
        stroke_attr = f' stroke="{stroke}" stroke-width="2.1"' if stroke else ""
        elems.append(
            f'<rect x="{bx}" y="6" width="{bw}" height="82" rx="8" fill="{fill}"{stroke_attr}/>'
            f'<text x="{cx:.1f}" y="40" fill="{t_main}" font-family="{FONT_SANS}" font-size="15.6" font-weight="800" text-anchor="middle">{esc(title)}</text>'
            f'<text x="{cx:.1f}" y="67" fill="{t_sub}" font-family="{FONT_SANS}" font-size="13.8" font-weight="700" text-anchor="middle">{esc(sub)}</text>'
        )

    elems.append(
        f'<line x1="{cutoff_x:.1f}" y1="0" x2="{cutoff_x:.1f}" y2="95" stroke="{c_alert}" stroke-width="3.5"/>'
        f'<rect x="{cutoff_x - 54:.1f}" y="90" width="108" height="25" rx="5.5" fill="{c_alert}"/>'
        f'<text x="{cutoff_x:.1f}" y="107" fill="#FFFFFF" font-family="{FONT_SANS}" font-size="12.8" font-weight="800" text-anchor="middle">{esc(cutoff_label)}</text>'
        f'<rect x="2" y="123" width="666" height="33" rx="6.5" fill="#F5F0FA" stroke="#D8B4FE" stroke-width="1.4"/>'
        f'<text x="335" y="144" fill="{c_primary}" font-family="{FONT_SANS}" font-size="12.8" font-weight="700" text-anchor="middle">{esc(guardrail_text)}</text>'
    )
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 670 160" width="100%" height="100%">{"".join(elems)}</svg>'


def make_donut_chart_svg(
    slices: Sequence[tuple[float, str, str]],
    center_val: str,
    center_sub: str,
    c_ink: str = "#1F2937",
    c_muted: str = "#6B7280",
) -> str:
    """
    Build a crisp 212x204 multi-slice vector donut chart.

    `slices`: list of (fraction_summing_to_1, color_hex, slice_label_text).
    """
    cx, cy, r_out, r_in = 106.0, 102.0, 94.0, 52.0
    total = sum(f for f, _, _ in slices) or 1.0
    paths: list[str] = []
    labels: list[str] = []
    ang = -90.0

    for frac, col, lbl in slices:
        d_ang = (frac / total) * 360.0
        a0, a1 = math.radians(ang), math.radians(ang + d_ang)
        am = math.radians(ang + d_ang / 2.0)
        large = 1 if d_ang > 180.0 else 0

        x0_o, y0_o = cx + r_out * math.cos(a0), cy + r_out * math.sin(a0)
        x1_o, y1_o = cx + r_out * math.cos(a1), cy + r_out * math.sin(a1)
        x1_i, y1_i = cx + r_in * math.cos(a1), cy + r_in * math.sin(a1)
        x0_i, y0_i = cx + r_in * math.cos(a0), cy + r_in * math.sin(a0)

        d_str = (
            f"M {x0_o:.2f} {y0_o:.2f} "
            f"A {r_out:.1f} {r_out:.1f} 0 {large} 1 {x1_o:.2f} {y1_o:.2f} "
            f"L {x1_i:.2f} {y1_i:.2f} "
            f"A {r_in:.1f} {r_in:.1f} 0 {large} 0 {x0_i:.2f} {y0_i:.2f} Z"
        )
        paths.append(f'<path d="{d_str}" fill="{col}" stroke="#FFFFFF" stroke-width="2.4" stroke-linejoin="round"/>')

        if d_ang >= 24.0 and lbl:
            rm = (r_out + r_in) / 2.0
            lx, ly = cx + rm * math.cos(am), cy + rm * math.sin(am) + 5.2
            labels.append(
                f'<text x="{lx:.1f}" y="{ly:.1f}" fill="#FFFFFF" font-family="{FONT_SANS}" '
                f'font-size="15.2" font-weight="800" text-anchor="middle">{esc(lbl)}</text>'
            )
        ang += d_ang

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 212 204" width="100%" height="100%">'
        f'{"".join(paths)}{"".join(labels)}'
        f'<text x="{cx:.1f}" y="{cy-2:.1f}" fill="{c_ink}" font-family="{FONT_SANS}" font-size="22" font-weight="800" text-anchor="middle">{esc(center_val)}</text>'
        f'<text x="{cx:.1f}" y="{cy+16.5:.1f}" fill="{c_muted}" font-family="{FONT_SANS}" font-size="12.6" font-weight="700" text-anchor="middle">{esc(center_sub)}</text>'
        f"</svg>"
    )


def make_orthogonal_branch_arrow_svg(
    c_left: str = "#0D7A75",
    c_right: str = "#5B0F78",
) -> str:
    """Orthogonal two-way branching connector (670x34) from one shared card into two side-by-side cards."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 670 34" width="100%" height="100%">
  <line x1="335" y1="0" x2="335" y2="14" stroke="{c_right}" stroke-width="3.8"/>
  <path d="M 335 14 L 164 14 L 164 25" fill="none" stroke="{c_left}" stroke-width="3.8" stroke-linejoin="round"/>
  <polygon points="164,34 156,22 172,22" fill="{c_left}"/>
  <path d="M 335 14 L 506 14 L 506 25" fill="none" stroke="{c_right}" stroke-width="3.8" stroke-linejoin="round"/>
  <polygon points="506,34 498,22 514,22" fill="{c_right}"/>
</svg>'''


def make_step_chevron_svg(
    c_accent: str = "#5B0F78",
    c_fill: str = "#F3E8FF",
    c_border: str = "#C4B5FD",
) -> str:
    """Minimalist centered pill-circle chevron connector (120x18) between stacked sidebar cards."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 18" width="42mm" height="4.2mm">
  <line x1="8" y1="9" x2="46" y2="9" stroke="#D8CEE8" stroke-width="1.5"/>
  <line x1="74" y1="9" x2="112" y2="9" stroke="#D8CEE8" stroke-width="1.5"/>
  <rect x="48" y="1.5" width="24" height="15" rx="7.5" fill="{c_fill}" stroke="{c_border}" stroke-width="1.3"/>
  <path d="M 56 6.8 L 60 11.4 L 64 6.8" fill="none" stroke="{c_accent}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>
</svg>'''


def make_strata_cards_svg(
    strata: Sequence[tuple[str, str, str, str, str, str, float]],
    left_badge: str,
    right_badge: str,
    c_badge_fg: str = "#065F5B",
    c_badge_bg: str = "#F0FDFA",
    c_badge_border: str = "#99E6DF",
) -> str:
    """
    Build a 660x167 proportional 3-stratum diagram + bottom two-badge summary strip.

    `strata`: list of (title, stat_line, pill_text, bg_hex, border_hex, title_hex, width_weight).
    """
    total_w = 656.0 - 8.0 * (len(strata) - 1)
    w_sum = sum(s[6] for s in strata) or 1.0
    elems: list[str] = []
    cur_x = 2.0

    for title, stat, pill, bg, bdr, th, wt in strata:
        sw = total_w * (wt / w_sum)
        cx = cur_x + sw / 2.0
        pw = min(sw - 22.0, max(116.0, sw * 0.68))
        elems.append(
            f'<rect x="{cur_x:.1f}" y="4" width="{sw:.1f}" height="106" rx="8.5" fill="{bg}" stroke="{bdr}" stroke-width="2"/>'
            f'<text x="{cx:.1f}" y="33" fill="{th}" font-family="{FONT_SANS}" font-size="15.2" font-weight="800" text-anchor="middle">{esc(title)}</text>'
            f'<text x="{cx:.1f}" y="61" fill="#1F2937" font-family="{FONT_SANS}" font-size="13.8" font-weight="700" text-anchor="middle">{esc(stat)}</text>'
            f'<rect x="{cx - pw/2:.1f}" y="74" width="{pw:.1f}" height="26" rx="5.5" fill="#FFFFFF" opacity="0.92"/>'
            f'<text x="{cx:.1f}" y="92" fill="{th}" font-family="{FONT_SANS}" font-size="13.2" font-weight="800" text-anchor="middle">{esc(pill)}</text>'
        )
        cur_x += sw + 8.0

    elems.append(
        f'<rect x="2" y="120" width="298" height="43" rx="7" fill="{c_badge_bg}" stroke="{c_badge_border}" stroke-width="1.5"/>'
        f'<text x="151" y="147" fill="{c_badge_fg}" font-family="{FONT_SANS}" font-size="13.2" font-weight="800" text-anchor="middle">{esc(left_badge)}</text>'
        f'<rect x="308" y="120" width="350" height="43" rx="7" fill="{c_badge_bg}" stroke="{c_badge_border}" stroke-width="1.5"/>'
        f'<text x="483" y="147" fill="{c_badge_fg}" font-family="{FONT_SANS}" font-size="13.2" font-weight="800" text-anchor="middle">{esc(right_badge)}</text>'
    )
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 167" width="100%" height="100%">{"".join(elems)}</svg>'


def make_stepwise_bar_ladder_svg(
    rows: Sequence[tuple[str, float, float | None, str, str | None, str]],
    vmin: float,
    vmax: float,
    footer_banner: str,
    c_primary: str = "#5B0F78",
) -> str:
    """
    Build a 660x174 horizontal metric progression bar ladder with optional 2nd-model extension bars.

    `rows`: up to 4 tuples of (row_label, val_base, val_ext_or_None, col_base, col_ext_or_None, text_tag).
    """
    x0 = 192.0
    span = max(vmax - vmin, 1e-6)

    def bw(v: float) -> float:
        return max(4.0, ((v - vmin) / span) * 292.0)

    elems: list[str] = []
    for frac in (0.25, 0.55, 0.85):
        gx = x0 + frac * 292.0
        elems.append(f'<line x1="{gx:.1f}" y1="6" x2="{gx:.1f}" y2="126" stroke="#E5E7EB" stroke-width="1.3" stroke-dasharray="3,2"/>')

    for idx, (lbl, v1, v2, c1, c2, tag) in enumerate(rows[:4]):
        ry = 8 + idx * 30.5
        w1 = bw(v1)
        elems.append(
            f'<text x="184" y="{ry+16}" fill="#1F2937" font-family="{FONT_SANS}" font-size="14" font-weight="800" text-anchor="end">{esc(lbl)}</text>'
            f'<rect x="{x0:.1f}" y="{ry}" width="{w1:.1f}" height="23" rx="4.5" fill="{c1}"/>'
        )
        end_x = x0 + w1
        tcol = c2 if c2 else (c1 if c1 != "#94A3B8" else "#374151")
        if v2 is not None and c2 is not None and v2 > v1:
            w2 = bw(v2)
            elems.append(f'<rect x="{x0 + w1 - 2:.1f}" y="{ry}" width="{w2 - w1 + 2:.1f}" height="23" rx="4.5" fill="{c2}"/>')
            end_x = x0 + w2
        elems.append(
            f'<text x="{end_x + 8:.1f}" y="{ry+16}" fill="{tcol}" font-family="{FONT_SANS}" font-size="13.6" font-weight="800">{esc(tag)}</text>'
        )

    elems.append(
        f'<rect x="2" y="134" width="656" height="36" rx="7" fill="#FAF5FF" stroke="#D8B4FE" stroke-width="1.5"/>'
        f'<text x="330" y="157" fill="{c_primary}" font-family="{FONT_SANS}" font-size="13.2" font-weight="800" text-anchor="middle">{esc(footer_banner)}</text>'
    )
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 174" width="100%" height="100%">{"".join(elems)}</svg>'
