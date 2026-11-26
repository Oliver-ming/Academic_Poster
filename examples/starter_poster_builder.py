#!/usr/bin/env python3
"""
Starter Academic Exhibition Poster Builder (80 cm x 100 cm, Two-Column + Parallel Two-Track).

Copy this script into your project's poster folder, customize the palette/text/SVGs, and run:
  python3 build_poster.py
"""

from __future__ import annotations

import sys
from pathlib import Path

SKILL_SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SKILL_SCRIPTS))

from render_and_audit import render_poster  # noqa: E402
from svg_infographics import (  # noqa: E402
    make_donut_chart_svg,
    make_orthogonal_branch_arrow_svg,
    make_step_chevron_svg,
    make_stepwise_bar_ladder_svg,
    make_strata_cards_svg,
    make_timeline_strip_svg,
)

OUT_DIR = Path(__file__).resolve().parent / "demo_output"

# Semantic Palette (Customize per institution / research theme)
C_PRIMARY = "#5B0F78"
C_PRIMARY_MID = "#7A1FA2"
C_PRIMARY_BG = "#F8F4FC"
C_PRIMARY_BORDER = "#D9C6EC"

C_TRACK_A = "#0D7A75"
C_TRACK_A_DARK = "#065F5B"
C_TRACK_A_BG = "#F2FAF9"
C_TRACK_A_BORDER = "#A7DFD8"

C_ALERT = "#C83E3B"
C_AMBER = "#C97A10"
C_INK = "#1F2937"
C_BODY = "#374151"
C_MUTED = "#6B7280"

FONT_SERIF = "Georgia, 'Times New Roman', serif"
FONT_SANS = "'Helvetica Neue', Arial, sans-serif"
FONT_MONO = "'SFMono-Regular', Menlo, Consolas, monospace"


