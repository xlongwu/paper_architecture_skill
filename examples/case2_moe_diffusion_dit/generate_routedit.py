#!/usr/bin/env python3
"""Generate publication-grade SVG for Case 2: RouteDiT.

Color strategy (DiT borderless editorial + DeepSeek-V3 / Switch Transformer academic vector):
  - Left macro column: DiT-authentic borderless flat cards (stroke='none') over pure white canvas.
  - Right micro panels: Pure white interiors inside crisp dashed academic frames; uniform charcoal/black strokes (#1F1F1F)
    on modules (no uniform Web-UI colored borders).
  - Visual hierarchy:
      * Inactive experts & routine ops recede in quiet off-white/light gray.
      * Shared experts use DeepSeek-V3 muted olive-sage; active Top-2 routed experts stand out with bold 2.3px black outlines
        and ochre gating weights.
      * Conditioning scalars (γ, β, α) use purposeful burgundy/crimson accent circles (MMDiT/Mamba-2 style).
"""

from __future__ import annotations

import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SKILL_DIR / "assets" / "components"))

from svg_primitives import SvgCanvas, SERIF_FONT


def draw_circle_vector(c: SvgCanvas, x: float, y: float, w: float, h: float = 22, count: int = 8, fill: str = "#FFFFFF", stroke: str = "#222222") -> None:
    c.raw(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4" fill="#FFFFFF" stroke="{stroke}" stroke-width="1.3"/>', layer="modules")
    r = min(6.0, (h - 8) / 2)
    cy = y + h / 2
    usable_w = w - 16
    step = usable_w / max(1, count - 1)
    for i in range(count):
        if i == count // 2:
            c.text(x + 8 + i * step, cy - 1, "···", size=11, weight="bold", fill="#444444", layer="modules")
        else:
            cx = x + 8 + i * step
            c.raw(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1.1"/>', layer="modules")


def build_diagram(out_svg: Path) -> None:
    c = SvgCanvas(1340, 760, background="#FFFFFF")

    INK = "#1E1E1E"
    MUTED = "#666666"
    CALLOUT_BLUE = "#2E6091"

    # DiT-style borderless soft flats for macro column
    DIT_GRAY = "#E8EAEE"
    DIT_BLUE = "#D2E2F7"
    DIT_AMBER = "#F8D8A0"
    DIT_GREEN = "#CDE6CF"
    DIT_MOE = "#D0E3F0"
    DIT_COND = "#EAE2F1"

    # DeepSeek-V3 / Mamba paper tones with crisp black strokes for micro panels
    DS_CREAM = "#FDF2D0"
    DS_SHARED = "#C8DFBC"
    DS_ROUTED_ACT = "#CDE0F2"
    DS_IDLE = "#F3F4F5"
    GOLD_ACCENT = "#C98A1A"
    BURGUNDY = "#9E2A4B"
    BURGUNDY_BG = "#F6DCE3"

    # ==================== LEFT MACRO COLUMN: RouteDiT Backbone (DiT Borderless Style) ====================
    mx = 168
    c.text(mx, 22, "RouteDiT Backbone", size=14, weight="bold", fill=INK)

    c.module_box(32, 676, 134, 52, "Noised Latent zₜ", sublabel="32 × 32 × 4", fill=DIT_GRAY, stroke="none", rx=7, font_size=11.5, bold=True, text_fill=INK)
    c.module_box(184, 676, 126, 52, "Timestep t + Cond c", sublabel="Sinusoid / Text Emb", fill=DIT_COND, stroke="none", rx=7, font_size=11, bold=True, text_fill=INK)

    c.module_box(32, 602, 134, 42, "Patchify + 2D Pos", sublabel="p=2 → 256 × D", fill="#F1F2F5", stroke="none", rx=6, font_size=11, text_fill=INK)
    c.module_box(184, 602, 126, 42, "Cond Embed → y", sublabel="MLP(t) ⊕ Emb(c)", fill=DIT_COND, stroke="none", rx=6, font_size=11, text_fill=INK)
    c.arrow([(99, 674), (99, 646)], color=INK, width=1.5)
    c.arrow([(247, 674), (247, 646)], color=BURGUNDY, width=1.5)

    # N x RouteDiT Block container (clean white interior, academic dashed blue border)
    c.container(36, 198, 268, 362, title="RouteDiT Block", badge="× N", fill="#FFFFFF", stroke=CALLOUT_BLUE, stroke_width=1.5, rx=10, dashed=True, title_size=12, title_fill=INK)

    c.module_box(76, 496, 184, 34, "LayerNorm + adaLN (γ₁, β₁)", fill=DIT_BLUE, stroke="none", rx=5, font_size=10.5, text_fill=INK)
    c.module_box(76, 424, 184, 44, "RoPE Multi-Head Attention", sublabel="+ Gate α₁", fill=DIT_AMBER, stroke=INK, stroke_width=1.4, rx=5, font_size=11, bold=True, text_fill=INK)
    c.op_circle(168, 396, "+", r=11, fill="#FFFFFF", stroke=INK, font_size=14)
    c.module_box(76, 338, 184, 34, "LayerNorm + adaLN (γ₂, β₂)", fill=DIT_BLUE, stroke="none", rx=5, font_size=10.5, text_fill=INK)
    c.module_box(76, 264, 184, 48, "Cond-Aware Sparse MoE", sublabel="Shared + Top-2 Routed + α₂", fill=DIT_MOE, stroke=INK, stroke_width=1.5, rx=5, font_size=11, bold=True, text_fill=INK)
    c.op_circle(168, 236, "+", r=11, fill="#FFFFFF", stroke=INK, font_size=14)

    c.arrow([(99, 600), (99, 576), (168, 576), (168, 532)], color=INK, width=1.5)
    c.arrow([(168, 494), (168, 470)], color=INK, width=1.4)
    c.arrow([(168, 422), (168, 409)], color=INK, width=1.4)
    c.arrow([(168, 383), (168, 374)], color=INK, width=1.4)
    c.arrow([(168, 336), (168, 314)], color=INK, width=1.4)
    c.arrow([(168, 262), (168, 249)], color=INK, width=1.4)

    c.arrow([(168, 542), (54, 542), (54, 396), (155, 396)], color="#444444", width=1.3)
    c.arrow([(168, 384), (54, 384), (54, 236), (155, 236)], color="#444444", width=1.3)

    c.arrow([(247, 600), (247, 574), (284, 574), (284, 288), (262, 288)], color=BURGUNDY, width=1.4, dashed=True)
    c.arrow([(284, 513), (262, 513)], color=BURGUNDY, width=1.3, dashed=True)
    c.arrow([(284, 355), (262, 355)], color=BURGUNDY, width=1.3, dashed=True)
    c.text(294, 434, "Cond. y", size=9.8, italic=True, font=SERIF_FONT, fill=BURGUNDY, rotate=-90)

    c.module_box(68, 126, 200, 42, "Final adaLN + Unpatchify", sublabel="Linear → 32 × 32 × 4", fill=DIT_GREEN, stroke="none", rx=6, font_size=11, bold=True, text_fill=INK)
    c.module_box(84, 52, 168, 46, "Predicted Velocity v_θ", sublabel="32 × 32 × 4", fill=DIT_GRAY, stroke="none", rx=7, font_size=11.5, bold=True, text_fill=INK)
    c.arrow([(168, 223), (168, 170)], color=INK, width=1.6)
    c.arrow([(168, 124), (168, 100)], color=INK, width=1.6)

    # ==================== DASHED ZOOM CALLOUTS (DeepSeek-V3 style) ====================
    c.zoom_callout(((260, 266), (260, 310)), ((386, 26), (386, 396)), color=CALLOUT_BLUE, width=1.4)
    c.zoom_callout(((260, 426), (260, 466)), ((386, 424), (386, 736)), color="#555555", width=1.4)

    # ==================== TOP-RIGHT MICRO PANEL (a): Condition-Aware Sparse MoE (DeepSeek-V3 Style) ====================
    c.container(386, 24, 934, 376, title="(a) Condition-Aware Sparse MoE FFN (Shared + Top-2 Routed)", fill="#FFFFFF", stroke=CALLOUT_BLUE, stroke_width=1.5, rx=10, dashed=True, title_size=13, title_fill=INK)

    # Clean inline legend top-right
    c.raw(f'<rect x="1142" y="38" width="15" height="11" rx="2.5" fill="{DS_SHARED}" stroke="{INK}" stroke-width="1.2"/>', layer="modules")
    c.text(1163, 43.5, "Shared Expert (Active)", size=9.6, anchor="start", fill=INK)
    c.raw(f'<rect x="1142" y="55" width="15" height="11" rx="2.5" fill="{DS_ROUTED_ACT}" stroke="#111111" stroke-width="2.2"/>', layer="modules")
    c.text(1163, 60.5, "Routed Expert (Top-2)", size=9.6, anchor="start", fill=INK)
    c.raw(f'<rect x="1142" y="72" width="15" height="11" rx="2.5" fill="{DS_IDLE}" stroke="#B0B6BE" stroke-width="1.0"/>', layer="modules")
    c.text(1163, 77.5, "Inactive Expert", size=9.6, anchor="start", fill=MUTED)

    # Input token hidden state u_i (DeepSeek-V3 white circles + black strokes)
    draw_circle_vector(c, 690, 346, 184, 22, count=9, fill="#FFFFFF", stroke=INK)
    c.text(782, 383, "Input Hidden Token uᵢ", size=10.5, italic=True, font=SERIF_FONT, weight="bold", fill=INK)

    # Condition vector y pill
    c.module_box(912, 343, 114, 28, "Cond. Vector y", fill=BURGUNDY_BG, stroke=INK, stroke_width=1.2, rx=14, font_size=10.4, bold=True, text_fill=BURGUNDY)

    # Router (warm cream + black stroke) + Ochre Top-2 histogram
    c.module_box(764, 276, 146, 36, "Cond-Aware Router", sublabel="Softmax(W_r [uᵢ; y])", fill=DS_CREAM, stroke=INK, stroke_width=1.3, rx=5, font_size=10.4, bold=True, text_fill=INK)
    c.arrow([(782, 344), (782, 326), (818, 326), (818, 314)], color=INK, width=1.4)
    c.arrow([(969, 341), (969, 326), (866, 326), (866, 314)], color=BURGUNDY, width=1.4)

    c.router_barchart(936, 274, 110, 34, probs=[0.04, 0.58, 0.03, 0.05, 0.02, 0.31, 0.04, 0.03], active_indices=(1, 5), active_color=GOLD_ACCENT, inactive_color="#D4D8DE")
    c.text(1058, 286, "Top-2 Gating", size=9.6, weight="bold", anchor="start", fill=INK)
    c.text(1058, 302, "g₁=0.58 (E₂), g₂=0.31 (E₆)", size=9.2, italic=True, font=SERIF_FONT, anchor="start", fill=MUTED)
    c.arrow([(912, 294), (933, 294)], color=INK, width=1.3)

    # Expert Row: Shared (muted olive-sage, black stroke) vs Routed (Active bold black outline vs Idle soft gray)
    shared_xs = [456, 532]
    for idx, sx in enumerate(shared_xs):
        c.module_box(sx, 198, 62, 36, f"S{idx+1}", sublabel="Shared", fill=DS_SHARED, stroke=INK, stroke_width=1.35, rx=5, font_size=11, bold=True, text_fill=INK)
        c.curved_arrow((720, 344), (610, 322), (sx + 31, 280), (sx + 31, 236), color=INK, width=1.35)

    routed_xs = [632 + i * 78 for i in range(8)]
    active_set = {1, 5}
    for i, rx in enumerate(routed_xs):
        is_act = i in active_set
        c.module_box(
            rx, 198, 64, 36,
            f"E{i+1}",
            sublabel="Active" if is_act else "Idle",
            fill=DS_ROUTED_ACT if is_act else DS_IDLE,
            stroke="#111111" if is_act else "#B8BEC6",
            stroke_width=2.3 if is_act else 1.0,
            rx=5, font_size=11, bold=is_act,
            text_fill=INK if is_act else "#888E96",
        )
        if is_act:
            c.curved_arrow((822, 274), (822, 252), (rx + 32, 252), (rx + 32, 236), color=INK, width=1.6)

    # Gating multipliers ⊗ above active E2 and E6
    e2_cx = routed_xs[1] + 32
    e6_cx = routed_xs[5] + 32
    c.op_circle(e2_cx, 158, "×", r=11, fill="#FFFFFF", stroke=INK, font_size=14)
    c.op_circle(e6_cx, 158, "×", r=11, fill="#FFFFFF", stroke=INK, font_size=14)
    c.arrow([(e2_cx, 196), (e2_cx, 171)], color=INK, width=1.6)
    c.arrow([(e6_cx, 196), (e6_cx, 171)], color=INK, width=1.6)

    # Dashed ochre gating weight arcs (DeepSeek-V3 signature)
    c.arrow([(956, 272), (956, 250), (858, 250), (858, 158), (e2_cx + 13, 158)], color=GOLD_ACCENT, width=1.5, dashed=True, rounded=6)
    c.text(802, 148, "g₁", size=10, italic=True, font=SERIF_FONT, weight="bold", fill=GOLD_ACCENT)
    c.arrow([(1012, 272), (1012, 248), (1016, 248), (1016, 158), (e6_cx - 13, 158)], color=GOLD_ACCENT, width=1.5, dashed=True, rounded=5)
    c.text(1028, 148, "g₂", size=10, italic=True, font=SERIF_FONT, weight="bold", fill=GOLD_ACCENT)

    # Aggregation + Scale (α2) + Output h'_i
    sum_x, sum_y = 756, 114
    c.op_circle(sum_x, sum_y, "+", r=12, fill="#FFFFFF", stroke=INK, font_size=16)
    for sx in shared_xs:
        c.arrow([(sx + 31, 196), (sx + 31, sum_y), (sum_x - 14, sum_y)], color="#2F5E39", width=1.4)
    c.arrow([(e2_cx, 145), (e2_cx, sum_y), (sum_x - 14, sum_y)], color=INK, width=1.6)
    c.arrow([(e6_cx, 145), (e6_cx, sum_y), (sum_x + 14, sum_y)], color=INK, width=1.6)

    c.module_box(710, 52, 92, 32, "Scale (α₂)", fill="#F2F4F7", stroke=INK, stroke_width=1.3, rx=5, font_size=10.8, bold=True, text_fill=INK)
    c.arrow([(sum_x, sum_y - 13), (sum_x, 86)], color=INK, width=1.6)
    c.op_circle(846, 68, "+", r=11, fill="#FFFFFF", stroke=INK, font_size=15)
    c.arrow([(804, 68), (833, 68)], color=INK, width=1.6)

    draw_circle_vector(c, 886, 57, 138, 22, count=7, fill="#FFFFFF", stroke=INK)
    c.arrow([(859, 68), (884, 68)], color=INK, width=1.6)
    c.text(1032, 68, "Output h'ᵢ", size=11, italic=True, font=SERIF_FONT, weight="bold", anchor="start", fill=INK)

    # Clean single residual path
    c.arrow([(688, 357), (416, 357), (416, 96), (846, 96), (846, 81)], color="#555555", width=1.3, rounded=5)
    c.text(404, 224, "Residual uᵢ", size=9.5, fill=MUTED, rotate=-90)

    c.module_box(556, 54, 108, 28, "From y: γ₂, β₂, α₂", fill=BURGUNDY_BG, stroke=BURGUNDY, stroke_width=1.2, rx=14, font_size=9.5, bold=True, text_fill=BURGUNDY)
    c.arrow([(666, 68), (708, 68)], color=BURGUNDY, width=1.4, dashed=True)

    # ==================== BOTTOM-RIGHT MICRO PANEL (b): adaLN-Zero RoPE Self-Attention ====================
    c.container(386, 424, 934, 314, title="(b) adaLN-Zero Modulated RoPE Self-Attention & Conditioning Bus", fill="#FFFFFF", stroke="#555555", stroke_width=1.5, rx=10, dashed=True, title_size=13, title_fill=INK)

    # Left Conditioning Bus (neutral boxes + purposeful burgundy focal scalar circles!)
    c.module_box(406, 660, 120, 34, "Cond. Vector y", fill=BURGUNDY_BG, stroke=INK, stroke_width=1.2, rx=16, font_size=10.8, bold=True, text_fill=BURGUNDY)
    c.module_box(406, 586, 120, 40, "SiLU + Linear", sublabel="Regress 6D Mod.", fill="#F4F5F6", stroke=INK, stroke_width=1.25, rx=5, font_size=10.8, bold=True, text_fill=INK)
    c.arrow([(466, 658), (466, 628)], color=BURGUNDY, width=1.5)

    sc_b_y = 524
    for sym, sx in [("γ₁", 422), ("β₁", 466), ("α₁", 510)]:
        c.op_circle(sx, sc_b_y, sym, r=14, fill=BURGUNDY_BG, stroke=BURGUNDY, font_size=11)
        c.arrow([(466, 584), (sx, 550), (sx, sc_b_y + 15)], color=BURGUNDY, width=1.3, rounded=4)

    c.module_box(406, 462, 120, 26, "To MoE: γ₂, β₂, α₂", fill=BURGUNDY_BG, stroke=BURGUNDY, stroke_width=1.2, rx=13, font_size=9.5, bold=True, text_fill=BURGUNDY)
    c.arrow([(466, 508), (466, 490)], color=BURGUNDY, width=1.3, dashed=True)
    c.text(466, 452, "↑ feeds Panel (a)", size=8.8, italic=True, fill=BURGUNDY)

    # Main horizontal attention pipeline (routine layers calm neutral, focal Attention warm sand + black stroke!)
    ay = 588
    c.module_box(556, ay - 22, 92, 44, "Input hᵢ", sublabel="256 × D", fill="#F4F5F6", stroke=INK, stroke_width=1.25, rx=5, font_size=11, bold=True, text_fill=INK)
    c.module_box(674, ay - 22, 98, 44, "LayerNorm", sublabel="+ Scale/Shift", fill=DIT_BLUE, stroke=INK, stroke_width=1.25, rx=5, font_size=10.8, bold=True, text_fill=INK)
    c.arrow([(650, ay), (672, ay)], color=INK, width=1.5)
    c.arrow([(466, 508), (466, 498), (723, 498), (723, ay - 24)], color=BURGUNDY, width=1.35)
    c.text(640, 488, "γ₁, β₁", size=10, italic=True, font=SERIF_FONT, weight="bold", fill=BURGUNDY)

    qx = 808
    c.stacked_cards(qx, ay - 80, 72, 34, "Linear Q", count=3, dx=4, dy=-3, fill="#FFFFFF", stroke=INK, font_size=10.5)
    c.stacked_cards(qx, ay - 17, 72, 34, "Linear K", count=3, dx=4, dy=-3, fill="#FFFFFF", stroke=INK, font_size=10.5)
    c.stacked_cards(qx, ay + 46, 72, 34, "Linear V", count=3, dx=4, dy=-3, fill="#FFFFFF", stroke=INK, font_size=10.5)
    c.arrow([(774, ay), (790, ay), (790, ay - 63), (qx - 2, ay - 63)], color=INK, width=1.4)
    c.arrow([(774, ay), (qx - 2, ay)], color=INK, width=1.4)
    c.arrow([(774, ay), (790, ay), (790, ay + 63), (qx - 2, ay + 63)], color=INK, width=1.4)

    # Compact high-contrast RoPE pills
    c.module_box(902, ay - 76, 52, 26, "RoPE", fill="#FDF2D0", stroke=INK, stroke_width=1.2, rx=12, font_size=9.8, bold=True, text_fill=INK)
    c.module_box(902, ay - 13, 52, 26, "RoPE", fill="#FDF2D0", stroke=INK, stroke_width=1.2, rx=12, font_size=9.8, bold=True, text_fill=INK)
    c.arrow([(qx + 78, ay - 63), (900, ay - 63)], color=INK, width=1.35)
    c.arrow([(qx + 78, ay), (900, ay)], color=INK, width=1.35)

    c.module_box(978, ay - 56, 108, 112, ["Scaled Dot-", "Product", "Attention"], sublabel="H Heads", fill=DIT_AMBER, stroke=INK, stroke_width=1.6, rx=7, font_size=10.8, bold=True, text_fill=INK)
    c.arrow([(956, ay - 63), (968, ay - 63), (968, ay - 28), (976, ay - 28)], color=INK, width=1.4)
    c.arrow([(956, ay), (976, ay)], color=INK, width=1.4)
    c.arrow([(qx + 78, ay + 63), (968, ay + 63), (968, ay + 28), (976, ay + 28)], color=INK, width=1.4)

    c.module_box(1110, ay - 22, 86, 44, "Out Linear", sublabel="+ Scale (α₁)", fill="#F4F5F6", stroke=INK, stroke_width=1.25, rx=5, font_size=10.5, bold=True, text_fill=INK)
    c.arrow([(1088, ay), (1108, ay)], color=INK, width=1.5)
    c.arrow([(510, sc_b_y - 15), (510, 474), (1153, 474), (1153, ay - 24)], color=BURGUNDY, width=1.35)
    c.text(1054, 464, "Gate α₁ (zero-init)", size=9.8, italic=True, font=SERIF_FONT, weight="bold", fill=BURGUNDY)

    c.op_circle(1226, ay, "+", r=12, fill="#FFFFFF", stroke=INK, font_size=15)
    c.arrow([(1198, ay), (1212, ay)], color=INK, width=1.5)
    c.module_box(1256, ay - 22, 48, 44, "uᵢ", fill=DS_ROUTED_ACT, stroke=INK, stroke_width=1.35, rx=5, font_size=12, bold=True, text_fill=INK)
    c.arrow([(1240, ay), (1254, ay)], color=INK, width=1.5)

    c.arrow([(602, ay + 24), (602, 706), (1226, 706), (1226, ay + 14)], color="#555555", width=1.35)
    c.text(915, 695, "Residual Stream hᵢ", size=10, fill=MUTED)

    c.save(out_svg)


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "routedit.svg"
    build_diagram(out)
    print(f"Wrote {out}")
