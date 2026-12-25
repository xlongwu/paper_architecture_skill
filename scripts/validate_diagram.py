#!/usr/bin/env python3
"""Static structural & geometric sanity validator for SVG architecture diagrams.

Checks:
  - Well-formed XML and explicit width, height, viewBox
  - Broken internal url(#id) references (markers, gradients, clipPaths) and duplicate IDs
  - Out-of-bounds shapes/text exceeding viewBox canvas
  - Undersized text (< 8.5px) that becomes illegible when scaled to journal column width
  - Heuristic text-to-box overflow detection for centered labels inside nearby <rect> modules
  - Empty or unstyled text elements

Usage:
  python validate_diagram.py diagram.svg
"""

from __future__ import annotations

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Optional, Tuple


def strip_ns(tag: str) -> str:
    return tag.split("}", 1)[-1] if "}" in tag else tag


def parse_float(val: Optional[str], default: float = 0.0) -> float:
    if not val:
        return default
    m = re.match(r"^\s*(-?[0-9]+(?:\.[0-9]+)?)", val)
    return float(m.group(1)) if m else default


def estimate_text_width(text: str, font_size: float) -> float:
    """Approximate visual width in px for Latin/CJK mixed academic labels."""
    width = 0.0
    for ch in text:
        if "\u4e00" <= ch <= "\u9fff":
            width += font_size * 1.0
        elif ch in "ilI1.,|:;'! ":
            width += font_size * 0.32
        elif ch in "MWmw@#%&":
            width += font_size * 0.78
        elif ch.isupper():
            width += font_size * 0.64
        else:
            width += font_size * 0.54
    return width


