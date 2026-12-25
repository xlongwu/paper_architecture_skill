"""Lightweight, composable SVG primitives for publication-grade model architecture diagrams.

Design philosophy:
  - Pure standard-library Python (zero external runtime dependencies).
  - Provides reusable visual building blocks (modules, trapezoids, 3D cuboids, token strips,
    attention heatmaps, waveforms, graph nodes/edges, router bar charts, orthogonal & curved
    arrows, residual wires, callout zoom boxes, frozen badges, database cylinders).
  - Never enforces a fixed diagram layout or rigid template — mix, customize, or append raw SVG freely.
"""

from __future__ import annotations

import math
from html import escape
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple


DEFAULT_FONT = "Arial, 'Helvetica Neue', 'PingFang SC', 'Microsoft YaHei', sans-serif"
SERIF_FONT = "'Times New Roman', Georgia, serif"
MONO_FONT = "'Consolas', 'Courier New', monospace"


class SvgCanvas:
    def __init__(
        self,
        width: float,
        height: float,
        background: str = "#FFFFFF",
        font_family: str = DEFAULT_FONT,
    ) -> None:
        self.width = width
        self.height = height
        self.background = background
        self.font_family = font_family
        self._defs: List[str] = []
        self._layers: Dict[str, List[str]] = {
            "bg": [],
            "containers": [],
            "wires": [],
            "modules": [],
            "annotations": [],
        }
        self._marker_ids: set[str] = set()
        self.ensure_arrow_marker("arrow-dark", "#1E293B")
        self.ensure_arrow_marker("arrow-muted", "#64748B")

    def add_def(self, svg_snippet: str) -> None:
        self._defs.append(svg_snippet)

    def ensure_arrow_marker(self, marker_id: str, color: str, size: float = 8.0) -> str:
        if marker_id not in self._marker_ids:
            self._marker_ids.add(marker_id)
            ref_x = size * 0.85
            half = size * 0.45
            self._defs.append(
                f'<marker id="{marker_id}" viewBox="0 0 {size:.1f} {size:.1f}" '
                f'refX="{ref_x:.1f}" refY="{size/2:.1f}" markerWidth="{size:.1f}" '
                f'markerHeight="{size:.1f}" orient="auto-start-reverse" markerUnits="userSpaceOnUse">'
                f'<path d="M 0 {size/2 - half:.2f} L {size:.1f} {size/2:.2f} L 0 {size/2 + half:.2f} z" fill="{color}"/>'
                f"</marker>"
            )
        return f"url(#{marker_id})"

    def add_hatch_pattern(self, pat_id: str, bg: str = "#FFFFFF", stripe: str = "#334155", step: float = 5.0) -> str:
        self._defs.append(
            f'<pattern id="{pat_id}" width="{step}" height="{step}" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="{step}" height="{step}" fill="{bg}"/>'
            f'<line x1="0" y1="0" x2="0" y2="{step}" stroke="{stripe}" stroke-width="1.4"/>'
            f"</pattern>"
        )
        return f"url(#{pat_id})"

    def raw(self, snippet: str, layer: str = "modules") -> None:
        self._layers[layer].append(snippet)

    # ---------- Text ----------
    def text(
        self,
        x: float,
        y: float,
        content: str | Sequence[str],
        size: float = 12,
        fill: str = "#1E293B",
        weight: str = "normal",
        anchor: str = "middle",
        font: Optional[str] = None,
        italic: bool = False,
        line_height: float = 1.25,
        rotate: Optional[float] = None,
        layer: str = "annotations",
    ) -> None:
        lines = [content] if isinstance(content, str) else list(content)
        ff = font or self.font_family
        style = "italic" if italic else "normal"
        tr = f' transform="rotate({rotate} {x:.1f} {y:.1f})"' if rotate is not None else ""
        if len(lines) == 1:
            self._layers[layer].append(
                f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" dominant-baseline="central" '
                f'font-family="{escape(ff)}" font-size="{size}" font-weight="{weight}" '
                f'font-style="{style}" fill="{fill}"{tr}>{escape(lines[0])}</text>'
            )
        else:
            step = size * line_height
            y0 = y - (len(lines) - 1) * step / 2.0
            tspans = "".join(
                f'<tspan x="{x:.1f}" y="{y0 + i * step:.1f}">{escape(ln)}</tspan>'
                for i, ln in enumerate(lines)
            )
            self._layers[layer].append(
                f'<text x="{x:.1f}" y="{y0:.1f}" text-anchor="{anchor}" dominant-baseline="central" '
                f'font-family="{escape(ff)}" font-size="{size}" font-weight="{weight}" '
                f'font-style="{style}" fill="{fill}"{tr}>{tspans}</text>'
            )

    # ---------- Containers & Modules ----------
    def container(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str = "",
        fill: str = "#F8FAFC",
        stroke: str = "#64748B",
        stroke_width: float = 1.5,
        rx: float = 10,
        dashed: bool = True,
        title_pos: str = "top-left",
        title_size: float = 12,
        title_fill: str = "#1E293B",
        badge: str = "",
        layer: str = "containers",
    ) -> None:
        dash_attr = ' stroke-dasharray="6,4"' if dashed else ""
        self._layers[layer].append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}"{dash_attr}/>'
        )
        if title:
            if title_pos == "top-center":
                self.text(x + w / 2, y + 16, title, size=title_size, weight="bold", fill=title_fill, anchor="middle", layer=layer)
            elif title_pos == "bottom-center":
                self.text(x + w / 2, y + h - 14, title, size=title_size, weight="bold", fill=title_fill, anchor="middle", layer=layer)
            elif title_pos == "above-left":
                self.text(x + 4, y - 10, title, size=title_size, weight="bold", fill=title_fill, anchor="start", layer=layer)
            else:
                self.text(x + 12, y + 16, title, size=title_size, weight="bold", fill=title_fill, anchor="start", layer=layer)
        if badge:
            self.text(x + w - 10, y + 16, badge, size=title_size - 1, weight="bold", fill=stroke, anchor="end", layer=layer)

    def module_box(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str | Sequence[str],
        fill: str = "#E8F1FA",
        stroke: str = "#2B6CB0",
        stroke_width: float = 1.5,
        rx: float = 7,
        font_size: float = 12,
        text_fill: str = "#1E293B",
        bold: bool = False,
        sublabel: str = "",
        opacity: float = 1.0,
        dashed: bool = False,
        layer: str = "modules",
    ) -> Tuple[float, float]:
        """Draw a rounded computational module box; returns center (cx, cy)."""
        op_attr = f' opacity="{opacity}"' if opacity < 1.0 else ""
        dash_attr = ' stroke-dasharray="5,3"' if dashed else ""
        st_attr = f'stroke="{stroke}" stroke-width="{stroke_width}"' if stroke != "none" else 'stroke="none"'
        self._layers[layer].append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
            f'fill="{fill}" {st_attr}{dash_attr}{op_attr}/>'
        )
        cx, cy = x + w / 2.0, y + h / 2.0
        if sublabel:
            n_lines = 1 if isinstance(label, str) else len(label)
            sub_size = max(9.0, font_size - 2.2)
            label_block_h = n_lines * font_size * 1.22
            gap = 4.0
            total_h = label_block_h + gap + sub_size
            label_cy = cy - total_h / 2.0 + label_block_h / 2.0
            sub_cy = cy + total_h / 2.0 - sub_size / 2.0
            self.text(cx, label_cy, label, size=font_size, weight="bold" if bold else "normal", fill=text_fill, layer=layer)
            self.text(cx, sub_cy, sublabel, size=sub_size, fill="#475569", layer=layer)
        else:
            self.text(cx, cy, label, size=font_size, weight="bold" if bold else "normal", fill=text_fill, layer=layer)
        return cx, cy

    def trapezoid(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str | Sequence[str] = "",
        direction: str = "right",  # right (shrink right), left (expand right), up (shrink up), down (shrink down)
        taper: float = 0.22,
        fill: str = "#E6F4EA",
        stroke: str = "#1E7E34",
        stroke_width: float = 1.5,
        font_size: float = 11.5,
        text_fill: str = "#1E293B",
        layer: str = "modules",
    ) -> None:
        """Draw an encoder/decoder/projection trapezoid."""
        if direction == "right":
            dy = h * taper
            pts = [(x, y), (x + w, y + dy), (x + w, y + h - dy), (x, y + h)]
        elif direction == "left":
            dy = h * taper
            pts = [(x, y + dy), (x + w, y), (x + w, y + h), (x, y + h - dy)]
        elif direction == "up":
            dx = w * taper
            pts = [(x + dx, y), (x + w - dx, y), (x + w, y + h), (x, y + h)]
        else:  # down
            dx = w * taper
            pts = [(x, y), (x + w, y), (x + w - dx, y + h), (x + dx, y + h)]
        pts_str = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
        self._layers[layer].append(
            f'<polygon points="{pts_str}" fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}" stroke-linejoin="round"/>'
        )
        if label:
            self.text(x + w / 2, y + h / 2, label, size=font_size, fill=text_fill, layer=layer)

    def stacked_cards(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str,
        count: int = 3,
        dx: float = 5,
        dy: float = -4,
        fill: str = "#E8F1FA",
        stroke: str = "#2B6CB0",
        font_size: float = 11,
        layer: str = "modules",
    ) -> None:
        """Draw 3D-offset stacked cards (multi-head / k-branch / shared-weight representation)."""
        for i in range(count - 1, 0, -1):
            ox, oy = x + i * dx, y + i * dy
            op = max(0.45, 1.0 - i * 0.2)
            self._layers[layer].append(
                f'<rect x="{ox:.1f}" y="{oy:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" '
                f'fill="{fill}" stroke="{stroke}" stroke-width="1.2" opacity="{op:.2f}"/>'
            )
        self.module_box(x, y, w, h, label, fill=fill, stroke=stroke, font_size=font_size, layer=layer)

    # ---------- Technical Representation Primitives ----------
    def token_strip(
        self,
        x: float,
        y: float,
        count: int,
        cell_w: float = 14,
        cell_h: float = 14,
        gap: float = 3,
        horizontal: bool = True,
        fills: Optional[Sequence[str]] = None,
        stroke: str = "#475569",
        rx: float = 2.5,
        labels: Optional[Sequence[str]] = None,
        dashed_indices: Sequence[int] = (),
        layer: str = "modules",
    ) -> Tuple[float, float]:
        """Draw a sequence of token / embedding squares; returns total (width, height)."""
        for i in range(count):
            cx = x + i * (cell_w + gap) if horizontal else x
            cy = y if horizontal else y + i * (cell_h + gap)
            fl = fills[i % len(fills)] if fills else "#E2E8F0"
            dash = ' stroke-dasharray="3,2"' if i in dashed_indices else ""
            if i in dashed_indices:
                fl = "#FFFFFF"
            self._layers[layer].append(
                f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cell_w:.1f}" height="{cell_h:.1f}" '
                f'rx="{rx}" fill="{fl}" stroke="{stroke}" stroke-width="1.1"{dash}/>'
            )
            if labels and i < len(labels) and labels[i]:
                self.text(cx + cell_w / 2, cy + cell_h / 2, labels[i], size=max(8.5, cell_h * 0.58), fill="#1E293B", layer=layer)
        total_w = count * cell_w + (count - 1) * gap if horizontal else cell_w
        total_h = cell_h if horizontal else count * cell_h + (count - 1) * gap
        return total_w, total_h

    def tensor_cuboid(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        depth: float = 10,
        segments: int = 4,
        fill_front: str = "#38BDF8",
        fill_top: str = "#7DD3FC",
        fill_side: str = "#0284C7",
        stroke: str = "#0F172A",
        layer: str = "modules",
    ) -> None:
        """Draw an isometric 3D segmented tensor/variate cuboid (iTransformer / CNN feature map style)."""
        dx, dy = depth * 0.75, -depth * 0.55
        # Top face
        top_pts = f"{x:.1f},{y:.1f} {x+dx:.1f},{y+dy:.1f} {x+w+dx:.1f},{y+dy:.1f} {x+w:.1f},{y:.1f}"
        # Right face
        side_pts = f"{x+w:.1f},{y:.1f} {x+w+dx:.1f},{y+dy:.1f} {x+w+dx:.1f},{y+h+dy:.1f} {x+w:.1f},{y+h:.1f}"
        self._layers[layer].append(f'<polygon points="{top_pts}" fill="{fill_top}" stroke="{stroke}" stroke-width="1.0" stroke-linejoin="round"/>')
        self._layers[layer].append(f'<polygon points="{side_pts}" fill="{fill_side}" stroke="{stroke}" stroke-width="1.0" stroke-linejoin="round"/>')
        self._layers[layer].append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill_front}" stroke="{stroke}" stroke-width="1.0"/>')
        if segments > 1:
            sw = w / segments
            for i in range(1, segments):
                sx = x + i * sw
                self._layers[layer].append(f'<line x1="{sx:.1f}" y1="{y:.1f}" x2="{sx:.1f}" y2="{y+h:.1f}" stroke="{stroke}" stroke-width="0.9"/>')
                self._layers[layer].append(f'<line x1="{sx:.1f}" y1="{y:.1f}" x2="{sx+dx:.1f}" y2="{y+dy:.1f}" stroke="{stroke}" stroke-width="0.8"/>')

    def matrix_grid(
        self,
        x: float,
        y: float,
        rows: int,
        cols: int,
        cell: float = 14,
        color_fn=None,
        stroke: str = "#334155",
        row_labels: Optional[Sequence[str]] = None,
        col_labels: Optional[Sequence[str]] = None,
        title: str = "",
        layer: str = "modules",
    ) -> Tuple[float, float]:
        """Draw an attention heatmap, mask matrix, or adjacency/edge bias grid."""
        for r in range(rows):
            for c in range(cols):
                fl = color_fn(r, c) if color_fn else ("#BFDBFE" if r == c else "#F8FAFC")
                self._layers[layer].append(
                    f'<rect x="{x + c*cell:.1f}" y="{y + r*cell:.1f}" width="{cell:.1f}" height="{cell:.1f}" '
                    f'fill="{fl}" stroke="{stroke}" stroke-width="0.8"/>'
                )
        w, h = cols * cell, rows * cell
        if row_labels:
            for r, lbl in enumerate(row_labels):
                self.text(x - 6, y + (r + 0.5) * cell, lbl, size=9.5, anchor="end", fill="#334155", layer=layer)
        if col_labels:
            for c, lbl in enumerate(col_labels):
                self.text(x + (c + 0.5) * cell, y - 8, lbl, size=9.5, anchor="middle", fill="#334155", layer=layer)
        if title:
            self.text(x + w / 2, y + h + 13, title, size=10.5, weight="bold", fill="#1E293B", layer=layer)
        return w, h

    def waveform(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        values: Sequence[float],
        stroke: str = "#0284C7",
        stroke_width: float = 1.6,
        frame: bool = True,
        frame_fill: str = "#FFFFFF",
        frame_stroke: str = "#CBD5E1",
        layer: str = "modules",
    ) -> None:
        """Draw a crisp 1D time-series signal polyline."""
        if frame:
            self._layers[layer].append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3" '
                f'fill="{frame_fill}" stroke="{frame_stroke}" stroke-width="1.0"/>'
            )
        if not values:
            return
        vmin, vmax = min(values), max(values)
        span = (vmax - vmin) or 1.0
        pad_x, pad_y = 4.0, 3.0
        pts = []
        n = len(values)
        for i, v in enumerate(values):
            px = x + pad_x + (w - 2 * pad_x) * (i / max(1, n - 1))
            py = y + h - pad_y - (h - 2 * pad_y) * ((v - vmin) / span)
            pts.append(f"{px:.1f},{py:.1f}")
        self._layers[layer].append(
            f'<polyline points="{" ".join(pts)}" fill="none" stroke="{stroke}" '
            f'stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round"/>'
        )

    def graph_network(
        self,
        nodes: Sequence[Tuple[float, float, float, str, str]],  # (cx, cy, r, fill, label)
        edges: Sequence[Tuple[int, int, str, bool]],            # (i, j, color, dashed)
        layer: str = "modules",
    ) -> None:
        """Draw a clean GNN graph with degree-scaled nodes and typed edges."""
        for i, j, col, dashed in edges:
            x1, y1 = nodes[i][0], nodes[i][1]
            x2, y2 = nodes[j][0], nodes[j][1]
            dash = ' stroke-dasharray="4,3"' if dashed else ""
            self._layers[layer].append(
                f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                f'stroke="{col}" stroke-width="1.8"{dash}/>'
            )
        for cx, cy, r, fill, lbl in nodes:
            self._layers[layer].append(
                f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="#1E293B" stroke-width="1.3"/>'
            )
            if lbl:
                self.text(cx, cy - r - 8, lbl, size=10, italic=True, font=SERIF_FONT, fill="#1E293B", layer=layer)

    def router_barchart(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        probs: Sequence[float],
        active_indices: Sequence[int] = (),
        active_color: str = "#F59E0B",
        inactive_color: str = "#CBD5E1",
        layer: str = "modules",
    ) -> None:
        """Draw a compact MoE gating probability histogram."""
        n = max(1, len(probs))
        gap = 2.0
        bw = (w - gap * (n - 1)) / n
        max_p = max(probs) if probs else 1.0
        for i, p in enumerate(probs):
            bh = max(2.0, (p / max_p) * (h - 2))
            bx = x + i * (bw + gap)
            by = y + h - bh
            col = active_color if i in active_indices else inactive_color
            self._layers[layer].append(
                f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{col}" stroke="#334155" stroke-width="0.7"/>'
            )
        self._layers[layer].append(
            f'<line x1="{x-2:.1f}" y1="{y+h:.1f}" x2="{x+w+2:.1f}" y2="{y+h:.1f}" stroke="#334155" stroke-width="1.0"/>'
        )

    def op_circle(
        self,
        cx: float,
        cy: float,
        symbol: str = "+",
        r: float = 10,
        fill: str = "#FFFFFF",
        stroke: str = "#1E293B",
        font_size: float = 13,
        layer: str = "modules",
    ) -> None:
        """Draw an operator junction circle (+, ×, ⊙, C, σ, N)."""
        self._layers[layer].append(
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>'
        )
        self.text(cx, cy, symbol, size=font_size, weight="bold", fill=stroke, layer=layer)

    def frozen_badge(self, cx: float, cy: float, r: float = 7.5, color: str = "#2563EB", layer: str = "annotations") -> None:
        """Draw a crisp snowflake icon denoting frozen pretrained weights."""
        lines = []
        for angle_deg in (0, 60, 120):
            ang = math.radians(angle_deg)
            dx, dy = math.cos(ang) * r, math.sin(ang) * r
            lines.append(
                f'<line x1="{cx-dx:.1f}" y1="{cy-dy:.1f}" x2="{cx+dx:.1f}" y2="{cy+dy:.1f}" '
                f'stroke="{color}" stroke-width="1.4" stroke-linecap="round"/>'
            )
        self._layers[layer].append("".join(lines))

    def database_cylinder(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str = "",
        fill: str = "#F8FAFC",
        stroke: str = "#64748B",
        font_size: float = 10.5,
        layer: str = "modules",
    ) -> None:
        rx, ry = w / 2.0, min(8.0, h * 0.18)
        cx = x + rx
        body = (
            f"M {x:.1f},{y+ry:.1f} L {x:.1f},{y+h-ry:.1f} "
            f"A {rx:.1f},{ry:.1f} 0 0 0 {x+w:.1f},{y+h-ry:.1f} "
            f"L {x+w:.1f},{y+ry:.1f} Z"
        )
        self._layers[layer].append(f'<path d="{body}" fill="{fill}" stroke="{stroke}" stroke-width="1.3"/>')
        self._layers[layer].append(
            f'<ellipse cx="{cx:.1f}" cy="{y+ry:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1.3"/>'
        )
        if label:
            self.text(cx, y + h * 0.56, label, size=font_size, fill="#1E293B", layer=layer)

    # ---------- Arrows & Routing ----------
    def arrow(
        self,
        points: Sequence[Tuple[float, float]],
        color: str = "#1E293B",
        width: float = 1.6,
        dashed: bool = False,
        rounded: float = 6.0,
        end_arrow: bool = True,
        start_arrow: bool = False,
        layer: str = "wires",
    ) -> None:
        """Draw a straight or multi-segment orthogonal polyline with optional corner rounding."""
        if len(points) < 2:
            return
        mid = f"arr-{color.lstrip('#')}-{int(width*10)}"
        marker_url = self.ensure_arrow_marker(mid, color, size=max(7.0, width * 4.5))
        if len(points) == 2 or rounded <= 0:
            d = "M " + " L ".join(f"{px:.1f},{py:.1f}" for px, py in points)
        else:
            segs = [f"M {points[0][0]:.1f},{points[0][1]:.1f}"]
            for i in range(1, len(points) - 1):
                p0, p1, p2 = points[i - 1], points[i], points[i + 1]
                v1 = (p0[0] - p1[0], p0[1] - p1[1])
                v2 = (p2[0] - p1[0], p2[1] - p1[1])
                l1 = math.hypot(*v1) or 1.0
                l2 = math.hypot(*v2) or 1.0
                r = min(rounded, l1 / 2.2, l2 / 2.2)
                a = (p1[0] + v1[0] / l1 * r, p1[1] + v1[1] / l1 * r)
                b = (p1[0] + v2[0] / l2 * r, p1[1] + v2[1] / l2 * r)
                segs.append(f"L {a[0]:.1f},{a[1]:.1f} Q {p1[0]:.1f},{p1[1]:.1f} {b[0]:.1f},{b[1]:.1f}")
            segs.append(f"L {points[-1][0]:.1f},{points[-1][1]:.1f}")
            d = " ".join(segs)
        dash_attr = ' stroke-dasharray="5,3.5"' if dashed else ""
        me = f' marker-end="{marker_url}"' if end_arrow else ""
        ms = f' marker-start="{marker_url}"' if start_arrow else ""
        self._layers[layer].append(
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round"{dash_attr}{ms}{me}/>'
        )

    def curved_arrow(
        self,
        p0: Tuple[float, float],
        c1: Tuple[float, float],
        c2: Tuple[float, float],
        p1: Tuple[float, float],
        color: str = "#1E293B",
        width: float = 1.6,
        dashed: bool = False,
        end_arrow: bool = True,
        layer: str = "wires",
    ) -> None:
        mid = f"arr-{color.lstrip('#')}-{int(width*10)}"
        marker_url = self.ensure_arrow_marker(mid, color, size=max(7.0, width * 4.5))
        dash_attr = ' stroke-dasharray="5,3.5"' if dashed else ""
        me = f' marker-end="{marker_url}"' if end_arrow else ""
        d = f"M {p0[0]:.1f},{p0[1]:.1f} C {c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p1[0]:.1f},{p1[1]:.1f}"
        self._layers[layer].append(
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
            f'stroke-linecap="round"{dash_attr}{me}/>'
        )

    def zoom_callout(
        self,
        src_pts: Tuple[Tuple[float, float], Tuple[float, float]],
        dst_pts: Tuple[Tuple[float, float], Tuple[float, float]],
        color: str = "#2563EB",
        width: float = 1.3,
        layer: str = "wires",
    ) -> None:
        """Draw dashed callout projection lines connecting a macro module to its expanded micro panel."""
        for (sx, sy), (dx, dy) in zip(src_pts, dst_pts):
            self._layers[layer].append(
                f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{dx:.1f}" y2="{dy:.1f}" '
                f'stroke="{color}" stroke-width="{width}" stroke-dasharray="5,4"/>'
            )

    # ---------- Serialization ----------
    def to_svg(self) -> str:
        defs_block = "\n    ".join(self._defs)
        body_parts = []
        if self.background and self.background != "none":
            body_parts.append(f'  <rect width="{self.width}" height="{self.height}" fill="{self.background}"/>')
        for lname in ("bg", "containers", "wires", "modules", "annotations"):
            items = self._layers[lname]
            if items:
                body_parts.append(f'  <g id="layer-{lname}">\n    ' + "\n    ".join(items) + "\n  </g>")
        body = "\n".join(body_parts)
        return (
            f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" '
            f'viewBox="0 0 {self.width} {self.height}">\n'
            f'  <defs>\n    {defs_block}\n  </defs>\n'
            f'{body}\n'
            f'</svg>\n'
        )

    def save(self, path: str | Path) -> Path:
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(self.to_svg(), encoding="utf-8")
        return p
