#!/usr/bin/env python3
"""Generate publication-grade SVG for Case 3: ST-GraphODE.

Color strategy (Latent ODE unboxed white canvas + Graphormer + Nature/AlphaFold 3 restraint):
  - Top Tier (a): Pure white unboxed interiors (hairline neutral dividers only) so the botanical emerald reverse ODE
    trajectories and crimson forward ODESolve trajectories carry 100% of visual energy on white space.
  - Bottom Tier (b): Nature-style calm off-white compute ops (#F4F4F4 + #222222 stroke) letting the 3D variate
    cuboids, concrete 5-node sensor graph, 5×5 spatial/edge matrices, deep navy bias wire, and crimson dZ/dt derivative
    card own clear focal dominance.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SKILL_DIR / "assets" / "components"))

from svg_primitives import SvgCanvas, SERIF_FONT


def diamond(c: SvgCanvas, cx: float, cy: float, r: float, fill: str, stroke: str) -> None:
    pts = f"{cx:.1f},{cy-r:.1f} {cx+r:.1f},{cy:.1f} {cx:.1f},{cy+r:.1f} {cx-r:.1f},{cy:.1f}"
    c.raw(f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="1.35"/>', layer="modules")


def build_diagram(out_svg: Path) -> None:
    c = SvgCanvas(1360, 708, background="#FFFFFF")

    INK = "#1E1E1E"
    MUTED = "#595959"
    NEUT_BOX = "#F4F5F5"
    ENC_C = "#2B8A5E"      # Botanical emerald (reverse ODE-RNN)
    ENC_F = "#D4EFE0"
    DEC_C = "#C93B3B"      # Editorial crimson (forward ODE solver)
    DEC_F = "#F8D8D8"
    POST_F = "#B8CFF0"     # Latent ODE classic periwinkle posterior
    GRAPH_C = "#264B8A"    # Deep academic navy for structural bias rail
    V_COLS = ["#2B6CB0", "#2A857C", "#C87D1E"]  # Muted scientific variate colors

    # ==================== TOP TIER (a): Pure White Unboxed Continuous-Time Pipeline ====================
    c.text(680, 22, "(a) ST-GraphODE: Reverse Graph ODE-RNN Encoder → Variational Posterior → Forward Graph Neural ODE Decoder", size=14, weight="bold", fill=INK)

    # ---- Far Left: Irregular Multivariate Waveforms (clean white card, thin neutral border) ----
    c.container(20, 44, 178, 294, title="Irregular Sensor Series", fill="#FFFFFF", stroke="#999999", stroke_width=1.1, rx=7, dashed=False, title_size=11, title_fill=INK)
    waves = [
        [0.2, 0.7, 0.5, 0.9, 0.4, 0.6, 0.85, 0.3, 0.5],
        [0.8, 0.4, 0.6, 0.3, 0.7, 0.9, 0.5, 0.6, 0.25],
        [0.3, 0.4, 0.85, 0.6, 0.2, 0.5, 0.75, 0.9, 0.65],
    ]
    var_names = ["Node v₁", "Node v₂", "Node v₃"]
    for i, (vals, col, vn) in enumerate(zip(waves, V_COLS, var_names)):
        wy = 76 + i * 58
        c.waveform(34, wy, 150, 38, vals, stroke=col, stroke_width=1.7, frame=True, frame_fill="#FFFFFF", frame_stroke="#CCCCCC")
        for dot_i in (1, 3, 4, 7):
            dx = 38 + 142 * (dot_i / (len(vals) - 1))
            vmin, vmax = min(vals), max(vals)
            dy = wy + 35 - 32 * ((vals[dot_i] - vmin) / (vmax - vmin))
            c.raw(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="2.7" fill="{col}" stroke="#FFFFFF" stroke-width="0.7"/>', layer="modules")
        c.text(36, wy + 47, vn, size=9.2, anchor="start", fill=col, weight="bold")
    c.text(109, 272, "Non-uniform t₀ … tₖ", size=10, italic=True, font=SERIF_FONT, fill=MUTED)
    c.text(109, 290, "X ∈ ℝ(N × K)", size=10.5, italic=True, font=SERIF_FONT, weight="bold", fill=INK)
    c.module_box(36, 304, 146, 24, "+ Sensor Graph G=(V,E)", fill="#F4F5F5", stroke=GRAPH_C, stroke_width=1.2, rx=11, font_size=9.8, bold=True, text_fill=GRAPH_C)

    # ---- Left-Center: Reverse Graph ODE-RNN Encoder (Pure White Interior — Latent ODE Style!) ----
    c.container(218, 44, 416, 294, title="Reverse Graph ODE-RNN Encoder (tₖ → t₀)", fill="#FFFFFF", stroke="#888888", stroke_width=1.2, rx=8, dashed=True, title_size=11.5, title_fill=INK)

    enc_axis_y = 304
    c.arrow([(610, enc_axis_y), (236, enc_axis_y)], color="#444444", width=1.4, end_arrow=True)
    enc_ts = [(266, "tₖ", 262, 148), (326, "tₖ₋₁", 270, 180), (420, "tᵢ", 248, 138), (528, "t₁", 268, 174), (596, "t₀", 258, 128)]
    for tx, tlbl, obs_y, st_y in enc_ts:
        c.raw(f'<line x1="{tx}" y1="{enc_axis_y-5}" x2="{tx}" y2="{enc_axis_y+5}" stroke="#444444" stroke-width="1.2"/>', layer="modules")
        c.text(tx, enc_axis_y + 16, tlbl, size=10.8, italic=True, font=SERIF_FONT, fill=INK)
        c.raw(f'<circle cx="{tx}" cy="{obs_y}" r="5.2" fill="#4BAE6E" stroke="{INK}" stroke-width="1.1"/>', layer="modules")
        if tlbl in ("tₖ", "t₀"):
            c.text(tx - 13, obs_y + 2, f"x({tlbl})", size=9.4, italic=True, font=SERIF_FONT, anchor="end", fill=INK)

    ode_hops = [
        ((266, 148), (326, 128), 180),
        ((326, 180), (420, 188), 138),
        ((420, 138), (528, 118), 174),
        ((528, 174), (596, 186), 128),
    ]
    for (x0, y0), (x1, y_pre), y_post in ode_hops:
        mx1 = x0 + (x1 - x0) * 0.35
        mx2 = x0 + (x1 - x0) * 0.68
        c.curved_arrow((x0 + 9, y0), (mx1, y0 - 20), (mx2, y_pre + 20), (x1 - 3, y_pre), color=ENC_C, width=2.3, end_arrow=False)
        if y_post > y_pre:
            c.arrow([(x1, y_pre), (x1, y_post - 11)], color="#1A5E3F", width=1.8)
        else:
            c.arrow([(x1, y_pre), (x1, y_post + 11)], color="#1A5E3F", width=1.8)

    for idx, (tx, tlbl, obs_y, st_y) in enumerate(enc_ts):
        c.arrow([(tx, obs_y - 7), (tx, st_y + 12)], color=INK, width=1.25, dashed=True)
        diamond(c, tx, st_y, 10.2, fill=ENC_F if idx > 0 else "#FFFFFF", stroke=INK)

    c.text(372, 214, "Continuous ODE", size=9.8, weight="bold", fill=ENC_C)
    c.text(476, 92, "Graph-GRU Jump", size=9.8, weight="bold", fill="#1A5E3F")
    c.text(266, 118, "H(tₖ)", size=10, italic=True, font=SERIF_FONT, fill=INK)
    c.text(596, 102, "H(t₀)", size=10, italic=True, font=SERIF_FONT, weight="bold", fill=INK)

    c.arrow([(200, 190), (216, 190)], color=INK, width=1.6)

    # ---- Center Variational Bottleneck ----
    c.module_box(658, 128, 56, 76, ["μ", "σ"], fill=POST_F, stroke=INK, stroke_width=1.4, rx=10, font_size=15, bold=True, text_fill=INK)
    c.text(686, 110, "q(Z₀ | X, G)", size=10.8, italic=True, font=SERIF_FONT, weight="bold", fill=INK)
    c.arrow([(608, 128), (636, 128), (636, 166), (656, 166)], color=GRAPH_C, width=1.8)
    c.text(732, 166, "~", size=18, weight="bold", fill=INK)

    # ---- Right: Forward Coupled Graph Neural ODE Decoder (Clean White + Subtle Extrapolation Tint) ----
    c.container(750, 44, 406, 294, title="Forward Graph Neural ODE Decoder", fill="#FFFFFF", stroke="#888888", stroke_width=1.2, rx=8, dashed=True, title_size=11.5, title_fill=INK)

    # Ultra-subtle warm-stone extrapolation zone (t > t_K)
    c.raw('<rect x="994" y="72" width="152" height="248" rx="5" fill="#F7F4F2" stroke="#D5C9C2" stroke-width="1.0" stroke-dasharray="4,3"/>', layer="containers")
    c.text(1070, 86, "Extrapolation (t > tₖ)", size=9.5, weight="bold", fill=DEC_C)

    c.container(806, 108, 330, 106, title="ODESolve( f_θ(Z(t), G),  Z₀,  (t₀…tₘ) )", fill="none", stroke=DEC_C, stroke_width=1.35, rx=8, dashed=True, title_pos="top-center", title_size=10.4, title_fill=DEC_C)

    c.arrow([(768, enc_axis_y), (1140, enc_axis_y)], color="#444444", width=1.4, end_arrow=True)
    dec_ts = [(776, "t₀", 172, 260), (854, "t₁", 158, 272), (950, "tₖ", 180, 248), (1034, "tₖ₊₁", 156, 266), (1114, "tₘ", 174, 256)]

    c.raw(
        f'<path d="M 776,172 C 804,142 828,144 854,158 C 888,176 916,196 950,180 C 982,164 1004,138 1034,156 C 1064,172 1088,188 1114,174" '
        f'fill="none" stroke="{DEC_C}" stroke-width="2.6" stroke-linecap="round"/>',
        layer="wires",
    )

    for idx, (tx, tlbl, st_y, obs_y) in enumerate(dec_ts):
        c.raw(f'<line x1="{tx}" y1="{enc_axis_y-5}" x2="{tx}" y2="{enc_axis_y+5}" stroke="#444444" stroke-width="1.2"/>', layer="modules")
        c.text(tx, enc_axis_y + 16, tlbl, size=10.8, italic=True, font=SERIF_FONT, fill=INK)
        if idx == 0:
            c.raw(f'<circle cx="{tx}" cy="{st_y}" r="8.2" fill="{DEC_F}" stroke="{INK}" stroke-width="1.4"/>', layer="modules")
            c.text(tx, st_y - 18, "Z₀", size=10.5, italic=True, font=SERIF_FONT, weight="bold", fill=INK)
        else:
            diamond(c, tx, st_y, 9.5, fill=DEC_F, stroke=INK)
            if tlbl in ("t₁", "tₖ", "tₘ"):
                c.text(tx, st_y - 17, f"Z({tlbl})", size=9.5, italic=True, font=SERIF_FONT, fill=INK)
        c.arrow([(tx, st_y + 11), (tx, obs_y - 8)], color=INK, width=1.25, dashed=True)
        c.raw(f'<circle cx="{tx}" cy="{obs_y}" r="4.8" fill="#D97D28" stroke="{INK}" stroke-width="1.1"/>', layer="modules")
    c.text(898, 232, "Readout Head", size=9.5, fill=MUTED)

    # ---- Far Right: Continuous Forecast Waveforms ----
    c.container(1176, 44, 164, 294, title="Continuous Forecast", fill="#FFFFFF", stroke="#999999", stroke_width=1.1, rx=7, dashed=False, title_size=11, title_fill=INK)
    c.arrow([(1158, 190), (1174, 190)], color=DEC_C, width=1.6)
    for i, (vals, col, vn) in enumerate(zip(waves, V_COLS, var_names)):
        wy = 76 + i * 58
        ext_vals = vals[:6] + [vals[5] * 0.8 + 0.15, vals[6] * 0.7 + 0.25, vals[7] * 0.9 + 0.05]
        c.waveform(1190, wy, 136, 38, ext_vals, stroke=col, stroke_width=1.7, frame=True, frame_fill="#FFFFFF", frame_stroke="#CCCCCC")
        c.raw(f'<line x1="1278" y1="{wy+2}" x2="1278" y2="{wy+36}" stroke="{DEC_C}" stroke-width="1.1" stroke-dasharray="3,2"/>', layer="modules")
        c.text(1192, wy + 47, f"ŷ ({vn})", size=9.2, anchor="start", fill=col, weight="bold")
    c.text(1258, 272, "Arbitrary Query t", size=10, italic=True, font=SERIF_FONT, fill=MUTED)
    c.text(1258, 292, "x̂(t₀…tₘ) ∈ ℝ(N × M)", size=10.2, italic=True, font=SERIF_FONT, weight="bold", fill=DEC_C)

    # ==================== CLEAN CALLOUT FROM DECODER TO PANEL (b) ====================
    c.zoom_callout(((820, 338), (1090, 338)), ((64, 392), (1296, 392)), color=DEC_C, width=1.35)
    c.text(955, 364, "Expand ODE Vector Field f_θ(Z(t), G)", size=9.8, italic=True, weight="bold", fill=DEC_C)

    # ==================== BOTTOM TIER (b): Nature Restraint + Graphormer Structural Bias ====================
    c.container(20, 392, 1320, 296, title="(b) Micro Expansion: Graph-Biased ODE Vector Field  dZ/dt = f_θ(Z(t), G)", fill="#FFFFFF", stroke=INK, stroke_width=1.4, rx=8, dashed=False, title_size=13, title_fill=INK)

    # ---- Left Section: 3D Segmented Node-State Cuboids (muted scientific petrol/teal/ochre) ----
    c.text(106, 436, "Latent Node States Z(t)", size=11, weight="bold", fill=INK)
    cub_specs = [
        (56, 474, "#5C92C4", "#8EB8DD", "#3A6B9C", "v₁"),
        (56, 522, "#4EA096", "#83C2BA", "#2D736B", "v₂"),
        (56, 570, "#D99A3E", "#EAC07E", "#A66E1F", "v₃"),
    ]
    for cx_b, cy_b, ff, ft, fs, vlbl in cub_specs:
        c.tensor_cuboid(cx_b, cy_b, 84, 24, depth=12, segments=4, fill_front=ff, fill_top=ft, fill_side=fs, stroke=INK)
        c.text(cx_b - 12, cy_b + 12, vlbl, size=10, italic=True, font=SERIF_FONT, anchor="end", fill=INK)
    c.arrow([(36, 476), (36, 596)], color="#A66E1F", width=1.5, start_arrow=True, end_arrow=True)
    c.text(28, 536, "Nodes N", size=9.2, weight="bold", fill="#A66E1F", rotate=-90)
    c.arrow([(58, 616), (140, 616)], color="#3A6B9C", width=1.5, start_arrow=True, end_arrow=True)
    c.text(99, 630, "Features D", size=9.5, weight="bold", fill="#3A6B9C")

    # Routine attention projections & ops in AlphaFold-3 calm neutral off-white + crisp charcoal ink!
    px_q = 204
    c.stacked_cards(px_q, 462, 70, 32, "Linear Q", count=3, dx=4, dy=-3, fill=NEUT_BOX, stroke=INK, font_size=10.2)
    c.stacked_cards(px_q, 526, 70, 32, "Linear K", count=3, dx=4, dy=-3, fill=NEUT_BOX, stroke=INK, font_size=10.2)
    c.stacked_cards(px_q, 590, 70, 32, "Linear V", count=3, dx=4, dy=-3, fill=NEUT_BOX, stroke=INK, font_size=10.2)
    c.arrow([(156, 534), (178, 534), (178, 478), (px_q - 2, 478)], color=INK, width=1.45)
    c.arrow([(156, 534), (px_q - 2, 542)], color=INK, width=1.45)
    c.arrow([(156, 534), (178, 534), (178, 606), (px_q - 2, 606)], color=INK, width=1.45)

    c.module_box(316, 490, 92, 34, "MatMul (QKᵀ)", fill=NEUT_BOX, stroke=INK, stroke_width=1.3, rx=5, font_size=10.5, bold=False, text_fill=INK)
    c.arrow([(px_q + 76, 478), (298, 478), (298, 500), (314, 500)], color=INK, width=1.4)
    c.arrow([(px_q + 76, 542), (298, 542), (298, 514), (314, 514)], color=INK, width=1.4)

    c.module_box(432, 490, 74, 34, "Scale 1/√d", fill=NEUT_BOX, stroke=INK, stroke_width=1.3, rx=5, font_size=10.2, bold=False, text_fill=INK)
    c.arrow([(410, 507), (430, 507)], color=INK, width=1.4)

    # Focal bias junction ⊕ in deep academic navy
    c.op_circle(540, 507, "+", r=13, fill="#E8EEF8", stroke=GRAPH_C, font_size=16)
    c.arrow([(508, 507), (525, 507)], color=INK, width=1.4)

    c.module_box(580, 490, 76, 34, "SoftMax", fill=NEUT_BOX, stroke=INK, stroke_width=1.3, rx=5, font_size=10.5, bold=False, text_fill=INK)
    c.arrow([(555, 507), (578, 507)], color=INK, width=1.4)

    c.module_box(572, 586, 92, 34, "MatMul (·V)", fill=NEUT_BOX, stroke=INK, stroke_width=1.3, rx=5, font_size=10.5, bold=False, text_fill=INK)
    c.arrow([(618, 526), (618, 584)], color=INK, width=1.4)
    c.arrow([(px_q + 76, 606), (570, 606)], color=INK, width=1.4)

    c.module_box(694, 576, 108, 54, ["Gated Residual", "MLP + Tanh"], fill=NEUT_BOX, stroke=INK, stroke_width=1.3, rx=6, font_size=10.5, bold=False, text_fill=INK)
    c.arrow([(666, 603), (692, 603)], color=INK, width=1.5)

    # Focal ODE Derivative output card with subtle quiver vector field (crimson emphasis!)
    vx, vy, vw, vh = 694, 452, 108, 86
    c.raw(f'<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" rx="6" fill="#FDF2F2" stroke="{DEC_C}" stroke-width="1.7"/>', layer="modules")
    for qy in (468, 486, 504, 522):
        for qx in (708, 728, 748, 768, 788):
            ang = math.sin((qx - 748) * 0.04) * 0.55 - 0.35
            dx, dy = math.cos(ang) * 9, math.sin(ang) * 9
            c.raw(
                f'<line x1="{qx-dx/2:.1f}" y1="{qy-dy/2:.1f}" x2="{qx+dx/2:.1f}" y2="{qy+dy/2:.1f}" '
                f'stroke="{DEC_C}" stroke-width="1.0" opacity="0.35"/>',
                layer="modules",
            )
    c.text(vx + vw / 2, vy + 36, "dZ / dt", size=14, italic=True, font=SERIF_FONT, weight="bold", fill=DEC_C)
    c.text(vx + vw / 2, vy + 58, "ODE Derivative", size=9.8, weight="bold", fill=INK)
    c.arrow([(748, 574), (748, 540)], color=DEC_C, width=1.8)

    # ---- Right Section: Graphormer Matrices + Concrete 5-Node Sensor Graph ----
    sp_palette = ["#FFFFFF", "#DAE7F7", "#9BBCE8", "#4D82C9", "#1E4E8C"]
    sp_dist = [
        [0, 1, 2, 3, 2],
        [1, 0, 1, 2, 2],
        [2, 1, 0, 1, 3],
        [3, 2, 1, 0, 1],
        [2, 2, 3, 1, 0],
    ]
    # Graphormer muted scientific edge-type palette
    edge_palette = {0: "#FFFFFF", 1: "#E5989B", 2: "#EBB882", 3: "#9FD1A8", 4: "#BFA9D9", 5: "#9BBCE8"}
    edge_types = [
        [0, 1, 2, 0, 3],
        [1, 0, 5, 0, 4],
        [2, 5, 0, 1, 0],
        [0, 0, 1, 0, 3],
        [3, 4, 0, 3, 0],
    ]
    v_lbls = ["v₁", "v₂", "v₃", "v₄", "v₅"]
    c.matrix_grid(886, 436, 5, 5, cell=16, color_fn=lambda r, col: sp_palette[sp_dist[r][col]], stroke="#333333", row_labels=v_lbls, col_labels=v_lbls, title="Spatial Encoding B_sp")
    c.matrix_grid(886, 566, 5, 5, cell=16, color_fn=lambda r, col: edge_palette[edge_types[r][col]], stroke="#333333", row_labels=v_lbls, title="Edge Encoding B_edge")

    c.raw(f'<path d="M 862,476 L 844,476 L 844,606 L 862,606" fill="none" stroke="{GRAPH_C}" stroke-width="1.6" stroke-linejoin="round"/>', layer="wires")
    c.arrow([(844, 541), (826, 541), (826, 424), (540, 424), (540, 492)], color=GRAPH_C, width=1.7, rounded=6)
    c.text(684, 412, "Structural Bias Injection: + B_sp + B_edge", size=10, italic=True, font=SERIF_FONT, weight="bold", fill=GRAPH_C)

    c.raw(
        '<path d="M 1000,440 C 1018,440 1014,532 1030,540 C 1014,548 1018,640 1000,640" '
        'fill="none" stroke="#4D8A82" stroke-width="1.7" stroke-linecap="round"/>',
        layer="wires",
    )

    c.container(1046, 428, 272, 236, title="Sensor Topology Graph G = (V, E)", fill="#FFFFFF", stroke="#BBBBBB", stroke_width=1.1, rx=7, dashed=False, title_pos="bottom-center", title_size=10.5, title_fill=INK)
    g_nodes = [
        (1152, 482, 18, "#4E948A", "v₁"),
        (1086, 556, 12, "#C2DDD8", "v₂"),
        (1176, 586, 15, "#74A5CE", "v₃"),
        (1276, 568, 13, "#A8CFA9", "v₄"),
        (1262, 492, 11, "#E6C78A", "v₅"),
    ]
    g_edges = [
        (0, 1, "#D66B70", True),
        (0, 2, "#DC9249", True),
        (0, 4, "#67AD73", True),
        (1, 2, "#5D8CC4", True),
        (1, 4, "#977AC0", True),
        (2, 3, "#D66B70", True),
        (3, 4, "#67AD73", True),
    ]
    c.graph_network(g_nodes, g_edges)
    c.text(1182, 630, "Node size = degree · Dashed color = link type", size=9.2, italic=True, fill=MUTED)

    c.save(out_svg)


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "st_graphode.svg"
    build_diagram(out)
    print(f"Wrote {out}")
