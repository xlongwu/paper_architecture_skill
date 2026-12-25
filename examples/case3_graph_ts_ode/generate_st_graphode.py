#!/usr/bin/env python3
"""Generate publication-grade SVG for Case 3: ST-GraphODE — V2 Refined."""

from __future__ import annotations

import math
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SKILL_DIR / "assets" / "components"))

from svg_primitives import SvgCanvas, SERIF_FONT


def diamond(c: SvgCanvas, cx: float, cy: float, r: float, fill: str, stroke: str) -> None:
    pts = f"{cx:.1f},{cy-r:.1f} {cx+r:.1f},{cy:.1f} {cx:.1f},{cy+r:.1f} {cx-r:.1f},{cy:.1f}"
    c.raw(f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>', layer="modules")


def build_diagram(out_svg: Path) -> None:
    c = SvgCanvas(1360, 708, background="#FFFFFF")

    ENC_C = "#059669"
    ENC_F = "#D1FAE5"
    DEC_C = "#DC2626"
    DEC_F = "#FEE2E2"
    POST_F, POST_S = "#DBEAFE", "#1D4ED8"
    GRAPH_C = "#4F46E5"
    V_COLS = ["#0284C7", "#0D9488", "#D97706"]

    # ==================== TOP TIER (a): Continuous-Time Graph ODE Pipeline ====================
    c.text(680, 22, "(a) ST-GraphODE: Reverse Graph ODE-RNN Encoder → Variational Posterior → Forward Graph Neural ODE Decoder", size=14, weight="bold", fill="#0F172A")

    # ---- Far Left: Multivariate Irregular Input Waveforms ----
    c.container(20, 44, 178, 294, title="Irregular Sensor Series", fill="#F8FAFC", stroke="#64748B", stroke_width=1.3, rx=10, dashed=False, title_size=11)
    waves = [
        [0.2, 0.7, 0.5, 0.9, 0.4, 0.6, 0.85, 0.3, 0.5],
        [0.8, 0.4, 0.6, 0.3, 0.7, 0.9, 0.5, 0.6, 0.25],
        [0.3, 0.4, 0.85, 0.6, 0.2, 0.5, 0.75, 0.9, 0.65],
    ]
    var_names = ["Node v₁", "Node v₂", "Node v₃"]
    for i, (vals, col, vn) in enumerate(zip(waves, V_COLS, var_names)):
        wy = 76 + i * 58
        c.waveform(34, wy, 150, 38, vals, stroke=col, stroke_width=1.7, frame=True, frame_fill="#FFFFFF", frame_stroke="#CBD5E1")
        for dot_i in (1, 3, 4, 7):
            dx = 38 + 142 * (dot_i / (len(vals) - 1))
            vmin, vmax = min(vals), max(vals)
            dy = wy + 35 - 32 * ((vals[dot_i] - vmin) / (vmax - vmin))
            c.raw(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="2.7" fill="{col}" stroke="#FFFFFF" stroke-width="0.7"/>', layer="modules")
        c.text(36, wy + 47, vn, size=9.2, anchor="start", fill=col, weight="bold")
    c.text(109, 272, "Non-uniform t₀ … tₖ", size=10, italic=True, font=SERIF_FONT, fill="#334155")
    c.text(109, 290, "X ∈ ℝ(N × K)", size=10.5, italic=True, font=SERIF_FONT, weight="bold", fill="#0F172A")
    c.module_box(36, 304, 146, 24, "+ Sensor Graph G=(V,E)", fill="#EEF2FF", stroke="#4F46E5", rx=11, font_size=9.8, bold=True, text_fill="#3730A3")

    # ---- Left-Center: Reverse Graph ODE-RNN Encoder ----
    c.container(218, 44, 416, 294, title="Reverse Graph ODE-RNN Encoder (tₖ → t₀)", fill="#F0FDF4", stroke=ENC_C, stroke_width=1.4, rx=10, dashed=True, title_size=11.5, title_fill="#065F46")

    enc_axis_y = 304
    c.arrow([(610, enc_axis_y), (236, enc_axis_y)], color="#475569", width=1.5, end_arrow=True)
    enc_ts = [(266, "tₖ", 262, 148), (326, "tₖ₋₁", 270, 180), (420, "tᵢ", 248, 138), (528, "t₁", 268, 174), (596, "t₀", 258, 128)]
    for tx, tlbl, obs_y, st_y in enc_ts:
        c.raw(f'<line x1="{tx}" y1="{enc_axis_y-5}" x2="{tx}" y2="{enc_axis_y+5}" stroke="#475569" stroke-width="1.3"/>', layer="modules")
        c.text(tx, enc_axis_y + 16, tlbl, size=10.8, italic=True, font=SERIF_FONT, fill="#1E293B")
        c.raw(f'<circle cx="{tx}" cy="{obs_y}" r="5.5" fill="#22C55E" stroke="#14532D" stroke-width="1.2"/>', layer="modules")
        if tlbl in ("tₖ", "t₀"):
            c.text(tx - 13, obs_y + 2, f"x({tlbl})", size=9.4, italic=True, font=SERIF_FONT, anchor="end", fill="#166534")

    ode_hops = [
        ((266, 148), (326, 128), 180),
        ((326, 180), (420, 188), 138),
        ((420, 138), (528, 118), 174),
        ((528, 174), (596, 186), 128),
    ]
    for (x0, y0), (x1, y_pre), y_post in ode_hops:
        mx1 = x0 + (x1 - x0) * 0.35
        mx2 = x0 + (x1 - x0) * 0.68
        c.curved_arrow((x0 + 9, y0), (mx1, y0 - 20), (mx2, y_pre + 20), (x1 - 3, y_pre), color=ENC_C, width=2.2, end_arrow=False)
        if y_post > y_pre:
            c.arrow([(x1, y_pre), (x1, y_post - 11)], color="#047857", width=1.8)
        else:
            c.arrow([(x1, y_pre), (x1, y_post + 11)], color="#047857", width=1.8)

    for idx, (tx, tlbl, obs_y, st_y) in enumerate(enc_ts):
        c.arrow([(tx, obs_y - 7), (tx, st_y + 12)], color="#1E293B", width=1.3, dashed=True)
        diamond(c, tx, st_y, 10.5, fill=ENC_F if idx > 0 else "#ECFDF5", stroke="#065F46")

    c.text(372, 214, "Continuous ODE", size=9.8, weight="bold", fill="#047857")
    c.text(476, 92, "Graph-GRU Jump", size=9.8, weight="bold", fill="#065F46")
    c.text(266, 118, "H(tₖ)", size=10, italic=True, font=SERIF_FONT, fill="#065F46")
    c.text(596, 102, "H(t₀)", size=10, italic=True, font=SERIF_FONT, weight="bold", fill="#065F46")

    c.arrow([(200, 190), (216, 190)], color="#1E293B", width=1.7)

    # ---- Center Variational Bottleneck ----
    c.module_box(658, 128, 56, 76, ["μ", "σ"], fill=POST_F, stroke=POST_S, stroke_width=1.8, rx=12, font_size=15, bold=True, text_fill="#1E3A8A")
    c.text(686, 110, "q(Z₀ | X, G)", size=10.8, italic=True, font=SERIF_FONT, weight="bold", fill="#1E3A8A")
    c.arrow([(608, 128), (636, 128), (636, 166), (656, 166)], color="#1D4ED8", width=1.8)
    c.text(732, 166, "~", size=18, weight="bold", fill="#1E293B")

    # ---- Right: Forward Coupled Graph Neural ODE Decoder ----
    c.container(750, 44, 406, 294, title="Forward Graph Neural ODE Decoder", fill="#FFF8F8", stroke=DEC_C, stroke_width=1.4, rx=10, dashed=True, title_size=11.5, title_fill="#991B1B")

    c.raw('<rect x="994" y="72" width="152" height="248" rx="6" fill="#FEF2F2" stroke="#FCA5A5" stroke-width="1.0" stroke-dasharray="4,3"/>', layer="containers")
    c.text(1070, 86, "Extrapolation (t > tₖ)", size=9.5, weight="bold", fill="#B91C1C")

    # ODESolve box cleanly framed (y=108..214) with extra headroom for title
    c.container(806, 108, 330, 106, title="ODESolve( f_θ(Z(t), G),  Z₀,  (t₀…tₘ) )", fill="#FFFFFF", stroke="#DC2626", stroke_width=1.4, rx=9, dashed=True, title_pos="top-center", title_size=10.4, title_fill="#991B1B")

    c.arrow([(768, enc_axis_y), (1140, enc_axis_y)], color="#475569", width=1.5, end_arrow=True)
    dec_ts = [(776, "t₀", 172, 260), (854, "t₁", 158, 272), (950, "tₖ", 180, 248), (1034, "tₖ₊₁", 156, 266), (1114, "tₘ", 174, 256)]

    c.raw(
        '<path d="M 776,172 C 804,142 828,144 854,158 C 888,176 916,196 950,180 C 982,164 1004,138 1034,156 C 1064,172 1088,188 1114,174" '
        'fill="none" stroke="#EF4444" stroke-width="2.6" stroke-linecap="round"/>',
        layer="wires",
    )

    for idx, (tx, tlbl, st_y, obs_y) in enumerate(dec_ts):
        c.raw(f'<line x1="{tx}" y1="{enc_axis_y-5}" x2="{tx}" y2="{enc_axis_y+5}" stroke="#475569" stroke-width="1.3"/>', layer="modules")
        c.text(tx, enc_axis_y + 16, tlbl, size=10.8, italic=True, font=SERIF_FONT, fill="#1E293B")
        if idx == 0:
            c.raw(f'<circle cx="{tx}" cy="{st_y}" r="8.5" fill="{DEC_F}" stroke="#991B1B" stroke-width="1.6"/>', layer="modules")
            c.text(tx, st_y - 18, "Z₀", size=10.5, italic=True, font=SERIF_FONT, weight="bold", fill="#991B1B")
        else:
            diamond(c, tx, st_y, 9.5, fill=DEC_F, stroke="#991B1B")
            if tlbl in ("t₁", "tₖ", "tₘ"):
                c.text(tx, st_y - 17, f"Z({tlbl})", size=9.5, italic=True, font=SERIF_FONT, fill="#991B1B")
        c.arrow([(tx, st_y + 11), (tx, obs_y - 8)], color="#334155", width=1.3, dashed=True)
        c.raw(f'<circle cx="{tx}" cy="{obs_y}" r="5" fill="#F97316" stroke="#9A3412" stroke-width="1.1"/>', layer="modules")
    c.text(898, 232, "Readout Head", size=9.5, fill="#475569")

    # ---- Far Right: Continuous Forecast Waveforms ----
    c.container(1176, 44, 164, 294, title="Continuous Forecast", fill="#F8FAFC", stroke="#64748B", stroke_width=1.3, rx=10, dashed=False, title_size=11)
    c.arrow([(1158, 190), (1174, 190)], color="#DC2626", width=1.7)
    for i, (vals, col, vn) in enumerate(zip(waves, V_COLS, var_names)):
        wy = 76 + i * 58
        ext_vals = vals[:6] + [vals[5] * 0.8 + 0.15, vals[6] * 0.7 + 0.25, vals[7] * 0.9 + 0.05]
        c.waveform(1190, wy, 136, 38, ext_vals, stroke=col, stroke_width=1.7, frame=True, frame_fill="#FFFFFF", frame_stroke="#CBD5E1")
        c.raw(f'<line x1="1278" y1="{wy+2}" x2="1278" y2="{wy+36}" stroke="#DC2626" stroke-width="1.0" stroke-dasharray="3,2"/>', layer="modules")
        c.text(1192, wy + 47, f"ŷ ({vn})", size=9.2, anchor="start", fill=col, weight="bold")
    c.text(1258, 272, "Arbitrary Query t", size=10, italic=True, font=SERIF_FONT, fill="#334155")
    c.text(1258, 292, "x̂(t₀…tₘ) ∈ ℝ(N × M)", size=10.2, italic=True, font=SERIF_FONT, weight="bold", fill="#991B1B")

    # ==================== CLEAN CALLOUT FROM BOTTOM OF DECODER TO PANEL (b) (ZERO AXIS CROSSING!) ====================
    c.zoom_callout(((820, 338), (1090, 338)), ((64, 392), (1296, 392)), color="#DC2626", width=1.4)
    c.text(955, 364, "Expand ODE Vector Field f_θ(Z(t), G)", size=9.8, italic=True, weight="bold", fill="#991B1B")

    # ==================== BOTTOM TIER (b): Micro Expansion of Graph-Biased ODE Vector Field ====================
    c.container(20, 392, 1320, 296, title="(b) Micro Expansion: Graph-Biased ODE Vector Field  dZ/dt = f_θ(Z(t), G)", fill="#FAFBFD", stroke="#334155", stroke_width=1.6, rx=12, dashed=False, title_size=13, title_fill="#0F172A")

    # ---- Left Section: 3D Segmented Node-State Cuboids ----
    c.text(106, 436, "Latent Node States Z(t)", size=11, weight="bold", fill="#0F172A")
    cub_specs = [
        (56, 474, "#38BDF8", "#7DD3FC", "#0284C7", "v₁"),
        (56, 522, "#14B8A6", "#5EEAD4", "#0F766E", "v₂"),
        (56, 570, "#F59E0B", "#FDE68A", "#B45309", "v₃"),
    ]
    for cx_b, cy_b, ff, ft, fs, vlbl in cub_specs:
        c.tensor_cuboid(cx_b, cy_b, 84, 24, depth=12, segments=4, fill_front=ff, fill_top=ft, fill_side=fs, stroke="#0F172A")
        c.text(cx_b - 12, cy_b + 12, vlbl, size=10, italic=True, font=SERIF_FONT, anchor="end", fill="#1E293B")
    c.arrow([(36, 476), (36, 596)], color="#D97706", width=1.5, start_arrow=True, end_arrow=True)
    c.text(28, 536, "Nodes N", size=9.2, weight="bold", fill="#B45309", rotate=-90)
    c.arrow([(58, 616), (140, 616)], color="#0284C7", width=1.5, start_arrow=True, end_arrow=True)
    c.text(99, 630, "Features D", size=9.5, weight="bold", fill="#0369A1")

    px_q = 204
    c.stacked_cards(px_q, 462, 70, 32, "Linear Q", count=3, dx=4, dy=-3, fill="#E0F2FE", stroke="#0284C7", font_size=10.2)
    c.stacked_cards(px_q, 526, 70, 32, "Linear K", count=3, dx=4, dy=-3, fill="#E0F2FE", stroke="#0284C7", font_size=10.2)
    c.stacked_cards(px_q, 590, 70, 32, "Linear V", count=3, dx=4, dy=-3, fill="#CCFBF1", stroke="#0F766E", font_size=10.2)
    c.arrow([(156, 534), (178, 534), (178, 478), (px_q - 2, 478)], color="#1E293B", width=1.5)
    c.arrow([(156, 534), (px_q - 2, 542)], color="#1E293B", width=1.5)
    c.arrow([(156, 534), (178, 534), (178, 606), (px_q - 2, 606)], color="#1E293B", width=1.5)

    # ---- Center Section: Graph-Biased Attention + Vector Field Derivative ----
    c.module_box(316, 490, 92, 34, "MatMul (QKᵀ)", fill="#DBEAFE", stroke="#2563EB", rx=7, font_size=10.5, bold=True, text_fill="#1E3A8A")
    c.arrow([(px_q + 76, 478), (298, 478), (298, 500), (314, 500)], color="#0284C7", width=1.5)
    c.arrow([(px_q + 76, 542), (298, 542), (298, 514), (314, 514)], color="#0284C7", width=1.5)

    c.module_box(432, 490, 74, 34, "Scale 1/√d", fill="#FEF3C7", stroke="#D97706", rx=7, font_size=10.2, bold=True, text_fill="#78350F")
    c.arrow([(410, 507), (430, 507)], color="#1E293B", width=1.5)

    c.op_circle(540, 507, "+", r=13, fill="#EEF2FF", stroke=GRAPH_C, font_size=16)
    c.arrow([(508, 507), (525, 507)], color="#1E293B", width=1.5)

    c.module_box(580, 490, 76, 34, "SoftMax", fill="#DCFCE7", stroke="#15803D", rx=7, font_size=10.5, bold=True, text_fill="#14532D")
    c.arrow([(555, 507), (578, 507)], color="#1E293B", width=1.5)

    c.module_box(572, 586, 92, 34, "MatMul (·V)", fill="#DBEAFE", stroke="#2563EB", rx=7, font_size=10.5, bold=True, text_fill="#1E3A8A")
    c.arrow([(618, 526), (618, 584)], color="#15803D", width=1.5)
    c.arrow([(px_q + 76, 606), (570, 606)], color="#0F766E", width=1.5)

    c.module_box(694, 576, 108, 54, ["Gated Residual", "MLP + Tanh"], fill="#F3E8FF", stroke="#7C3AED", rx=8, font_size=10.5, bold=True, text_fill="#5B21B6")
    c.arrow([(666, 603), (692, 603)], color="#1E293B", width=1.6)

    vx, vy, vw, vh = 694, 452, 108, 86
    c.raw(f'<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" rx="8" fill="#FFF1F2" stroke="#DC2626" stroke-width="1.6"/>', layer="modules")
    for qy in (468, 486, 504, 522):
        for qx in (708, 728, 748, 768, 788):
            ang = math.sin((qx - 748) * 0.04) * 0.55 - 0.35
            dx, dy = math.cos(ang) * 9, math.sin(ang) * 9
            c.raw(
                f'<line x1="{qx-dx/2:.1f}" y1="{qy-dy/2:.1f}" x2="{qx+dx/2:.1f}" y2="{qy+dy/2:.1f}" '
                f'stroke="#F87171" stroke-width="1.1" opacity="0.45"/>',
                layer="modules",
            )
    c.text(vx + vw / 2, vy + 36, "dZ / dt", size=14, italic=True, font=SERIF_FONT, weight="bold", fill="#991B1B")
    c.text(vx + vw / 2, vy + 58, "ODE Derivative", size=9.8, weight="bold", fill="#B91C1C")
    c.arrow([(748, 574), (748, 540)], color="#DC2626", width=1.8)

    # ---- Right Section: Graphormer Matrices + Sensor Graph ----
    sp_palette = ["#FFFFFF", "#DBEAFE", "#93C5FD", "#3B82F6", "#1D4ED8"]
    sp_dist = [
        [0, 1, 2, 3, 2],
        [1, 0, 1, 2, 2],
        [2, 1, 0, 1, 3],
        [3, 2, 1, 0, 1],
        [2, 2, 3, 1, 0],
    ]
    edge_palette = {0: "#FFFFFF", 1: "#FCA5A5", 2: "#FDBA74", 3: "#86EFAC", 4: "#C4B5FD", 5: "#93C5FD"}
    edge_types = [
        [0, 1, 2, 0, 3],
        [1, 0, 5, 0, 4],
        [2, 5, 0, 1, 0],
        [0, 0, 1, 0, 3],
        [3, 4, 0, 3, 0],
    ]
    v_lbls = ["v₁", "v₂", "v₃", "v₄", "v₅"]
    c.matrix_grid(886, 436, 5, 5, cell=16, color_fn=lambda r, col: sp_palette[sp_dist[r][col]], row_labels=v_lbls, col_labels=v_lbls, title="Spatial Encoding B_sp")
    c.matrix_grid(886, 566, 5, 5, cell=16, color_fn=lambda r, col: edge_palette[edge_types[r][col]], row_labels=v_lbls, title="Edge Encoding B_edge")

    # Clean overhead bias injection bracket with label cleanly ABOVE horizontal rail (zero arrow-text collision!)
    c.raw('<path d="M 862,476 L 844,476 L 844,606 L 862,606" fill="none" stroke="#4F46E5" stroke-width="1.6" stroke-linejoin="round"/>', layer="wires")
    c.arrow([(844, 541), (826, 541), (826, 424), (540, 424), (540, 492)], color=GRAPH_C, width=1.7, rounded=6)
    c.text(684, 412, "Structural Bias Injection: + B_sp + B_edge", size=10, italic=True, font=SERIF_FONT, weight="bold", fill=GRAPH_C)

    # Curly brace linking sensor graph to matrices
    c.raw(
        '<path d="M 1000,440 C 1018,440 1014,532 1030,540 C 1014,548 1018,640 1000,640" '
        'fill="none" stroke="#0D9488" stroke-width="1.8" stroke-linecap="round"/>',
        layer="wires",
    )

    c.container(1046, 428, 272, 236, title="Sensor Topology Graph G = (V, E)", fill="#FFFFFF", stroke="#CBD5E1", stroke_width=1.2, rx=10, dashed=False, title_pos="bottom-center", title_size=10.5, title_fill="#334155")
    g_nodes = [
        (1152, 482, 18, "#0D9488", "v₁"),
        (1086, 556, 12, "#99F6E4", "v₂"),
        (1176, 586, 15, "#38BDF8", "v₃"),
        (1276, 568, 13, "#86EFAC", "v₄"),
        (1262, 492, 11, "#FDE68A", "v₅"),
    ]
    g_edges = [
        (0, 1, "#F87171", True),
        (0, 2, "#FB923C", True),
        (0, 4, "#4ADE80", True),
        (1, 2, "#60A5FA", True),
        (1, 4, "#A78BFA", True),
        (2, 3, "#F87171", True),
        (3, 4, "#4ADE80", True),
    ]
    c.graph_network(g_nodes, g_edges)
    c.text(1182, 630, "Node size = degree · Dashed color = link type", size=9.2, italic=True, fill="#64748B")

    c.save(out_svg)


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "st_graphode.svg"
    build_diagram(out)
    print(f"Wrote {out}")
