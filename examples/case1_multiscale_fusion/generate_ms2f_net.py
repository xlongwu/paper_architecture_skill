#!/usr/bin/env python3
"""Generate publication-grade SVG for Case 1: MS2F-Net.

Color strategy (U-Net + Swin + ControlNet academic restraint):
  - Clean white canvas with thin neutral dashed stage boundaries (no tinted backdrop boxes).
  - Uniform dark charcoal strokes (#222222) on bars and modules instead of same-hue Web-UI borders.
  - Muted paper-tone feature maps (warm parchment spatial, muted sage-teal frequency, classic U-Net steel-blue decoder)
    so the core innovation (CSGF deep navy accent + ochre gating weights) immediately owns visual focus.
"""

from __future__ import annotations

import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SKILL_DIR / "assets" / "components"))

from svg_primitives import SvgCanvas, SERIF_FONT


def build_diagram(out_svg: Path) -> None:
    c = SvgCanvas(1360, 620, background="#FFFFFF")

    INK = "#1F1F1F"
    MUTED_INK = "#555555"
    SP_FILL = "#E9DFC8"       # Calm warm parchment (Spatial)
    FR_FILL = "#D1E2DF"       # Calm muted sage-teal (Frequency)
    DEC_FILL = "#C5D9EC"      # Classic U-Net muted steel-blue (Decoder)
    SKIP_FILL = "#E6ECF5"     # Soft cool tint for concatenated skip slice
    CSGF_BG = "#2B4C7E"       # Focal deep academic navy for core innovation
    GATE_ACCENT = "#C86D1F"   # Purposeful warm ochre accent for gating weights
    WIRE_SP = "#7A4A1C"
    WIRE_FR = "#1E5F5C"
    WIRE_UP = "#2C6B3F"
    WIRE_SKIP = "#2B4C7E"

    # ---------- Panel Dividers & Titles ----------
    c.text(468, 22, "(a) Dual-Branch Multi-Scale Spectral–Spatial Architecture (MS²F-Net)", size=14, weight="bold", fill=INK)
    c.raw('<line x1="948" y1="14" x2="948" y2="604" stroke="#666666" stroke-width="1.3" stroke-dasharray="6,5"/>', layer="containers")
    c.text(1154, 22, "(b) Cross-Scale Gated Fusion (CSGF)", size=14, weight="bold", fill=CSGF_BG)

    # ---------- Input Image Grid Icon ----------
    ix, iy, iw, ih = 20, 250, 64, 64
    c.raw(f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" rx="3" fill="#F5F5F5" stroke="{INK}" stroke-width="1.4"/>', layer="modules")
    # Muted natural earth-observation / biomedical patch palette
    patch_colors = [
        ["#8FAFD1", "#6D93BD", "#79AE96", "#D9B97E"],
        ["#6D93BD", "#527AA8", "#5E997F", "#C89F5D"],
        ["#A8C8B8", "#79AE96", "#4B826A", "#E2CCA0"],
        ["#C9CFD6", "#9EA8B3", "#5E997F", "#8FAFD1"],
    ]
    pw = iw / 4.0
    for r in range(4):
        for col in range(4):
            c.raw(
                f'<rect x="{ix + col*pw + 0.8:.1f}" y="{iy + r*pw + 0.8:.1f}" width="{pw-1.6:.1f}" height="{pw-1.6:.1f}" '
                f'fill="{patch_colors[r][col]}"/>',
                layer="modules",
            )
    c.text(ix + iw / 2, iy + ih + 16, "Input Image", size=11, weight="bold", fill=INK)
    c.text(ix + iw / 2, iy + ih + 31, "H × W × 3", size=10, italic=True, font=SERIF_FONT, fill=MUTED_INK)

    # ---------- Dual Parallel Multi-Scale Encoders (Clean White Unboxed Interiors) ----------
    c.container(114, 80, 408, 152, title="Spatial Conv Branch (DW-Separable)", fill="none", stroke="#777777", stroke_width=1.2, rx=8, dashed=True, title_size=11, title_fill=INK)
    c.container(114, 346, 408, 152, title="Frequency Spectral Branch (FFT / Wavelet Mix)", fill="none", stroke="#777777", stroke_width=1.2, rx=8, dashed=True, title_size=11, title_fill=INK)

    stage_xs = [158, 258, 358, 458]
    shape_labels = ["H/4×W/4×C", "H/8×W/8×2C", "H/16×W/16×4C", "H/32×W/32×8C"]
    bar_heights = [92, 74, 56, 40]
    bar_widths = [20, 26, 34, 42]
    ch_labels = ["C", "2C", "4C", "8C"]
    sup_nums = ["¹", "²", "³", "⁴"]

    for i, (sx, shp, bh, bw, chl, sup) in enumerate(zip(stage_xs, shape_labels, bar_heights, bar_widths, ch_labels, sup_nums)):
        c.text(sx, 54, f"Stage {i+1}", size=10.5, weight="bold", fill=INK)
        c.text(sx, 68, shp, size=9.8, italic=True, font=SERIF_FONT, fill=MUTED_INK)

        # Spatial bar — crisp charcoal stroke
        sy = 166 - bh / 2
        c.raw(
            f'<rect x="{sx - bw/2:.1f}" y="{sy:.1f}" width="{bw}" height="{bh}" rx="2.5" '
            f'fill="{SP_FILL}" stroke="{INK}" stroke-width="1.3"/>',
            layer="modules",
        )
        c.text(sx, 166, chl, size=9.8, weight="bold", fill=INK)
        c.text(sx, sy - 9, f"Fsp{sup}", size=9.5, italic=True, font=SERIF_FONT, fill=MUTED_INK)

        # Frequency bar — crisp charcoal stroke + subtle spectral diagonal cue
        fy = 428 - bh / 2
        c.raw(
            f'<rect x="{sx - bw/2:.1f}" y="{fy:.1f}" width="{bw}" height="{bh}" rx="2.5" '
            f'fill="{FR_FILL}" stroke="{INK}" stroke-width="1.3"/>',
            layer="modules",
        )
        c.raw(
            f'<line x1="{sx - bw/2 + 3:.1f}" y1="{fy + bh - 4:.1f}" x2="{sx + bw/2 - 3:.1f}" y2="{fy + 4:.1f}" '
            f'stroke="{WIRE_FR}" stroke-width="0.9" opacity="0.4"/>',
            layer="modules",
        )
        c.text(sx, 428, chl, size=9.8, weight="bold", fill=INK)
        c.text(sx, fy + bh + 10, f"Ffr{sup}", size=9.5, italic=True, font=SERIF_FONT, fill=MUTED_INK)

        if i < 3:
            nx = stage_xs[i + 1]
            nbw = bar_widths[i + 1]
            c.arrow([(sx + bw / 2 + 2, 166), (nx - nbw / 2 - 2, 166)], color=WIRE_SP, width=1.6)
            c.arrow([(sx + bw / 2 + 2, 428), (nx - nbw / 2 - 2, 428)], color=WIRE_FR, width=1.6)
            c.text((sx + bw / 2 + nx - nbw / 2) / 2, 155, "↓2×", size=9.2, weight="bold", fill=WIRE_SP)
            c.text((sx + bw / 2 + nx - nbw / 2) / 2, 417, "↓2×", size=9.2, weight="bold", fill=WIRE_FR)

        # Focal Innovation: CSGF bridge pill (high-contrast deep navy with white text!)
        cw, ch = 64, 28
        c.module_box(
            sx - cw / 2, 274, cw, ch,
            f"CSGF {i+1}",
            fill=CSGF_BG, stroke=INK, stroke_width=1.2 if i != 1 else 2.0,
            rx=14, font_size=10.5, text_fill="#FFFFFF", bold=True,
        )
        c.arrow([(sx, sy + bh + 2), (sx, 272)], color=WIRE_SP, width=1.4)
        c.arrow([(sx, fy - 2), (sx, 304)], color=WIRE_FR, width=1.4)

    # Split arrows from Input Image
    c.arrow([(ix + iw + 2, 268), (104, 268), (104, 166), (stage_xs[0] - bar_widths[0] / 2 - 3, 166)], color=WIRE_SP, width=1.6)
    c.arrow([(ix + iw + 2, 296), (104, 296), (104, 428), (stage_xs[0] - bar_widths[0] / 2 - 3, 428)], color=WIRE_FR, width=1.6)
    c.text(92, 214, "Stem", size=9.5, weight="bold", fill=MUTED_INK, rotate=-90)

    # ---------- Multi-Scale Pyramid Decoder (Clean White Interior) ----------
    c.container(554, 164, 298, 250, title="Multi-Scale Pyramid Decoder", fill="none", stroke="#555555", stroke_width=1.3, rx=8, dashed=True, title_size=11.5, title_fill=INK)
    c.module_box(588, 192, 230, 24, "Stage Refinement: 2× Up + Concat + 3×3 Conv", fill="#F4F5F6", stroke="#999999", stroke_width=1.0, rx=11, font_size=9.4, text_fill="#333333")

    dec_xs = [590, 666, 742, 816]
    dec_hs = [40, 56, 74, 92]
    dec_ws = [38, 30, 24, 18]

    c.arrow([(stage_xs[3] + 33, 288), (dec_xs[0] - dec_ws[0] / 2 - 3, 288)], color=WIRE_SKIP, width=1.7)
    c.text(522, 275, "Ffuse⁴", size=9.8, italic=True, font=SERIF_FONT, fill=CSGF_BG)

    for idx, (dx, dh, dw) in enumerate(zip(dec_xs, dec_hs, dec_ws)):
        scale_num = 4 - idx
        top_y = 288 - dh / 2
        if idx == 0:
            c.raw(
                f'<rect x="{dx - dw/2:.1f}" y="{top_y:.1f}" width="{dw}" height="{dh}" rx="2.5" '
                f'fill="{DEC_FILL}" stroke="{INK}" stroke-width="1.4"/>',
                layer="modules",
            )
            c.text(dx, 288, "8C", size=10, weight="bold", fill=INK)
            c.text(dx, top_y - 12, "Bottleneck", size=9.5, weight="bold", fill=INK)
        else:
            skip_w = 10
            up_w = dw
            total_w = skip_w + up_w
            lx = dx - total_w / 2
            c.raw(
                f'<rect x="{lx:.1f}" y="{top_y:.1f}" width="{skip_w}" height="{dh}" rx="1.5" '
                f'fill="#FFFFFF" stroke="{CSGF_BG}" stroke-width="1.3" stroke-dasharray="3,2"/>',
                layer="modules",
            )
            c.raw(
                f'<rect x="{lx + skip_w:.1f}" y="{top_y:.1f}" width="{up_w}" height="{dh}" rx="1.5" '
                f'fill="{DEC_FILL}" stroke="{INK}" stroke-width="1.35"/>',
                layer="modules",
            )
            c.text(lx + skip_w + up_w / 2, 288, f"{2**(scale_num-1)}C" if scale_num > 1 else "C", size=9.5, weight="bold", fill=INK)
            c.text(dx, top_y - 11, f"H/{2**(scale_num+1)}", size=9.5, italic=True, font=SERIF_FONT, fill=MUTED_INK)

        if idx < 3:
            right_edge = (dx + dw / 2) if idx == 0 else (dx + (10 + dw) / 2)
            next_left = dec_xs[idx + 1] - (10 + dec_ws[idx + 1]) / 2
            c.arrow([(right_edge + 2, 288), (next_left - 2, 288)], color=WIRE_UP, width=1.8)
            c.text((right_edge + next_left) / 2, 275, "↑2×", size=9.5, weight="bold", fill=WIRE_UP)

    skip_lanes = [
        (2, 314, dec_xs[1] - (10 + dec_ws[1]) / 2 + 5, 288 + dec_hs[1] / 2 + 2),
        (1, 326, dec_xs[2] - (10 + dec_ws[2]) / 2 + 5, 288 + dec_hs[2] / 2 + 2),
        (0, 338, dec_xs[3] - (10 + dec_ws[3]) / 2 + 5, 288 + dec_hs[3] / 2 + 2),
    ]
    for si, lane_y, dst_x, dst_y in skip_lanes:
        src_x = stage_xs[si] + 32
        c.arrow(
            [(src_x, 294), (src_x + 12, 294), (src_x + 12, lane_y), (dst_x, lane_y), (dst_x, dst_y)],
            color=WIRE_SKIP, width=1.4, dashed=True, rounded=5,
        )
    c.text(702, 386, "Multi-Scale Fused Skip Concatenations (s = 1, 2, 3)", size=9.8, italic=True, fill=CSGF_BG)

    # Output Head & Segmentation Map
    ox, oy, ow, oh = 868, 255, 64, 66
    c.arrow([(dec_xs[3] + (10 + dec_ws[3]) / 2 + 2, 288), (ox - 2, 288)], color=INK, width=1.7)
    c.raw(f'<rect x="{ox}" y="{oy}" width="{ow}" height="{oh}" rx="3" fill="#F5F5F5" stroke="{INK}" stroke-width="1.4"/>', layer="modules")
    c.raw(f'<path d="M {ox+2},{oy+2} L {ox+36},{oy+2} L {ox+26},{oy+40} L {ox+2},{oy+34} Z" fill="#6D93BD"/>', layer="modules")
    c.raw(f'<path d="M {ox+36},{oy+2} L {ox+ow-2},{oy+2} L {ox+ow-2},{oy+44} L {ox+26},{oy+40} Z" fill="#6AA58B"/>', layer="modules")
    c.raw(f'<path d="M {ox+2},{oy+34} L {ox+26},{oy+40} L {ox+ow-2},{oy+44} L {ox+ow-2},{oy+oh-2} L {ox+2},{oy+oh-2} Z" fill="#D9B26F"/>', layer="modules")
    c.text(ox + ow / 2, oy - 14, "1×1 + Up", size=9.5, weight="bold", fill=INK)
    c.text(ox + ow / 2, oy + oh + 16, "Seg. Map", size=11, weight="bold", fill=INK)
    c.text(ox + ow / 2, oy + oh + 31, "H × W × K", size=10, italic=True, font=SERIF_FONT, fill=MUTED_INK)

    # ---------- Minimal Academic Bottom Legend ----------
    c.container(22, 526, 910, 70, fill="#FAFAFA", stroke="#CCCCCC", stroke_width=1.0, rx=6, dashed=False)
    leg_y1, leg_y2 = 547, 574
    c.arrow([(44, leg_y1), (78, leg_y1)], color=WIRE_SP, width=1.8)
    c.text(86, leg_y1, "Spatial DW-Conv + ↓2×", size=10.2, anchor="start", fill=INK)
    c.arrow([(240, leg_y1), (274, leg_y1)], color=WIRE_FR, width=1.8)
    c.text(282, leg_y1, "Spectral FFT-Mix + ↓2×", size=10.2, anchor="start", fill=INK)
    c.arrow([(442, leg_y1), (476, leg_y1)], color=WIRE_UP, width=1.8)
    c.text(484, leg_y1, "Up-Conv 2× + 3×3 Refine", size=10.2, anchor="start", fill=INK)
    c.arrow([(658, leg_y1), (692, leg_y1)], color=WIRE_SKIP, width=1.5, dashed=True)
    c.text(700, leg_y1, "Fused Skip Connection", size=10.2, anchor="start", fill=INK)

    c.raw(f'<rect x="48" y="{leg_y2-7}" width="22" height="14" rx="2" fill="{SP_FILL}" stroke="{INK}" stroke-width="1.2"/>', layer="modules")
    c.text(80, leg_y2, "Spatial Feature Map", size=10.2, anchor="start", fill=INK)
    c.raw(f'<rect x="244" y="{leg_y2-7}" width="22" height="14" rx="2" fill="{FR_FILL}" stroke="{INK}" stroke-width="1.2"/>', layer="modules")
    c.text(276, leg_y2, "Frequency Feature Map", size=10.2, anchor="start", fill=INK)
    c.raw(f'<rect x="446" y="{leg_y2-7}" width="10" height="14" rx="1.5" fill="#FFFFFF" stroke="{CSGF_BG}" stroke-width="1.2" stroke-dasharray="2,1.5"/>', layer="modules")
    c.raw(f'<rect x="456" y="{leg_y2-7}" width="14" height="14" rx="1.5" fill="{DEC_FILL}" stroke="{INK}" stroke-width="1.2"/>', layer="modules")
    c.text(480, leg_y2, "Skip Concatenated Decoder Tensor", size=10.2, anchor="start", fill=INK)
    c.raw(f'<rect x="676" y="{leg_y2-7}" width="28" height="14" rx="7" fill="{CSGF_BG}" stroke="{INK}" stroke-width="1.2"/>', layer="modules")
    c.text(712, leg_y2, "CSGF Bridge (Core Innovation →)", size=10.2, anchor="start", fill=CSGF_BG, weight="bold")

    # ---------- Panel (b): Zoomed CSGF (Clean White Frame, Neutral Routine Ops, Focal Gate Accents) ----------
    c.container(968, 48, 372, 548, fill="#FFFFFF", stroke=CSGF_BG, stroke_width=1.5, rx=10, dashed=True)
    cx = 1154
    lx_sp, rx_fr = 1044, 1264

    c.module_box(lx_sp - 56, 536, 112, 34, "Spatial Fspˢ", fill=SP_FILL, stroke=INK, stroke_width=1.3, font_size=11, bold=True, text_fill=INK)
    c.module_box(rx_fr - 56, 536, 112, 34, "Freq. Ffrˢ", fill=FR_FILL, stroke=INK, stroke_width=1.3, font_size=11, bold=True, text_fill=INK)

    # Routine ops stay clean white/neutral with black stroke so the focal gate generator stands out!
    c.module_box(cx - 64, 468, 128, 30, "Channel Concat", fill="#FFFFFF", stroke=INK, stroke_width=1.3, font_size=11, bold=False, text_fill=INK)
    c.arrow([(lx_sp + 22, 534), (lx_sp + 22, 514), (cx - 28, 514), (cx - 28, 500)], color=WIRE_SP, width=1.5)
    c.arrow([(rx_fr - 22, 534), (rx_fr - 22, 514), (cx + 28, 514), (cx + 28, 500)], color=WIRE_FR, width=1.5)

    c.module_box(cx - 76, 408, 152, 30, "Global Avg. Pool (GAP)", fill="#F4F5F6", stroke=INK, stroke_width=1.3, font_size=10.8, text_fill=INK)
    c.arrow([(cx, 466), (cx, 440)], color=INK, width=1.5)

    # Focal gating unit: deep academic navy + white text
    c.module_box(cx - 86, 344, 172, 34, "1×1 Conv + Sigmoid (σ)", fill=CSGF_BG, stroke=INK, stroke_width=1.4, font_size=11, bold=True, text_fill="#FFFFFF")
    c.arrow([(cx, 406), (cx, 380)], color=INK, width=1.5)

    # High-contrast focal gating circles ⊗
    c.op_circle(lx_sp, 286, "×", r=13, fill="#FDF3E7", stroke=GATE_ACCENT, font_size=15)
    c.op_circle(rx_fr, 286, "×", r=13, fill="#FDF3E7", stroke=GATE_ACCENT, font_size=15)

    c.arrow([(cx - 42, 342), (cx - 42, 316), (lx_sp + 20, 316), (lx_sp + 11, 297)], color=GATE_ACCENT, width=1.6)
    c.text(cx - 74, 305, "w_sp", size=10.5, italic=True, font=SERIF_FONT, weight="bold", fill=GATE_ACCENT)
    c.arrow([(cx + 42, 342), (cx + 42, 316), (rx_fr - 20, 316), (rx_fr - 11, 297)], color=GATE_ACCENT, width=1.6)
    c.text(cx + 74, 305, "w_fr", size=10.5, italic=True, font=SERIF_FONT, weight="bold", fill=GATE_ACCENT)

    c.arrow([(lx_sp - 26, 534), (lx_sp - 26, 330), (lx_sp, 330), (lx_sp, 301)], color=WIRE_SP, width=1.6)
    c.arrow([(rx_fr + 26, 534), (rx_fr + 26, 330), (rx_fr, 330), (rx_fr, 301)], color=WIRE_FR, width=1.6)

    c.op_circle(cx, 232, "+", r=13, fill="#FFFFFF", stroke=INK, font_size=16)
    c.arrow([(lx_sp, 271), (lx_sp, 232), (cx - 15, 232)], color=WIRE_SP, width=1.6)
    c.arrow([(rx_fr, 271), (rx_fr, 232), (cx + 15, 232)], color=WIRE_FR, width=1.6)

    # Routine refinement stays calm neutral gray
    c.module_box(cx - 98, 154, 196, 36, "3×3 Conv + Norm + GELU", fill="#F4F5F6", stroke=INK, stroke_width=1.3, font_size=11, bold=False, text_fill=INK)
    c.arrow([(cx, 217), (cx, 192)], color=INK, width=1.6)

    c.op_circle(cx, 110, "+", r=12, fill="#FFFFFF", stroke=INK, font_size=15)
    c.arrow([(cx, 152), (cx, 124)], color=INK, width=1.6)
    c.arrow([(cx, 206), (cx - 122, 206), (cx - 122, 110), (cx - 14, 110)], color="#555555", width=1.35)
    c.text(cx - 134, 158, "Residual", size=9.5, fill=MUTED_INK, rotate=-90)

    c.module_box(cx - 84, 58, 168, 30, "Fused Skip  Ffuseˢ", fill=SKIP_FILL, stroke=CSGF_BG, stroke_width=1.8, font_size=11.5, bold=True, text_fill=CSGF_BG)
    c.arrow([(cx, 96), (cx, 90)], color=CSGF_BG, width=1.6)

    c.save(out_svg)


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "ms2f_net.svg"
    build_diagram(out)
    print(f"Wrote {out}")
