#!/usr/bin/env python3
"""
Render HTML5/CSS3/SVG Academic Poster to Exact-Millimeter 1-Page Vector PDF, Editable SVG,
High-Resolution Preview PNG, and 200-DPI Multi-Zone Visual Audit Crops.

Usage:
  python3 render_and_audit.py \
    --html Poster_80x100cm.html \
    --pdf Poster_80x100cm.pdf \
    --svg Poster_80x100cm.svg \
    --preview Poster_80x100cm_preview.png \
    --crops-dir ./audit_crops \
    --width-mm 800 --height-mm 1000
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
from pathlib import Path

import fitz  # PyMuPDF
from pypdf import PdfReader, PdfWriter

BROWSER_CANDIDATES = [
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "microsoft-edge",
    "google-chrome",
    "chromium",
    "chromium-browser",
]


def find_browser(explicit: str | None = None) -> str:
    if explicit:
        return explicit
    for cand in BROWSER_CANDIDATES:
        if Path(cand).exists() or shutil.which(cand):
            return cand
    raise FileNotFoundError(
        "No Chromium-based browser (Microsoft Edge / Google Chrome / Chromium) found for --print-to-pdf."
    )


def render_poster(
    html_path: Path,
    pdf_path: Path,
    svg_path: Path | None = None,
    preview_path: Path | None = None,
    sync_preview_path: Path | None = None,
    crops_dir: Path | None = None,
    width_mm: float = 800.0,
    height_mm: float = 1000.0,
    browser_bin: str | None = None,
    preview_dpi: int = 144,
    crop_dpi: int = 200,
) -> None:
    html_path = html_path.resolve()
    pdf_path = pdf_path.resolve()
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    raw_pdf = pdf_path.parent / "_raw_chromium_print.pdf"
    raw_pdf.unlink(missing_ok=True)

    browser = find_browser(browser_bin)
    cmd = [
        browser,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={raw_pdf}",
        html_path.as_uri(),
    ]
    # Note: On macOS, headless Edge/Chrome may exit with code 2 on teardown watchdog AFTER writing a valid PDF.
    res = subprocess.run(cmd, check=False)
    if not (raw_pdf.exists() and raw_pdf.stat().st_size > 50_000):
        raise RuntimeError(f"Headless print-to-pdf failed (exit code {res.returncode}) for {html_path}")

    target_w = width_mm / 25.4 * 72.0
    target_h = height_mm / 25.4 * 72.0

    reader = PdfReader(str(raw_pdf))
    if len(reader.pages) != 1:
        raw_pdf.unlink(missing_ok=True)
        raise AssertionError(
            f"Poster overflowed onto {len(reader.pages)} pages! Must be exactly 1 page ({width_mm}x{height_mm} mm)."
        )

    writer = PdfWriter()
    page = reader.pages[0]
    cur_w = float(page.mediabox.width)
    cur_h = float(page.mediabox.height)
    if abs(cur_w - target_w) > 0.01 or abs(cur_h - target_h) > 0.01:
        page.scale_to(target_w, target_h)
    writer.add_page(page)
    with open(pdf_path, "wb") as f:
        writer.write(f)
    raw_pdf.unlink(missing_ok=True)

    doc = fitz.open(str(pdf_path))
    p0 = doc[0]
    w_pt, h_pt = p0.rect.width, p0.rect.height
    print(f"[OK] PDF: {pdf_path} (1 page, {w_pt:.2f} x {h_pt:.2f} pt = {width_mm:.1f} x {height_mm:.1f} mm, {pdf_path.stat().st_size:,} B)")

    if svg_path is not None:
        svg_path = svg_path.resolve()
        svg_str = p0.get_svg_image(text_as_path=False)
        svg_str = re.sub(
            r'width="[^"]+"\s+height="[^"]+"',
            f'width="{width_mm:g}mm" height="{height_mm:g}mm"',
            svg_str,
            count=1,
        )
        svg_path.write_text(svg_str, encoding="utf-8")
        print(f"[OK] Editable SVG: {svg_path} ({svg_path.stat().st_size:,} B)")

    if preview_path is not None:
        preview_path = preview_path.resolve()
        pix = p0.get_pixmap(dpi=preview_dpi, alpha=False)
        pix.save(str(preview_path))
        print(f"[OK] Preview PNG: {preview_path} ({pix.width}x{pix.height} px)")
        if sync_preview_path is not None:
            sync_preview_path = sync_preview_path.resolve()
            sync_preview_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(preview_path, sync_preview_path)
            print(f"[OK] Synced Artifact Preview: {sync_preview_path}")

    if crops_dir is not None:
        crops_dir = crops_dir.resolve()
        crops_dir.mkdir(parents=True, exist_ok=True)
        p0.get_pixmap(dpi=110, alpha=False).save(str(crops_dir / "full_overview.png"))
        crops = {
            "zone_top.png": (0.0, 0.0, w_pt, h_pt * 0.18),
            "left_col_top.png": (0.0, h_pt * 0.14, w_pt * 0.34, h_pt * 0.60),
            "left_col_bottom.png": (0.0, h_pt * 0.54, w_pt * 0.34, h_pt * 0.99),
            "right_track_a.png": (w_pt * 0.31, h_pt * 0.15, w_pt * 0.67, h_pt * 0.97),
            "right_track_b.png": (w_pt * 0.64, h_pt * 0.15, w_pt, h_pt * 0.97),
            "converge_bottom.png": (w_pt * 0.31, h_pt * 0.88, w_pt, h_pt),
        }
        for name, rect in crops.items():
            p0.get_pixmap(dpi=crop_dpi, clip=fitz.Rect(*rect), alpha=False).save(str(crops_dir / name))
        print(f"[OK] Audit Crops ({crop_dpi} DPI): {crops_dir} ({len(crops) + 1} PNGs)")

    doc.close()


def main() -> None:
    ap = argparse.ArgumentParser(description="Render HTML poster to exact-mm vector PDF/SVG + 200-DPI audit crops.")
    ap.add_argument("--html", required=True, type=Path, help="Input poster HTML file")
    ap.add_argument("--pdf", required=True, type=Path, help="Output vector PDF file")
    ap.add_argument("--svg", type=Path, default=None, help="Optional output editable SVG file")
    ap.add_argument("--preview", type=Path, default=None, help="Optional output preview PNG file")
    ap.add_argument("--sync-preview", type=Path, default=None, help="Optional artifact preview PNG path to keep synced")
    ap.add_argument("--crops-dir", type=Path, default=None, help="Optional directory to write 200-DPI audit crops")
    ap.add_argument("--width-mm", type=float, default=800.0, help="Poster width in millimeters (default: 800)")
    ap.add_argument("--height-mm", type=float, default=1000.0, help="Poster height in millimeters (default: 1000)")
    ap.add_argument("--browser", type=str, default=None, help="Optional explicit path to Edge/Chrome binary")
    args = ap.parse_args()

    render_poster(
        html_path=args.html,
        pdf_path=args.pdf,
        svg_path=args.svg,
        preview_path=args.preview,
        sync_preview_path=args.sync_preview,
        crops_dir=args.crops_dir,
        width_mm=args.width_mm,
        height_mm=args.height_mm,
        browser_bin=args.browser,
    )


if __name__ == "__main__":
    main()
