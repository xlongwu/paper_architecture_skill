#!/usr/bin/env python3
"""Render an SVG architecture diagram to crisp high-DPI PNG and/or exact-size vector PDF.

Auto-detects available local renderers in priority order:
  1. Headless Chromium / Microsoft Edge (exact CSS/SVG/font fidelity, outputs both PNG and vector PDF)
  2. CairoSVG (Python)
  3. Inkscape CLI
  4. rsvg-convert CLI

Usage:
  python render_preview.py input.svg --png out.png --pdf out.pdf --scale 2
  python render_preview.py input.svg --all   # writes input.png and input.pdf next to input.svg
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Optional, Tuple


def parse_svg_dimensions(svg_path: Path) -> Tuple[float, float]:
    """Extract logical (width, height) in px from SVG width/height or viewBox."""
    tree = ET.parse(svg_path)
    root = tree.getroot()

    def _num(val: Optional[str]) -> Optional[float]:
        if not val:
            return None
        m = re.match(r"^\s*([0-9]+(?:\.[0-9]+)?)\s*(px|pt|mm|cm|in)?\s*$", val)
        if not m:
            return None
        v = float(m.group(1))
        unit = m.group(2) or "px"
        factors = {"px": 1.0, "pt": 96.0 / 72.0, "in": 96.0, "cm": 96.0 / 2.54, "mm": 96.0 / 25.4}
        return v * factors[unit]

    w = _num(root.attrib.get("width"))
    h = _num(root.attrib.get("height"))
    vb = root.attrib.get("viewBox")
    if (w is None or h is None) and vb:
        parts = [float(x) for x in re.split(r"[\s,]+", vb.strip()) if x]
        if len(parts) == 4:
            w = w or parts[2]
            h = h or parts[3]
    if not w or not h:
        raise ValueError(f"Could not determine SVG width/height for {svg_path}")
    return w, h


def find_chromium_binary() -> Optional[str]:
    candidates = [
        shutil.which("msedge"),
        shutil.which("chrome"),
        shutil.which("chromium"),
        shutil.which("google-chrome"),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    for c in candidates:
        if c and Path(c).exists():
            return c
    return None


def render_with_chromium(
    browser: str,
    svg_path: Path,
    width: float,
    height: float,
    png_out: Optional[Path],
    pdf_out: Optional[Path],
    scale: float,
    background: str,
) -> None:
    svg_text = svg_path.read_text(encoding="utf-8-sig").lstrip("\ufeff")
    # Remove XML prolog if present so inline SVG embeds cleanly in HTML5
    svg_inline = re.sub(r"^\s*<\?xml[^>]*\?>\s*", "", svg_text, flags=re.IGNORECASE)
    w_int = int(round(width))
    h_int = int(round(height))
    w_in = width / 96.0
    h_in = height / 96.0

    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  @page {{ size: {w_in:.4f}in {h_in:.4f}in; margin: 0; }}
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0;
    padding: 0;
    width: {w_int}px;
    height: {h_int}px;
    overflow: hidden;
    background: {background};
  }}
  svg {{
    display: block;
    width: {w_int}px;
    height: {h_int}px;
  }}
</style>
</head>
<body>
{svg_inline}
</body>
</html>
"""
    with tempfile.TemporaryDirectory(prefix="paper_arch_render_") as tmp:
        tmp_dir = Path(tmp)
        html_path = tmp_dir / "diagram.html"
        html_path.write_text(html, encoding="utf-8")
        user_data = tmp_dir / "profile"
        url = html_path.as_uri()

        base_flags = [
            browser,
            "--headless=new",
            "--no-sandbox",
            "--disable-dev-shm-usage",
            "--hide-scrollbars",
            "--disable-extensions",
            f"--user-data-dir={user_data}",
        ]

        if png_out is not None:
            png_out.parent.mkdir(parents=True, exist_ok=True)
            # Chromium headless=new requires a minimum viewport on Windows to avoid blank frames;
            # render with generous window size and crop cleanly to exact SVG bounds.
            win_w = max(w_int + 32, 800)
            win_h = max(h_int + 120, 600)
            raw_png = tmp_dir / "raw.png"
            cmd = base_flags + [
                f"--window-size={win_w},{win_h}",
                f"--force-device-scale-factor={scale}",
                f"--screenshot={raw_png.resolve()}",
                url,
            ]
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
            if not raw_png.exists() or raw_png.stat().st_size == 0:
                raise RuntimeError(
                    f"Headless browser failed to produce PNG (rc={res.returncode}): {res.stderr.strip()}"
                )
            target_w = int(round(w_int * scale))
            target_h = int(round(h_int * scale))
            try:
                from PIL import Image  # type: ignore

                with Image.open(raw_png) as img:
                    crop_box = (0, 0, min(target_w, img.width), min(target_h, img.height))
                    img.crop(crop_box).save(png_out)
            except ImportError:
                shutil.copyfile(raw_png, png_out)

        if pdf_out is not None:
            pdf_out.parent.mkdir(parents=True, exist_ok=True)
            cmd = base_flags + [
                "--disable-gpu",
                "--no-pdf-header-footer",
                f"--print-to-pdf={pdf_out.resolve()}",
                url,
            ]
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
            if not pdf_out.exists() or pdf_out.stat().st_size == 0:
                raise RuntimeError(
                    f"Headless browser failed to produce PDF (rc={res.returncode}): {res.stderr.strip()}"
                )


