#!/usr/bin/env python3
"""Generate publication-grade SVG for Case 2: RouteDiT (Adaptive Sparse-MoE Diffusion Transformer) — V2 Refined."""

from __future__ import annotations

import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SKILL_DIR / "assets" / "components"))

from svg_primitives import SvgCanvas, SERIF_FONT


def draw_circle_vector(c: SvgCanvas, x: float, y: float, w: float, h: float = 22, count: int = 8, fill: str = "#FFFFFF", stroke: str = "#334155") -> None:
    c.raw(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="#FFFFFF" stroke="{stroke}" stroke-width="1.3"/>', layer="modules")
    r = min(6.0, (h - 8) / 2)
    cy = y + h / 2
    usable_w = w - 16
    step = usable_w / max(1, count - 1)
    for i in range(count):
        if i == count // 2:
            c.text(x + 8 + i * step, cy - 1, "···", size=11, weight="bold", fill="#475569", layer="modules")
        else:
            cx = x + 8 + i * step
            c.raw(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1.1"/>', layer="modules")


def build_diagram(out_svg: Path) -> None:
    c = SvgCanvas(1340, 760, background="#FFFFFF")

    LATENT_F, LATENT_S = "#E2E8F0", "#64748B"
    NORM_F, NORM_S = "#DBEAFE", "#3B82F6"
    ATTN_F, ATTN_S = "#FDE68A", "#D97706"
    SHARED_F, SHARED_S = "#BBF7D0", "#15803D"
    ROUTED_F, ROUTED_S = "#E0F2FE", "#0284C7"
    COND_F, COND_S = "#EDE9FE", "#7C3AED"
    SCALAR_F, SCALAR_S = "#F5D0FE", "#A21CAF"
    OUT_F, OUT_S = "#DCFCE7", "#16A34A"

    # ==================== LEFT MACRO COLUMN: RouteDiT Backbone ====================
    mx = 168
    c.text(mx, 22, "RouteDiT Backbone", size=14, weight="bold", fill="#0F172A")

    c.module_box(32, 676, 134, 52, "Noised Latent zₜ", sublabel="32 × 32 × 4", fill=LATENT_F, stroke=LATENT_S, rx=8, font_size=11.5, bold=True)
    c.module_box(184, 676, 126, 52, "Timestep t + Cond c", sublabel="Sinusoid / Text Emb", fill=COND_F, stroke=COND_S, rx=8, font_size=11, bold=True, text_fill="#5B21B6")

    c.module_box(32, 602, 134, 42, "Patchify + 2D Pos", sublabel="p=2 → 256 × D", fill="#F1F5F9", stroke="#475569", rx=7, font_size=11)
    c.module_box(184, 602, 126, 42, "Cond Embed → y", sublabel="MLP(t) ⊕ Emb(c)", fill=COND_F, stroke=COND_S, rx=7, font_size=11, text_fill="#5B21B6")
    c.arrow([(99, 674), (99, 646)], color="#1E293B", width=1.6)
    c.arrow([(247, 674), (247, 646)], color="#7C3AED", width=1.6)

    # N x RouteDiT Block container (generous top margin so top ⊕ sits cleanly inside!)
    c.container(36, 198, 268, 362, title="RouteDiT Block", badge="× N", fill="#FFFDF5", stroke="#2563EB", stroke_width=1.7, rx=12, dashed=True, title_size=12, title_fill="#1E3A8A")

    c.module_box(76, 496, 184, 34, "LayerNorm + adaLN (γ₁, β₁)", fill=NORM_F, stroke=NORM_S, font_size=10.5)
    c.module_box(76, 424, 184, 44, "RoPE Multi-Head Attention", sublabel="+ Gate α₁", fill=ATTN_F, stroke=ATTN_S, stroke_width=2.0, font_size=11, bold=True, text_fill="#78350F")
    c.op_circle(168, 396, "+", r=11, fill="#FFFFFF", stroke="#1E293B", font_size=14)
    c.module_box(76, 338, 184, 34, "LayerNorm + adaLN (γ₂, β₂)", fill=NORM_F, stroke=NORM_S, font_size=10.5)
    c.module_box(76, 264, 184, 48, "Cond-Aware Sparse MoE", sublabel="Shared + Top-2 Routed + α₂", fill="#E0F2FE", stroke="#0284C7", stroke_width=2.0, font_size=11, bold=True, text_fill="#0C4A6E")
    c.op_circle(168, 236, "+", r=11, fill="#FFFFFF", stroke="#1E293B", font_size=14)

    c.arrow([(99, 600), (99, 576), (168, 576), (168, 532)], color="#1E293B", width=1.6)
    c.arrow([(168, 494), (168, 470)], color="#1E293B", width=1.5)
    c.arrow([(168, 422), (168, 409)], color="#1E293B", width=1.5)
    c.arrow([(168, 383), (168, 374)], color="#1E293B", width=1.5)
    c.arrow([(168, 336), (168, 314)], color="#1E293B", width=1.5)
    c.arrow([(168, 262), (168, 249)], color="#1E293B", width=1.5)

    # Left residual loops
    c.arrow([(168, 542), (54, 542), (54, 396), (155, 396)], color="#475569", width=1.35)
    c.arrow([(168, 384), (54, 384), (54, 236), (155, 236)], color="#475569", width=1.35)

    # Conditioning bus y cleanly along right side of macro block
    c.arrow([(247, 600), (247, 574), (284, 574), (284, 288), (262, 288)], color="#7C3AED", width=1.5, dashed=True)
    c.arrow([(284, 513), (262, 513)], color="#7C3AED", width=1.4, dashed=True)
    c.arrow([(284, 355), (262, 355)], color="#7C3AED", width=1.4, dashed=True)
    c.text(294, 434, "Cond. y", size=9.8, italic=True, font=SERIF_FONT, fill="#6D28D9", rotate=-90)

    # Top macro output head
    c.module_box(68, 126, 200, 42, "Final adaLN + Unpatchify", sublabel="Linear → 32 × 32 × 4", fill=OUT_F, stroke=OUT_S, rx=7, font_size=11, bold=True, text_fill="#14532D")
    c.module_box(84, 52, 168, 46, "Predicted Velocity v_θ", sublabel="32 × 32 × 4", fill=LATENT_F, stroke=LATENT_S, rx=8, font_size=11.5, bold=True)
    c.arrow([(168, 223), (168, 170)], color="#1E293B", width=1.7)
    c.arrow([(168, 124), (168, 100)], color="#15803D", width=1.7)

    # ==================== DASHED ZOOM CALLOUTS ====================
    c.zoom_callout(((260, 266), (260, 310)), ((386, 26), (386, 396)), color="#0284C7", width=1.45)
    c.zoom_callout(((260, 426), (260, 466)), ((386, 424), (386, 736)), color="#D97706", width=1.45)

    # ==================== TOP-RIGHT MICRO PANEL (a): Condition-Aware Sparse MoE ====================
    c.container(386, 24, 934, 376, title="(a) Condition-Aware Sparse MoE FFN (Shared + Top-2 Routed)", fill="#F8FBFF", stroke="#0284C7", stroke_width=1.7, rx=12, dashed=True, title_size=13, title_fill="#0C4A6E")

    # Clean inline legend top-right
    c.raw(f'<rect x="1142" y="38" width="15" height="11" rx="3" fill="{SHARED_F}" stroke="{SHARED_S}" stroke-width="1.3"/>', layer="modules")
    c.text(1163, 43.5, "Shared Expert (Active)", size=9.6, anchor="start", fill="#1E293B")
    c.raw(f'<rect x="1142" y="55" width="15" height="11" rx="3" fill="{ROUTED_F}" stroke="#0F172A" stroke-width="2.1"/>', layer="modules")
    c.text(1163, 60.5, "Routed Expert (Top-2)", size=9.6, anchor="start", fill="#1E293B")
    c.raw(f'<rect x="1142" y="72" width="15" height="11" rx="3" fill="#F1F5F9" stroke="#94A3B8" stroke-width="1.1"/>', layer="modules")
    c.text(1163, 77.5, "Inactive Expert", size=9.6, anchor="start", fill="#64748B")

    # Input token hidden state u_i at bottom center (y=346) — label placed cleanly BELOW capsule so Residual wire never touches it!
    draw_circle_vector(c, 690, 346, 184, 22, count=9, fill="#E0F2FE", stroke="#0369A1")
    c.text(782, 383, "Input Hidden Token uᵢ", size=10.5, italic=True, font=SERIF_FONT, weight="bold", fill="#0C4A6E")

    # Condition vector y pill at bottom right
    c.module_box(912, 343, 114, 28, "Cond. Vector y", fill=COND_F, stroke=COND_S, rx=14, font_size=10.4, bold=True, text_fill="#5B21B6")

    # Condition-Aware Router + Top-2 Histogram (placed cleanly so gating arcs stay open!)
    c.module_box(764, 276, 146, 36, "Cond-Aware Router", sublabel="Softmax(W_r [uᵢ; y])", fill="#FEF3C7", stroke="#D97706", rx=7, font_size=10.4, bold=True, text_fill="#78350F")
    c.arrow([(782, 344), (782, 326), (818, 326), (818, 314)], color="#0369A1", width=1.5)
    c.arrow([(969, 341), (969, 326), (866, 326), (866, 314)], color="#7C3AED", width=1.5)

    # Mini histogram to the right of Router, with labels cleanly to its right so zero wire touches!
    c.router_barchart(936, 274, 110, 34, probs=[0.04, 0.58, 0.03, 0.05, 0.02, 0.31, 0.04, 0.03], active_indices=(1, 5), active_color="#F59E0B", inactive_color="#CBD5E1")
    c.text(1058, 286, "Top-2 Gating", size=9.6, weight="bold", anchor="start", fill="#B45309")
    c.text(1058, 302, "g₁=0.58 (E₂), g₂=0.31 (E₆)", size=9.2, italic=True, font=SERIF_FONT, anchor="start", fill="#92400E")
    c.arrow([(912, 294), (933, 294)], color="#D97706", width=1.4)

    # Expert Row at y=198..234
    shared_xs = [456, 532]
    for idx, sx in enumerate(shared_xs):
        c.module_box(sx, 198, 62, 36, f"S{idx+1}", sublabel="Shared", fill=SHARED_F, stroke=SHARED_S, stroke_width=1.6, rx=7, font_size=11, bold=True, text_fill="#14532D")
        c.curved_arrow((720, 344), (610, 322), (sx + 31, 280), (sx + 31, 236), color="#15803D", width=1.5)

    routed_xs = [632 + i * 78 for i in range(8)]
    active_set = {1, 5}
    for i, rx in enumerate(routed_xs):
        is_act = i in active_set
        c.module_box(
            rx, 198, 64, 36,
            f"E{i+1}",
            sublabel="Active" if is_act else "Idle",
            fill=ROUTED_F if is_act else "#F1F5F9",
            stroke="#0F172A" if is_act else "#94A3B8",
            stroke_width=2.2 if is_act else 1.1,
            rx=7, font_size=11, bold=is_act,
            text_fill="#0F172A" if is_act else "#64748B",
            opacity=1.0 if is_act else 0.72,
        )
        if is_act:
            c.curved_arrow((822, 274), (822, 252), (rx + 32, 252), (rx + 32, 236), color="#0284C7", width=1.8)

    # Gating multipliers ⊗ above active E2 and E6 (y=158)
    e2_cx = routed_xs[1] + 32
    e6_cx = routed_xs[5] + 32
    c.op_circle(e2_cx, 158, "×", r=11, fill="#FEF3C7", stroke="#B45309", font_size=14)
    c.op_circle(e6_cx, 158, "×", r=11, fill="#FEF3C7", stroke="#B45309", font_size=14)
    c.arrow([(e2_cx, 196), (e2_cx, 171)], color="#0F172A", width=1.7)
    c.arrow([(e6_cx, 196), (e6_cx, 171)], color="#0F172A", width=1.7)

    # Clean dashed gold gating arcs routed through the clear corridor (y=252 -> vertical gap between E3/E4 -> E2 ⊗; direct right -> E6 ⊗)
    c.arrow([(956, 272), (956, 250), (858, 250), (858, 158), (e2_cx + 13, 158)], color="#D97706", width=1.4, dashed=True, rounded=6)
    c.text(802, 148, "g₁", size=10, italic=True, font=SERIF_FONT, weight="bold", fill="#B45309")
    c.arrow([(1012, 272), (1012, 248), (1016, 248), (1016, 158), (e6_cx - 13, 158)], color="#D97706", width=1.4, dashed=True, rounded=5)
    c.text(1028, 148, "g₂", size=10, italic=True, font=SERIF_FONT, weight="bold", fill="#B45309")

    # Top aggregation rail at y=114 (Shared + Active Routed -> ⊕ at x=756 -> UP/RIGHT to Scale (α2) -> ⊕ -> Output h'_i at y=68!)
    sum_x, sum_y = 756, 114
    c.op_circle(sum_x, sum_y, "+", r=12, fill="#FFFFFF", stroke="#1E293B", font_size=16)
    for sx in shared_xs:
        c.arrow([(sx + 31, 196), (sx + 31, sum_y), (sum_x - 14, sum_y)], color="#15803D", width=1.5)
    c.arrow([(e2_cx, 145), (e2_cx, sum_y), (sum_x - 14, sum_y)], color="#0F172A", width=1.6)
    c.arrow([(e6_cx, 145), (e6_cx, sum_y), (sum_x + 14, sum_y)], color="#0F172A", width=1.6)

    # Clean top output row at y=68 (ZERO crossings with E6!)
    c.module_box(710, 52, 92, 32, "Scale (α₂)", fill=NORM_F, stroke=NORM_S, rx=7, font_size=10.8, bold=True, text_fill="#1E3A8A")
    c.arrow([(sum_x, sum_y - 13), (sum_x, 86)], color="#1E293B", width=1.6)
    c.op_circle(846, 68, "+", r=11, fill="#FFFFFF", stroke="#1E293B", font_size=15)
    c.arrow([(804, 68), (833, 68)], color="#1E293B", width=1.6)

    draw_circle_vector(c, 886, 57, 138, 22, count=7, fill="#DCFCE7", stroke="#15803D")
    c.arrow([(859, 68), (884, 68)], color="#15803D", width=1.6)
    c.text(1032, 68, "Output h'ᵢ", size=11, italic=True, font=SERIF_FONT, weight="bold", anchor="start", fill="#14532D")

    # Single clean residual wire from left edge of Token u_i around x=416 -> horizontal gap y=96 -> up into bottom of outer ⊕ (846, 81)
    c.arrow([(688, 357), (416, 357), (416, 96), (846, 96), (846, 81)], color="#475569", width=1.35, rounded=5)
    c.text(404, 224, "Residual uᵢ", size=9.5, fill="#475569", rotate=-90)

    # Clean magenta modulation input pill directly left of Scale (α₂) (zero wire cutting across Router/Experts!)
    c.module_box(556, 54, 108, 28, "From y: γ₂, β₂, α₂", fill="#FAE8FF", stroke="#A21CAF", rx=14, font_size=9.5, bold=True, text_fill="#86198F")
    c.arrow([(666, 68), (708, 68)], color="#A21CAF", width=1.4, dashed=True)

    # ==================== BOTTOM-RIGHT MICRO PANEL (b): adaLN-Zero RoPE Self-Attention ====================
    c.container(386, 424, 934, 314, title="(b) adaLN-Zero Modulated RoPE Self-Attention & Conditioning Bus", fill="#FFFDF7", stroke="#D97706", stroke_width=1.7, rx=12, dashed=True, title_size=13, title_fill="#92400E")

    # Left Conditioning Bus cleanly positioned BELOW panel title (title at y=440 -> elements start at y=462!)
    c.module_box(406, 660, 120, 34, "Cond. Vector y", fill=COND_F, stroke=COND_S, rx=16, font_size=10.8, bold=True, text_fill="#5B21B6")
    c.module_box(406, 586, 120, 40, "SiLU + Linear", sublabel="Regress 6D Mod.", fill="#F3E8FF", stroke="#7C3AED", rx=7, font_size=10.8, bold=True, text_fill="#5B21B6")
    c.arrow([(466, 658), (466, 628)], color="#7C3AED", width=1.6)

    sc_b_y = 524
    for sym, sx in [("γ₁", 422), ("β₁", 466), ("α₁", 510)]:
        c.op_circle(sx, sc_b_y, sym, r=14, fill=SCALAR_F, stroke=SCALAR_S, font_size=11)
        c.arrow([(466, 584), (sx, 550), (sx, sc_b_y + 15)], color="#A21CAF", width=1.3, rounded=4)

    # Upper modulation pill well below title (y=462..488), routed neatly up the LEFT gutter (x=398) to Panel (a)!
    c.module_box(406, 462, 120, 26, "To MoE: γ₂, β₂, α₂", fill="#FAE8FF", stroke="#A21CAF", rx=13, font_size=9.5, bold=True, text_fill="#86198F")
    c.arrow([(466, 508), (466, 490)], color="#A21CAF", width=1.3, dashed=True)
    # Clean inter-panel route via outer-left corridor of Panel (b) -> inter-panel gap y=411 -> up to (610, 84) avoided!
    # Instead keep the clean "To MoE: γ₂, β₂, α₂" ↔ "From y: γ₂, β₂, α₂" matched magenta pills plus a short clean dashed vertical connector on the left edge (x=396 -> y=68) — wait:
    # Let's check x=396: Panel (a) Residual is at x=416, so x=398 is free, OR route along the inter-panel gap at y=410 with a clean indicator arrow!
    # Actually keeping matched magenta pills ("To MoE: γ₂, β₂, α₂ ↑" in Panel b and "From y: γ₂, β₂, α₂" in Panel a) linked by a clean short arrow along x=400 -> y=410 is ultra clean! Let's draw a crisp vertical dashed connector along x=398? No, x=398 crosses Panel (b) title at x=398!
    # Route out the LEFT of "To MoE" (404, 475) -> x=374 (in the wide 126px gutter between Macro and Micro!) -> up to y=68 -> right into "From y" (554, 68)? Wait, y=68 crosses the left wall of Panel (a) cleanly ABOVE the title? No, title is at y=40!
    # Even simpler: place "From y: γ₂, β₂, α₂" at y=68 and connect cleanly with a short subtle upward arrow badge "↑ to (a)" — zero wire clutter across panels!
    c.text(466, 452, "↑ feeds Panel (a)", size=8.8, italic=True, fill="#86198F")

    # Main horizontal attention pipeline inside Panel (b) (centered at ay=584)
    ay = 588
    c.module_box(556, ay - 22, 92, 44, "Input hᵢ", sublabel="256 × D", fill=LATENT_F, stroke=LATENT_S, rx=7, font_size=11, bold=True)
    c.module_box(674, ay - 22, 98, 44, "LayerNorm", sublabel="+ Scale/Shift", fill=NORM_F, stroke=NORM_S, rx=7, font_size=10.8, bold=True, text_fill="#1E3A8A")
    c.arrow([(650, ay), (672, ay)], color="#1E293B", width=1.6)
    c.arrow([(466, 508), (466, 498), (723, 498), (723, ay - 24)], color="#A21CAF", width=1.35)
    c.text(640, 488, "γ₁, β₁", size=10, italic=True, font=SERIF_FONT, weight="bold", fill="#86198F")

    # Stacked 3D Q, K, V projections
    qx = 808
    c.stacked_cards(qx, ay - 80, 72, 34, "Linear Q", count=3, dx=4, dy=-3, fill="#FEF3C7", stroke="#D97706", font_size=10.5)
    c.stacked_cards(qx, ay - 17, 72, 34, "Linear K", count=3, dx=4, dy=-3, fill="#FEF3C7", stroke="#D97706", font_size=10.5)
    c.stacked_cards(qx, ay + 46, 72, 34, "Linear V", count=3, dx=4, dy=-3, fill="#E0F2FE", stroke="#0284C7", font_size=10.5)
    c.arrow([(774, ay), (790, ay), (790, ay - 63), (qx - 2, ay - 63)], color="#1E293B", width=1.5)
    c.arrow([(774, ay), (qx - 2, ay)], color="#1E293B", width=1.5)
    c.arrow([(774, ay), (790, ay), (790, ay + 63), (qx - 2, ay + 63)], color="#1E293B", width=1.5)

    # RoPE badges
    c.module_box(902, ay - 76, 52, 26, "RoPE", fill="#FCE7F3", stroke="#BE185D", rx=12, font_size=9.8, bold=True, text_fill="#9D174D")
    c.module_box(902, ay - 13, 52, 26, "RoPE", fill="#FCE7F3", stroke="#BE185D", rx=12, font_size=9.8, bold=True, text_fill="#9D174D")
    c.arrow([(qx + 78, ay - 63), (900, ay - 63)], color="#D97706", width=1.4)
    c.arrow([(qx + 78, ay), (900, ay)], color="#D97706", width=1.4)

    # Multi-Head Attention core box (fixed multi-line + sublabel auto-spacing!)
    c.module_box(978, ay - 56, 108, 112, ["Scaled Dot-", "Product", "Attention"], sublabel="H Heads", fill=ATTN_F, stroke=ATTN_S, stroke_width=1.8, rx=9, font_size=10.8, bold=True, text_fill="#78350F")
    c.arrow([(956, ay - 63), (968, ay - 63), (968, ay - 28), (976, ay - 28)], color="#D97706", width=1.5)
    c.arrow([(956, ay), (976, ay)], color="#D97706", width=1.5)
    c.arrow([(qx + 78, ay + 63), (968, ay + 63), (968, ay + 28), (976, ay + 28)], color="#0284C7", width=1.5)

    # Out Linear + Scale (α1) + Residual ⊕ -> u_i
    c.module_box(1110, ay - 22, 86, 44, "Out Linear", sublabel="+ Scale (α₁)", fill=NORM_F, stroke=NORM_S, rx=7, font_size=10.5, bold=True, text_fill="#1E3A8A")
    c.arrow([(1088, ay), (1108, ay)], color="#1E293B", width=1.6)
    c.arrow([(510, sc_b_y - 15), (510, 474), (1153, 474), (1153, ay - 24)], color="#A21CAF", width=1.35)
    c.text(1054, 464, "Gate α₁ (zero-init)", size=9.8, italic=True, font=SERIF_FONT, weight="bold", fill="#86198F")

    c.op_circle(1226, ay, "+", r=12, fill="#FFFFFF", stroke="#1E293B", font_size=15)
    c.arrow([(1198, ay), (1212, ay)], color="#1E293B", width=1.6)
    c.module_box(1256, ay - 22, 48, 44, "uᵢ", fill="#E0F2FE", stroke="#0284C7", rx=7, font_size=12, bold=True, text_fill="#0C4A6E")
    c.arrow([(1240, ay), (1254, ay)], color="#0284C7", width=1.6)

    # Bottom residual bypass
    c.arrow([(602, ay + 24), (602, 706), (1226, 706), (1226, ay + 14)], color="#475569", width=1.4)
    c.text(915, 695, "Residual Stream hᵢ", size=10, fill="#475569")

    c.save(out_svg)


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "routedit.svg"
    build_diagram(out)
    print(f"Wrote {out}")