def make_placeholder_plot_svg(w: int, h: int, title: str, subtitle: str, accent: str) -> str:
    """Aspect-locked placeholder plot SVG — replace with project-specific data SVG."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%">
  <rect x="4" y="4" width="{w-8}" height="{h-8}" rx="7" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.4"/>
  <text x="16" y="28" fill="{accent}" font-family="{FONT_SANS}" font-size="14" font-weight="800">{title}</text>
  <text x="16" y="48" fill="{C_MUTED}" font-family="{FONT_SANS}" font-size="11.4" font-weight="700">{subtitle}</text>
  <line x1="16" y1="60" x2="{w-16}" y2="60" stroke="#F1F5F9" stroke-width="1.2"/>
  <text x="{w/2:.1f}" y="{h/2:.1f}" fill="#94A3B8" font-family="{FONT_SANS}" font-size="13" font-weight="700" text-anchor="middle">
    Aspect-Locked SVG ({w} × {h})
  </text>
</svg>'''


def build_html(out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)

    timeline_svg = make_timeline_strip_svg(
        stages=[
            ("Enrolled ≤ d", "All Cohorts", "#F8FAFC", "#94A3B8", C_INK),
            ("Pre-Window", "[d − 13, d]", "#FFFFFF", C_PRIMARY_MID, C_INK),
            ("Post-Window", "[d + 1, d + 14]", C_TRACK_A_BG, C_TRACK_A, C_TRACK_A_DARK),
            ("Checkpoint", "Action Window", C_PRIMARY, "", "#FFFFFF"),
        ],
        cutoff_label="Milestone (d)",
        guardrail_text="Strict As-Of Masking · Zero Future Leakage · Reproducible Test Suite",
        c_primary=C_PRIMARY,
        c_alert=C_ALERT,
    )
    donut_svg = make_donut_chart_svg(
        slices=[
            (0.46, "#14968F", "46%"),
            (0.11, "#065F5B", "11%"),
            (0.25, C_ALERT, "25%"),
            (0.18, "#D97706", "18%"),
        ],
        center_val="N = 24k",
        center_sub="Active Risk-Set",
    )
    branch_svg = make_orthogonal_branch_arrow_svg(c_left=C_TRACK_A, c_right=C_PRIMARY)
    chev_svg = make_step_chevron_svg(c_accent=C_PRIMARY)
    strata_svg = make_strata_cards_svg(
        strata=[
            ("Stratum 1 (Zero)", "n = 2,171 · 70.8%", "607 pairs", "#FEE2E2", C_ALERT, C_ALERT, 0.23),
            ("Stratum 2 (Low)", "n = 6,741 · 37.2%", "2,140 pairs", "#FEF3C7", "#D97706", "#92400E", 0.37),
            ("Stratum 3 (High)", "n = 10,894 · 18.8%", "2,018 pairs", "#CCFBF1", C_TRACK_A, C_TRACK_A_DARK, 0.40),
        ],
        left_badge="Unsupervised Silhouette = 0.583",
        right_badge="Matched Balance SMD = −0.0003",
    )
    ladder_svg = make_stepwise_bar_ladder_svg(
        rows=[
            ("1. Baseline (B0)", 0.613, None, "#94A3B8", None, ".613 baseline"),
            ("2. + Core State (B2)", 0.657, None, "#0D9488", None, ".657 (+0.044)"),
            ("3. Deployable Arm", 0.671, 0.679, C_TRACK_A, C_TRACK_A_DARK, ".671 LR → .679 GBDT"),
            ("4. Full Retrospective*", 0.714, 0.720, C_PRIMARY_MID, C_PRIMARY, ".714 LR* → .720 GBDT*"),
        ],
        vmin=0.56,
        vmax=0.735,
        footer_banner="5× Grouped Splits · Inner Early Stopping · Deterministic Parity",
        c_primary=C_PRIMARY,
    )

    # Aspect-locked Right-Column Figures (0.58:1 twin portrait, 1.17:1 single, 3.00:1 table companion)
    fig_a1_l = make_placeholder_plot_svg(340, 580, "Fig. 2 · Temporal Trajectory", "Twin slot 340×580", C_TRACK_A_DARK)
    fig_a1_r = make_placeholder_plot_svg(365, 580, "Fig. 3 · Matched Contrasts", "Twin slot 365×580", C_TRACK_A_DARK)
    fig_a2_l = make_placeholder_plot_svg(325, 580, "Fig. 4 · Subgroup Rates", "Twin slot 325×580", C_TRACK_A_DARK)
    fig_a2_r = make_placeholder_plot_svg(390, 580, "Fig. 5 · Cross-Cohort Consistency", "Twin slot 390×580", C_TRACK_A_DARK)
    fig_a3_comp = make_placeholder_plot_svg(680, 226, "Extended Sensitivity & CI Strip", "Companion slot 680×226", C_TRACK_A_DARK)

    fig_b1_comp = make_placeholder_plot_svg(680, 228, "Interaction Sweep & Null Ablations", "Companion slot 680×228", C_PRIMARY)
    fig_b2_full = make_placeholder_plot_svg(680, 578, "Fig. 6 · Two-Model Comparison & Feature Gain", "Full card slot 680×578", C_PRIMARY)
    fig_b3_l = make_placeholder_plot_svg(350, 585, "Fig. 7 · Out-of-Distribution Transfer", "Twin slot 350×585", C_PRIMARY)
    fig_b3_r = make_placeholder_plot_svg(350, 585, "Fig. 8 · Decision Budget Curve", "Twin slot 350×585", C_PRIMARY)

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<title>Academic Exhibition Poster Starter (80x100 cm)</title>
<style>
  @page {{ size: 800mm 1000mm; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
  html, body {{ background: #27272A; color: {C_INK}; font-family: {FONT_SANS}; font-variant-numeric: tabular-nums; }}
  @media print {{ html, body {{ width: 800mm; height: 1000mm; overflow: hidden; background: #FFFFFF; }} }}
  .poster {{ width: 800mm; height: 1000mm; padding: 10mm 12mm 9mm 12mm; background: #FFFFFF; display: flex; flex-direction: column; gap: 3.8mm; overflow: hidden; position: relative; }}
  .n-teal {{ font-weight: 800; color: {C_TRACK_A_DARK}; }}
  .n-purp {{ font-weight: 800; color: {C_PRIMARY}; }}
  .n-fail {{ font-weight: 800; color: #B91C1C; }}
  .n-ink  {{ font-weight: 700; color: {C_INK}; }}
  code.id-code {{ font-family: {FONT_MONO}; font-size: 0.88em; font-weight: 600; background: rgba(15,23,42,0.055); color: #334155; padding: 0.15mm 1.1mm; border-radius: 0.9mm; }}

  /* 1. Top Banner (48mm) */
  .top-banner-wrap {{ height: 48mm; flex: 0 0 48mm; display: flex; flex-direction: column; justify-content: space-between; }}
  .top-banner {{ height: 44.2mm; background: linear-gradient(90deg, {C_PRIMARY} 0%, #782C99 54%, #B389CA 100%); display: flex; align-items: center; padding: 0 12mm; color: #FFFFFF; }}
  .uni-title {{ font-family: {FONT_SERIF}; font-size: 46pt; font-weight: 700; line-height: 1.04; }}
  .uni-sub {{ font-family: {FONT_SERIF}; font-size: 19.5pt; color: #EBDDF3; margin-top: 1mm; }}
  .silver-bar {{ height: 2.8mm; background: #C9C9C9; }}

  /* 2. Title Zone (67mm) */
  .title-zone {{ height: 67mm; flex: 0 0 67mm; display: grid; grid-template-columns: 1fr 168mm; align-items: center; gap: 6.5mm; }}
  .title-center {{ text-align: center; }}
  .poster-title {{ font-size: 44pt; font-weight: 800; line-height: 1.08; letter-spacing: -0.015em; }}
  .poster-sub {{ margin-top: 1.8mm; font-family: {FONT_SERIF}; font-style: italic; font-size: 16.5pt; color: {C_BODY}; }}
  .authors {{ margin-top: 2mm; font-family: {FONT_SERIF}; font-size: 19pt; color: #4B5563; }}
  .course-box {{ text-align: center; border-left: 0.6mm solid #D8C2E8; padding-left: 5.5mm; }}
  .course-line {{ font-family: {FONT_SERIF}; font-size: 27pt; color: #444; line-height: 1.16; }}
  .group-num {{ margin-top: 1.2mm; font-family: {FONT_SERIF}; font-size: 44pt; font-weight: 700; color: {C_PRIMARY}; }}

  /* 3. KPI Ribbon (32mm) */
  .kpi-ribbon {{ height: 32mm; flex: 0 0 32mm; display: grid; grid-template-columns: 0.96fr 1.04fr 1.04fr 1.04fr; gap: 4mm; }}
  .kpi-box {{ border-radius: 2.6mm; padding: 2.2mm 3.6mm; display: flex; flex-direction: column; justify-content: space-between; border: 0.4mm solid #D1D5DB; background: #F9FAFB; border-left: 1.8mm solid #374151; }}
  .kpi-tag {{ font-size: 10pt; font-weight: 800; text-transform: uppercase; letter-spacing: 0.05em; color: #4B5563; }}
  .kpi-val {{ font-size: 20.5pt; font-weight: 800; line-height: 1.04; }}
  .kpi-sub {{ font-size: 10.9pt; color: {C_BODY}; }}

  /* 4. Main Body Grid (789mm) */
  .body-grid {{ height: 789mm; flex: 0 0 789mm; display: grid; grid-template-columns: 244mm 1fr; gap: 9mm; position: relative; }}
  .body-grid::before {{ content: ""; position: absolute; left: 248.5mm; top: 0; bottom: 0; width: 0.55mm; background: #C4B0D4; }}
  .left-col, .right-col {{ height: 789mm; display: flex; flex-direction: column; justify-content: space-between; gap: 2.6mm; }}
  .sec-banner {{ height: 14.2mm; flex: 0 0 14.2mm; background: linear-gradient(90deg, {C_PRIMARY} 0%, #8641A8 58%, #C3A4D7 100%); color: #FFF; font-size: 25pt; font-weight: 700; display: flex; align-items: center; justify-content: center; border-radius: 1.4mm; }}

  /* Left Graphic Sidebar */
  .left-sec {{ display: flex; flex-direction: column; gap: 2mm; min-height: 0; }}
  .intro-conc-card {{ background: #FCFAFE; border: 0.42mm solid #E3D9EE; border-radius: 2.8mm; padding: 3.6mm 3.8mm; display: flex; flex-direction: column; gap: 2.6mm; }}
  .clean-bullets {{ list-style: none; display: flex; flex-direction: column; gap: 2.2mm; }}
  .clean-bullets li {{ position: relative; padding-left: 4.6mm; font-size: 13.8pt; line-height: 1.38; }}
  .clean-bullets li::before {{ content: "•"; position: absolute; left: 0.2mm; color: {C_PRIMARY_MID}; font-weight: 900; }}
  .methods-stack {{ flex: 1 1 0; min-height: 0; display: flex; flex-direction: column; justify-content: space-between; }}
  .m-chev {{ height: 4.2mm; flex: 0 0 4.2mm; display: flex; align-items: center; justify-content: center; }}
  .m-card {{ background: #FFF; border: 0.44mm solid #D8CEE8; border-radius: 2.8mm; padding: 3mm 3.5mm; display: flex; flex-direction: column; gap: 2mm; }}
  .m-hdr {{ display: flex; align-items: center; gap: 2.2mm; font-size: 14.4pt; font-weight: 800; color: {C_PRIMARY}; }}
  .m-num {{ display: inline-flex; align-items: center; justify-content: center; width: 6.2mm; height: 6.2mm; border-radius: 1.4mm; background: {C_PRIMARY}; color: #FFF; font-size: 12pt; }}
  .donut-row {{ display: grid; grid-template-columns: 72mm 1fr; align-items: center; gap: 3.2mm; }}
  .overview-two-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 3.4mm; }}
  .ov-card {{ border-radius: 2.8mm; overflow: hidden; display: flex; flex-direction: column; border: 0.52mm solid {C_TRACK_A}; background: #F4FCFB; }}
  .ov-card.ov-b {{ border-color: {C_PRIMARY}; background: #FAF6FD; }}
  .ov-top {{ padding: 2.5mm; text-align: center; font-size: 12.5pt; font-weight: 800; color: #FFF; background: {C_TRACK_A}; }}
  .ov-card.ov-b .ov-top {{ background: {C_PRIMARY}; }}
  .ov-body {{ padding: 3mm; font-size: 12.2pt; line-height: 1.35; display: flex; flex-direction: column; justify-content: space-between; gap: 2.4mm; flex: 1; }}
  .ov-role {{ border-radius: 1.8mm; padding: 2mm; text-align: center; font-size: 11.6pt; font-weight: 800; background: #D5F6F0; color: {C_TRACK_A_DARK}; }}
  .ov-card.ov-b .ov-role {{ background: #EDE2F8; color: {C_PRIMARY}; }}
  .feat-grid-v2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 2.4mm; }}
  .feat-card-v2 {{ background: #F8FAFC; border: 0.38mm solid #E2E8F0; border-radius: 1.8mm; padding: 2.8mm; font-size: 12pt; line-height: 1.34; }}

  /* Right Parallel Canvas */
  .fork-banner {{ height: 13.5mm; flex: 0 0 13.5mm; background: linear-gradient(90deg, #E6FFFA 0%, #F5F3FF 50%, #F3E8FF 100%); border: 0.45mm solid #C4B0D4; border-radius: 2.2mm; padding: 0 3.6mm; display: flex; align-items: center; justify-content: space-between; font-size: 11.3pt; font-weight: 700; }}
  .parallel-grid {{ flex: 1 1 0; min-height: 0; display: grid; grid-template-columns: 1fr 1fr; gap: 4.4mm; }}
  .line-col {{ border-radius: 3.2mm; padding: 2.6mm 3mm; display: flex; flex-direction: column; justify-content: space-between; gap: 2.2mm; min-height: 0; background: {C_TRACK_A_BG}; border: 0.55mm solid {C_TRACK_A_BORDER}; border-top: 2.6mm solid {C_TRACK_A}; }}
  .line-col.line-b {{ background: {C_PRIMARY_BG}; border-color: {C_PRIMARY_BORDER}; border-top-color: {C_PRIMARY}; }}
  .line-hdr {{ display: flex; align-items: center; justify-content: space-between; padding-bottom: 1.2mm; border-bottom: 0.4mm solid rgba(0,0,0,0.1); }}
  .line-title {{ font-size: 16.5pt; font-weight: 800; color: {C_TRACK_A_DARK}; }}
  .line-col.line-b .line-title {{ color: {C_PRIMARY}; }}
  .line-badge {{ font-size: 10pt; font-weight: 800; color: #FFF; background: {C_TRACK_A}; padding: 0.8mm 2.4mm; border-radius: 999px; }}
  .line-col.line-b .line-badge {{ background: {C_PRIMARY}; }}
  .ev-card {{ background: #FFF; border: 0.35mm solid #E5E7EB; border-radius: 2.3mm; padding: 1.9mm 2.2mm; display: flex; flex-direction: column; justify-content: space-between; gap: 1.4mm; min-height: 0; }}
  .ev-head {{ font-size: 13pt; font-weight: 800; color: {C_TRACK_A_DARK}; padding-bottom: 0.8mm; border-bottom: 0.3mm solid #F1F5F9; }}
  .line-col.line-b .ev-head {{ color: {C_PRIMARY}; }}
  .svg-pair {{ flex: 1 1 0; min-height: 0; display: grid; gap: 2mm; }}
  .svg-slot {{ min-height: 0; background: #FCFCFD; border: 0.25mm solid #F1F5F9; border-radius: 1.6mm; padding: 0.5mm; display: flex; align-items: center; justify-content: center; }}
  .svg-slot svg {{ width: 100%; height: 100%; display: block; }}
  .why-box {{ border-radius: 1.6mm; padding: 1.8mm 2.2mm; font-size: 11.2pt; line-height: 1.31; background: #F0FDFA; border-left: 1.4mm solid {C_TRACK_A}; }}
  .line-col.line-b .why-box {{ background: #FAF5FF; border-left-color: {C_PRIMARY_MID}; }}
  table.clean-tbl {{ width: 100%; border-collapse: collapse; font-size: 11.2pt; flex: 0 0 auto; }}
  table.clean-tbl th {{ background: #CCFBF1; color: {C_TRACK_A_DARK}; font-weight: 800; padding: 1.7mm 1.1mm; border: 0.3mm solid #FFF; }}
  .line-col.line-b table.clean-tbl th {{ background: #E9D8F4; color: {C_PRIMARY}; }}
  table.clean-tbl td {{ padding: 1.75mm 1.1mm; border: 0.3mm solid #FFF; background: #F8FAFC; text-align: center; }}
  table.clean-tbl td.row-lbl {{ text-align: left; font-weight: 700; background: #F1F5F9; }}
  .converge-bar {{ height: 40mm; flex: 0 0 40mm; background: linear-gradient(90deg, #ECFEFF 0%, #FAF5FF 52%, #FFFBEB 100%); border: 0.55mm solid #9F7AEA; border-radius: 2.8mm; padding: 1.8mm 3mm; display: flex; flex-direction: column; justify-content: space-between; }}
  .converge-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 2.4mm; flex: 1; padding-top: 1mm; }}
  .conv-card {{ background: #FFF; border: 0.3mm solid #E5E7EB; border-radius: 1.6mm; padding: 1.5mm 2mm; font-size: 10.8pt; line-height: 1.26; }}

  /* 5. Footer (29mm) */
  .footer-wrap {{ height: 29mm; flex: 0 0 29mm; display: flex; flex-direction: column; justify-content: space-between; }}
  .ref-row {{ display: grid; grid-template-columns: 94mm 1fr; gap: 5mm; align-items: center; padding-top: 1mm; border-top: 0.4mm solid #E5E7EB; }}
  .ref-badge {{ height: 19mm; background: linear-gradient(90deg, {C_PRIMARY} 0%, #B58DCC 100%); color: #FFF; font-size: 23.5pt; font-weight: 700; display: flex; align-items: center; justify-content: center; border-radius: 1.2mm; }}
  .ref-list {{ font-family: {FONT_SERIF}; font-size: 12.6pt; line-height: 1.26; color: #4B5563; }}
  .bottom-rule {{ height: 4.8mm; background: {C_PRIMARY}; }}
</style>
</head>
<body>
<div class="poster">
  <div class="top-banner-wrap">
    <header class="top-banner"><div><div class="uni-title">INSTITUTION NAME</div><div class="uni-sub">Department / School Full Name</div></div></header>
    <div class="silver-bar"></div>
  </div>
  <section class="title-zone">
    <div class="title-center">
      <h1 class="poster-title"><span style="color:{C_TRACK_A};">Track A Theme</span> &amp; <span style="color:{C_PRIMARY};">Track B Theme</span>:<br/>A Parallel Two-Line Exhibition Study</h1>
      <div class="poster-sub">One-sentence guiding research question linking mechanism and operational utility</div>
      <div class="authors"><strong>Author One</strong>¹ · <strong>Author Two</strong>¹ · <strong>Author Three</strong>¹ &nbsp;|&nbsp; ¹ Institution</div>
    </div>
    <div class="course-box"><div class="course-line">COURSE 101</div><div class="course-line">Topic Area</div><div class="group-num">Group 01</div></div>
  </section>
  <section class="kpi-ribbon">
    <div class="kpi-box"><div class="kpi-tag">Shared Dataset</div><div class="kpi-val">19,806</div><div class="kpi-sub">Zero future leakage · 19 cohorts</div></div>
    <div class="kpi-box" style="background:{C_TRACK_A_BG};border-left-color:{C_TRACK_A};"><div class="kpi-tag">Track A · Explanatory</div><div class="kpi-val" style="color:{C_TRACK_A};">4,768 pairs</div><div class="kpi-sub">1:1 equal-volume matching</div></div>
    <div class="kpi-box" style="background:{C_PRIMARY_BG};border-left-color:{C_PRIMARY};"><div class="kpi-tag">Track B · Predictive</div><div class="kpi-val" style="color:{C_PRIMARY};">0.714 → 0.720</div><div class="kpi-sub">Linear vs. GBDT across 5 splits</div></div>
    <div class="kpi-box"><div class="kpi-tag">Convergent Action</div><div class="kpi-val" style="color:{C_PRIMARY};">96.4% P</div><div class="kpi-sub">Top-5% actionable shortlist</div></div>
  </section>
  <main class="body-grid">
    <div class="left-col">
      <section class="left-sec" style="flex:0 0 auto;">
        <div class="sec-banner">Introduction</div>
        <div class="intro-conc-card">
          <ul class="clean-bullets">
            <li>State the operational intervention window and why naive raw logs confound volume with schedule.</li>
            <li>Frame how two co-equal analytical tracks share one leak-free timeline to answer both <em>why</em> and <em>whom</em>:</li>
          </ul>
          <div style="height:35mm;">{timeline_svg}</div>
        </div>
      </section>
      <section class="left-sec" style="flex:1 1 0;">
        <div class="sec-banner">Methods · Visual Pipeline &amp; Models</div>
        <div class="methods-stack">
          <div class="m-card">
            <div class="m-hdr"><span class="m-num">1</span>Cohort Filtering &amp; Parallel Two-Line Division</div>
            <div class="donut-row"><div style="height:66mm;">{donut_svg}</div><div style="font-size:12.6pt;line-height:1.38;"><strong>Cohort Composition:</strong><br/>• Group A (56.8%)<br/>• Group B (25.3%)<br/>• Excluded / Censored (17.9%)</div></div>
            <div style="height:8mm;">{branch_svg}</div>
            <div class="overview-two-grid">
              <div class="ov-card"><div class="ov-top">TRACK A · EXPLANATORY</div><div class="ov-body"><div>• Within-cohort 1:1 matching<br/>• Holm FWER paired contrasts</div><div class="ov-role">Role: Proves Mechanism → Track A</div></div></div>
              <div class="ov-card ov-b"><div class="ov-top">TRACK B · PREDICTIVE</div><div class="ov-body"><div>• Disjoint splits, 0 leakage<br/>• Stepwise ablations &amp; OOD transfer</div><div class="ov-role">Role: Ranks Triage → Track B</div></div></div>
            </div>
          </div>
          <div class="m-chev">{chev_svg}</div>
          <div class="m-card">
            <div class="m-hdr"><span class="m-num">2</span>Orthogonal Feature Engineering</div>
            <div class="feat-grid-v2">
              <div class="feat-card-v2"><strong>Volume Block (5 cols)</strong><br/>Totals, log transforms, baseline rate.</div>
              <div class="feat-card-v2"><strong>Shape Block (7 cols)</strong><br/>Divided by volume to isolate timing.</div>
              <div class="feat-card-v2"><strong>Milestone Block (6 cols)</strong><br/>As-of status, delay, masked score*.</div>
              <div class="feat-card-v2"><strong>State-Switch (1 col)</strong><br/>Gate interaction term + null checks.</div>
            </div>
          </div>
          <div class="m-chev">{chev_svg}</div>
          <div class="m-card"><div class="m-hdr"><span class="m-num" style="background:{C_TRACK_A};">3</span>Track A · Unsupervised Strata &amp; Pairing</div><div style="height:58mm;">{strata_svg}</div></div>
          <div class="m-chev">{chev_svg}</div>
          <div class="m-card"><div class="m-hdr"><span class="m-num">4</span>Track B · Stepwise Metric Progression</div><div style="height:60mm;">{ladder_svg}</div></div>
        </div>
      </section>
      <section class="left-sec" style="flex:0 0 auto;">
        <div class="sec-banner">Conclusion</div>
        <div class="intro-conc-card">
          <ul class="clean-bullets">
            <li><span class="n-purp">Predictive Track:</span> Summarize sufficiency of compact orthogonal features and model agreement.</li>
            <li><span class="n-teal">Explanatory Track:</span> Summarize matched behavioural contrast and concrete intervention prompts.</li>
            <li><span class="n-fail">Boundary:</span> State strictest control attrition and prospective trial requirement honestly.</li>
          </ul>
        </div>
      </section>
    </div>
    <div class="right-col">
      <div class="sec-banner">Results · Parallel Evidence &amp; Mechanistic Analysis</div>
      <div class="fork-banner"><span class="n-teal">◄══ TRACK A: Explains HOW &amp; WHY</span><span>║ SHARED TIMELINE ║</span><span class="n-purp">TRACK B: Ranks WHOM to Contact ══►</span></div>
      <div class="parallel-grid">
        <section class="line-col">
          <div class="line-hdr"><h2 class="line-title">TRACK A · EXPLANATORY</h2><span class="line-badge">4,768 Matched Pairs</span></div>
          <div class="ev-card" style="flex:1.15 1 0;"><div class="ev-head">A1 · Primary Matched Contrasts</div><div class="svg-pair" style="grid-template-columns:0.95fr 1.05fr;"><div class="svg-slot">{fig_a1_l}</div><div class="svg-slot">{fig_a1_r}</div></div><div class="why-box"><strong>Result &amp; Cause:</strong> State key contrast (<span class="n-teal">−0.37d</span>, <span class="n-fail">+0.39d</span>) and explain the underlying mechanism.</div></div>
          <div class="ev-card" style="flex:1.15 1 0;"><div class="ev-head">A2 · Strata &amp; Cohort Unanimity</div><div class="svg-pair" style="grid-template-columns:0.90fr 1.10fr;"><div class="svg-slot">{fig_a2_l}</div><div class="svg-slot">{fig_a2_r}</div></div><div class="why-box"><strong>Result &amp; Cause:</strong> Explain subgroup divergence and 19/19 cross-cohort sign consistency.</div></div>
          <div class="ev-card" style="flex:0.74 1 0;"><div class="ev-head">A3 · Progressive Confounder Controls (Tab. 1)</div><table class="clean-tbl"><thead><tr><th>Control Tier</th><th>Pairs</th><th>Delta 1</th><th>Delta 2</th><th>Status</th></tr></thead><tbody><tr><td class="row-lbl">T1 · Primary</td><td>4,768</td><td>−0.37d</td><td>+0.39d</td><td>Holds (p=.006)</td></tr><tr><td class="row-lbl">T4 · Joint Strict*</td><td>410*</td><td>−0.28d</td><td>+0.22d</td><td>Boundary Check</td></tr></tbody></table><div class="svg-slot" style="flex:1 1 0;">{fig_a3_comp}</div><div class="why-box"><strong>Result &amp; Cause:</strong> Explain what survives strict controls and why sample attrition widens CIs.</div></div>
        </section>
        <section class="line-col line-b">
          <div class="line-hdr"><h2 class="line-title">TRACK B · PREDICTIVE</h2><span class="line-badge">19,806 Disjoint Cohort</span></div>
          <div class="ev-card" style="flex:0.77 1 0;"><div class="ev-head">B1 · Orthogonal &amp; Interaction Ablations (Tab. 2)</div><table class="clean-tbl"><thead><tr><th>Ablation Step</th><th>Cols</th><th>5-Split AP</th><th>Delta AP (95% CI)</th></tr></thead><tbody><tr><td class="row-lbl">Volume → +Orthogonal Shape</td><td>—</td><td>.6568 → .6701</td><td>+.0132 [+.007, +.022]</td></tr><tr><td class="row-lbl">Additive → +1 State Switch*</td><td>37→38</td><td>.7063 → .7136</td><td>+.0073 [+.003, +.013]</td></tr></tbody></table><div class="svg-slot" style="flex:1 1 0;">{fig_b1_comp}</div><div class="why-box"><strong>Result &amp; Cause:</strong> Explain why one domain interaction captures the signal while null families add 0.</div></div>
          <div class="ev-card" style="flex:1.115 1 0;"><div class="ev-head">B2 · Controlled Two-Model Duel</div><div class="svg-slot" style="flex:1 1 0;">{fig_b2_full}</div><div class="why-box"><strong>Result &amp; Cause:</strong> Explain why both models crown the same #1 feature and where GBDT gains its edge (<code class="id-code">feature_name</code>).</div></div>
          <div class="ev-card" style="flex:1.115 1 0;"><div class="ev-head">B3 · Unseen-Domain Transfer &amp; Decision Curve</div><div class="svg-pair" style="grid-template-columns:1fr 1fr;"><div class="svg-slot">{fig_b3_l}</div><div class="svg-slot">{fig_b3_r}</div></div><div class="why-box"><strong>Result &amp; Cause:</strong> Report unseen-domain lift and Top-K% operating precision vs. baseline.</div></div>
        </section>
      </div>
      <div class="converge-bar">
        <div style="display:flex;justify-content:space-between;font-size:11.6pt;font-weight:800;color:{C_PRIMARY};"><span>╰══► TRACK A EXPLAINS WHAT TO ASK</span><span>▼ CONVERGENT ACTIONABLE PROTOCOL ▼</span><span>TRACK B RANKS WHOM TO PRIORITIZE ◄══╯</span></div>
        <div class="converge-grid">
          <div class="conv-card"><strong>1. Priority Triage</strong><br/>Top-5% shortlist reaches 96.4% precision.</div>
          <div class="conv-card"><strong>2. Profile A Action</strong><br/>Verify submission receipt on inactive cases.</div>
          <div class="conv-card"><strong>3. Profile B Action</strong><br/>Pacing check-in for late/drop-off cases.</div>
          <div class="conv-card"><strong>4. Guardrail</strong><br/> Observational split gain ≠ causal effect sign.</div>
        </div>
      </div>
    </div>
  </main>
  <footer class="footer-wrap">
    <div class="ref-row"><div class="ref-badge">Reference</div><div class="ref-list">[1] Author et al. (2026). Title. <em>Journal</em>. &nbsp;·&nbsp; [2] Dataset Reference (2017). <em>Scientific Data</em>.</div></div>
    <div class="bottom-rule"></div>
  </footer>
</div>
</body>
</html>'''
    html_path = out_dir / "Poster_80x100cm.html"
    html_path.write_text(html, encoding="utf-8")
    return html_path


if __name__ == "__main__":
    hp = build_html(OUT_DIR)
    render_poster(
        html_path=hp,
        pdf_path=OUT_DIR / "Poster_80x100cm.pdf",
        svg_path=OUT_DIR / "Poster_80x100cm.svg",
        preview_path=OUT_DIR / "Poster_80x100cm_preview.png",
        crops_dir=OUT_DIR / "audit_crops",
    )