def render_with_cairosvg(
    svg_path: Path, png_out: Optional[Path], pdf_out: Optional[Path], scale: float
) -> bool:
    try:
        import cairosvg  # type: ignore
    except ImportError:
        return False
    if png_out is not None:
        png_out.parent.mkdir(parents=True, exist_ok=True)
        cairosvg.svg2png(url=str(svg_path), write_to=str(png_out), scale=scale)
    if pdf_out is not None:
        pdf_out.parent.mkdir(parents=True, exist_ok=True)
        cairosvg.svg2pdf(url=str(svg_path), write_to=str(pdf_out))
    return True


def render_with_inkscape(
    svg_path: Path, png_out: Optional[Path], pdf_out: Optional[Path], scale: float
) -> bool:
    inkscape = shutil.which("inkscape")
    if not inkscape:
        return False
    dpi = int(round(96 * scale))
    if png_out is not None:
        png_out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            [inkscape, str(svg_path), f"--export-dpi={dpi}", f"--export-filename={png_out}"],
            check=True,
            timeout=45,
        )
    if pdf_out is not None:
        pdf_out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            [inkscape, str(svg_path), f"--export-filename={pdf_out}"],
            check=True,
            timeout=45,
        )
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Render SVG architecture diagram to PNG and/or PDF.")
    parser.add_argument("svg", type=Path, help="Input SVG file path")
    parser.add_argument("--png", type=Path, default=None, help="Output PNG path")
    parser.add_argument("--pdf", type=Path, default=None, help="Output PDF path")
    parser.add_argument("--all", action="store_true", help="Output both .png and .pdf next to the SVG")
    parser.add_argument("--scale", type=float, default=2.0, help="Device scale factor for PNG (default: 2.0 ~ 192 DPI; use 3.125 for 300 DPI)")
    parser.add_argument("--background", default="#FFFFFF", help="Canvas background color (default: #FFFFFF)")
    args = parser.parse_args()

    svg_path = args.svg.resolve()
    if not svg_path.exists():
        print(f"ERROR: SVG not found: {svg_path}", file=sys.stderr)
        return 1

    png_out = args.png
    pdf_out = args.pdf
    if args.all:
        png_out = png_out or svg_path.with_suffix(".png")
        pdf_out = pdf_out or svg_path.with_suffix(".pdf")
    if png_out is None and pdf_out is None:
        png_out = svg_path.with_suffix(".png")

    width, height = parse_svg_dimensions(svg_path)
    errors = []

    browser = find_chromium_binary()
    if browser:
        try:
            render_with_chromium(browser, svg_path, width, height, png_out, pdf_out, args.scale, args.background)
            print(f"Rendered via {Path(browser).name} ({width:.0f}x{height:.0f}px, scale={args.scale}):")
            if png_out:
                print(f"  PNG: {png_out} ({png_out.stat().st_size:,} bytes)")
            if pdf_out:
                print(f"  PDF: {pdf_out} ({pdf_out.stat().st_size:,} bytes)")
            return 0
        except Exception as exc:
            errors.append(f"Chromium/Edge: {exc}")

    if render_with_cairosvg(svg_path, png_out, pdf_out, args.scale):
        print("Rendered via CairoSVG.")
        return 0

    if render_with_inkscape(svg_path, png_out, pdf_out, args.scale):
        print("Rendered via Inkscape.")
        return 0

    print("ERROR: No working SVG renderer succeeded.", file=sys.stderr)
    for err in errors:
        print(f"  - {err}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