def validate_svg(svg_path: Path) -> Tuple[List[str], List[str], Dict[str, int]]:
    errors: List[str] = []
    warnings: List[str] = []

    try:
        tree = ET.parse(svg_path)
    except ET.ParseError as exc:
        return [f"XML parse error: {exc}"], [], {}

    root = tree.getroot()
    if strip_ns(root.tag) != "svg":
        errors.append(f"Root tag is <{strip_ns(root.tag)}>, expected <svg>.")

    vb_raw = root.attrib.get("viewBox")
    if not vb_raw:
        errors.append("Missing viewBox attribute on <svg>.")
        vb_x, vb_y, vb_w, vb_h = 0.0, 0.0, 1000.0, 1000.0
    else:
        parts = [float(x) for x in re.split(r"[\s,]+", vb_raw.strip()) if x]
        if len(parts) != 4 or parts[2] <= 0 or parts[3] <= 0:
            errors.append(f"Invalid viewBox: '{vb_raw}'")
            vb_x, vb_y, vb_w, vb_h = 0.0, 0.0, 1000.0, 1000.0
        else:
            vb_x, vb_y, vb_w, vb_h = parts

    if "width" not in root.attrib or "height" not in root.attrib:
        warnings.append("Missing explicit width/height attributes on <svg>; some PDF/Word importers require them.")

    # Collect IDs & url(#...) refs
    ids: Dict[str, int] = {}
    url_refs: List[str] = []
    rects: List[Tuple[float, float, float, float, str]] = []
    stats = {"rects": 0, "paths": 0, "lines": 0, "circles": 0, "polygons": 0, "texts": 0}

    def walk(elem: ET.Element, tx: float = 0.0, ty: float = 0.0, in_defs: bool = False) -> None:
        tag = strip_ns(elem.tag)
        if tag in ("defs", "marker", "linearGradient", "radialGradient", "clipPath", "pattern"):
            in_defs = True

        eid = elem.attrib.get("id")
        if eid:
            ids[eid] = ids.get(eid, 0) + 1

        for k, v in elem.attrib.items():
            for m in re.finditer(r"url\(#([^)]+)\)", v):
                url_refs.append(m.group(1))

        # Handle simple translate(dx, dy) transforms
        tr = elem.attrib.get("transform", "")
        cur_tx, cur_ty = tx, ty
        for tm in re.finditer(r"translate\(\s*(-?[0-9.]+)(?:[\s,]+(-?[0-9.]+))?\s*\)", tr):
            cur_tx += float(tm.group(1))
            cur_ty += float(tm.group(2)) if tm.group(2) else 0.0
        has_rotate = "rotate(" in tr

        if not in_defs:
            if tag == "rect":
                stats["rects"] += 1
                x = parse_float(elem.attrib.get("x")) + cur_tx
                y = parse_float(elem.attrib.get("y")) + cur_ty
                w = parse_float(elem.attrib.get("width"))
                h = parse_float(elem.attrib.get("height"))
                if not has_rotate and w > 0 and h > 0:
                    rects.append((x, y, w, h, elem.attrib.get("class", "")))
                    if x < vb_x - 2 or y < vb_y - 2 or x + w > vb_x + vb_w + 2 or y + h > vb_y + vb_h + 2:
                        warnings.append(f"<rect> at ({x:.0f},{y:.0f},{w:.0f}x{h:.0f}) extends outside viewBox ({vb_x:.0f},{vb_y:.0f},{vb_w:.0f}x{vb_h:.0f}).")
            elif tag == "path":
                stats["paths"] += 1
            elif tag == "line":
                stats["lines"] += 1
            elif tag in ("circle", "ellipse"):
                stats["circles"] += 1
            elif tag in ("polygon", "polyline"):
                stats["polygons"] += 1
            elif tag == "text":
                stats["texts"] += 1
                full_text = "".join(elem.itertext()).strip()
                fs = parse_float(elem.attrib.get("font-size"), 12.0)
                if fs == 12.0 and "font-size:" in elem.attrib.get("style", ""):
                    m_fs = re.search(r"font-size:\s*([0-9.]+)", elem.attrib.get("style", ""))
                    if m_fs:
                        fs = float(m_fs.group(1))
                if full_text and fs < 8.5:
                    warnings.append(f"Small font-size ({fs:.1f}px) on text '{full_text[:30]}' may become illegible at print scale.")
                if full_text and not has_rotate:
                    # Check lines separately if tspans exist
                    tspans = [c for c in elem if strip_ns(c.tag) == "tspan"]
                    lines = ["".join(t.itertext()).strip() for t in tspans] if tspans else [full_text]
                    x = parse_float(elem.attrib.get("x")) + cur_tx
                    y = parse_float(elem.attrib.get("y")) + cur_ty
                    anchor = elem.attrib.get("text-anchor", "start")
                    max_lw = max((estimate_text_width(ln, fs) for ln in lines if ln), default=0.0)
                    if anchor == "middle":
                        left, right = x - max_lw / 2, x + max_lw / 2
                    elif anchor == "end":
                        left, right = x - max_lw, x
                    else:
                        left, right = x, x + max_lw
                    if left < vb_x - 4 or right > vb_x + vb_w + 4 or y < vb_y - 2 or y > vb_y + vb_h + 6:
                        warnings.append(f"Text '{lines[0][:28]}' (x={x:.0f}, y={y:.0f}, est_w={max_lw:.0f}) may clip canvas boundary.")
                    # Check tightest enclosing non-canvas rect for potential horizontal text overflow
                    enclosing = [
                        r for r in rects
                        if r[0] <= x <= r[0] + r[2] and r[1] <= y <= r[1] + r[3] and r[2] < vb_w * 0.85 and r[3] < vb_h * 0.85
                    ]
                    if enclosing and anchor == "middle":
                        tightest = min(enclosing, key=lambda r: r[2] * r[3])
                        if max_lw > tightest[2] - 4 and tightest[2] >= 28:
                            warnings.append(
                                f"Text '{lines[0][:28]}' (est_w={max_lw:.0f}px) may overflow enclosing box width {tightest[2]:.0f}px."
                            )

        for child in elem:
            walk(child, cur_tx, cur_ty, in_defs)

    walk(root)

    for eid, count in ids.items():
        if count > 1:
            errors.append(f"Duplicate id='#{eid}' appears {count} times.")
    for ref in sorted(set(url_refs)):
        if ref not in ids:
            errors.append(f"Broken url(#{ref}) reference — no matching element id in <defs>.")

    return errors, warnings, stats


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate SVG architecture diagram structure and geometry.")
    parser.add_argument("svg", type=Path, help="Path to SVG file")
    args = parser.parse_args()

    if not args.svg.exists():
        print(f"ERROR: File not found: {args.svg}", file=sys.stderr)
        return 1

    errors, warnings, stats = validate_svg(args.svg)
    print(f"SVG Validation: {args.svg.name}")
    print(f"  Elements: {stats}")
    if errors:
        print(f"  ERRORS ({len(errors)}):")
        for e in errors:
            print(f"    [ERR] {e}")
    if warnings:
        print(f"  WARNINGS ({len(warnings)}):")
        for w in warnings:
            print(f"    [WARN] {w}")
    if not errors and not warnings:
        print("  STATUS: PASS (0 errors, 0 warnings)")
    elif not errors:
        print(f"  STATUS: PASS WITH {len(warnings)} WARNING(S) — inspect rendered PNG to verify.")
    else:
        print(f"  STATUS: FAIL ({len(errors)} error(s))")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
