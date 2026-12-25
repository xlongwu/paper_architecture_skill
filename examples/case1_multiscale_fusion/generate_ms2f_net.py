#!/usr/bin/env python3
"""Generate publication-grade SVG for Case 1: MS2F-Net (Dual-Branch Multi-Scale Fusion Network)."""

from __future__ import annotations

import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SKILL_DIR / "assets" / "components"))

from svg_primitives import SvgCanvas, SERIF_FONT


def build_diagram(out_svg: Path) -> None:
    c = SvgCanvas(1360, 620, background="#FFFFFF")

    SP_FILL, SP_STROKE = "#FEF3C7", "#B45309"
    FR_FILL, FR_STROKE = "#CCFBF1", "#0F766E"
    FUSE_FILL, FUSE_STROKE = "#E0E7FF", "#4338CA"
    DEC_FILL, DEC_STROKE = "#DBEAFE", "#1D4ED8"

    # ---------- Panel Dividers & Titles ----------
    c.text(468, 22, "(a) Dual-Branch Multi-Scale Spectral–Spatial Architecture (MS²F-Net)", size=14, weight="bold", fill="#0F172A")
    c.raw('<line x1="948" y1="14" x2="948" y2="604" stroke="#64748B" stroke-width="1.5" stroke-dasharray="6,5"/>', layer="containers")
    c.text(1154, 22, "(b) Cross-Scale Gated Fusion (CSGF)", size=14, weight="bold", fill="#312E81")

    # ---------- Input Image Grid Icon ----------
    ix, iy, iw, ih = 20, 250, 64, 64
    c.raw(f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" rx="4" fill="#F1F5F9" stroke="#334155" stroke-width="1.4"/>', layer="modules")
    patch_colors = [
        ["#93C5FD", "#60A5FA", "#34D399", "#FBBF24"],
        ["#60A5FA", "#3B82F6", "#10B981", "#F59E0B"],
        ["#A7F3D0", "#34D399", "#059669", "#FDE68A"],
        ["#CBD5E1", "#94A3B8", "#10B981", "#60A5FA"],
    ]
    pw = iw / 4.0
    for r in range(4):
        for col in range(4):
            c.raw(
                f'<rect x="{ix + col*pw + 0.8:.1f}" y="{iy + r*pw + 0.8:.1f}" width="{pw-1.6:.1f}" height="{pw-1.6:.1f}" '
                f'fill="{patch_colors[r][col]}" opacity="0.82"/>',
                layer="modules",
            )
    c.text(ix + iw / 2, iy + ih + 16, "Input Image", size=11, weight="bold", fill="#1E293B")
    c.text(ix + iw / 2, iy + ih + 31, "H × W × 3", size=10, italic=True, font=SERIF_FONT, fill="#475569")

    # ---------- Dual Parallel Multi-Scale Encoders ----------
    c.container(114, 80, 408, 152, title="Spatial Conv Branch (DW-Separable)", fill="#FFFBEB", stroke="#D97706", stroke_width=1.2, rx=10, dashed=True, title_size=11, title_fill="#92400E")
    c.container(114, 346, 408, 152, title="Frequency Spectral Branch (FFT / Wavelet Mix)", fill="#F0FDFA", stroke="#0D9488", stroke_width=1.2, rx=10, dashed=True, title_size=11, title_fill="#115E59")

    stage_xs = [158, 258, 358, 458]
    shape_labels = ["H/4×W/4×C", "H/8×W/8×2C", "H/16×W/16×4C", "H/32×W/32×8C"]
    bar_heights = [92, 74, 56, 40]
    bar_widths = [20, 26, 34, 42]
    ch_labels = ["C", "2C", "4C", "8C"]
    sup_nums = ["¹", "²", "³", "⁴"]

    for i, (sx, shp, bh, bw, chl, sup) in enumerate(zip(stage_xs, shape_labels, bar_heights, bar_widths, ch_labels, sup_nums)):
        c.text(sx, 54, f"Stage {i+1}", size=10.5, weight="bold", fill="#334155")
        c.text(sx, 68, shp, size=9.8, italic=True, font=SERIF_FONT, fill="#475569")

        # Spatial bar
        sy = 166 - bh / 2
        c.raw(
            f'<rect x="{sx - bw/2:.1f}" y="{sy:.1f}" width="{bw}" height="{bh}" rx="3" '
            f'fill="{SP_FILL}" stroke="{SP_STROKE}" stroke-width="1.5"/>',
            layer="modules",
        )
        c.text(sx, 166, chl, size=9.8, weight="bold", fill="#78350F")
        c.text(sx, sy - 9, f"Fsp{sup}", size=9.5, italic=True, font=SERIF_FONT, fill="#92400E")

        # Frequency bar
        fy = 428 - bh / 2
        c.raw(
            f'<rect x="{sx - bw/2:.1f}" y="{fy:.1f}" width="{bw}" height="{bh}" rx="3" '
            f'fill="{FR_FILL}" stroke="{FR_STROKE}" stroke-width="1.5"/>',
            layer="modules",
        )
        c.raw(
            f'<line x1="{sx - bw/2 + 3:.1f}" y1="{fy + bh - 4:.1f}" x2="{sx + bw/2 - 3:.1f}" y2="{fy + 4:.1f}" '
            f'stroke="#0D9488" stroke-width="0.9" opacity="0.35"/>',
            layer="modules",
        )
        c.text(sx, 428, chl, size=9.8, weight="bold", fill="#134E4A")
        c.text(sx, fy + bh + 10, f"Ffr{sup}", size=9.5, italic=True, font=SERIF_FONT, fill="#115E59")

        if i < 3:
            nx = stage_xs[i + 1]
            nbw = bar_widths[i + 1]
            c.arrow([(sx + bw / 2 + 2, 166), (nx - nbw / 2 - 2, 166)], color="#B45309", width=1.6)
            c.arrow([(sx + bw / 2 + 2, 428), (nx - nbw / 2 - 2, 428)], color="#0F766E", width=1.6)
            c.text((sx + bw / 2 + nx - nbw / 2) / 2, 155, "↓2×", size=9.2, weight="bold", fill="#B45309")
            c.text((sx + bw / 2 + nx - nbw / 2) / 2, 417, "↓2×", size=9.2, weight="bold", fill="#0F766E")

        # CSGF bridge pill
        cw, ch = 64, 30
        c.module_box(
            sx - cw / 2, 273, cw, ch,
            f"CSGF {i+1}",
            fill=FUSE_FILL, stroke=FUSE_STROKE, stroke_width=1.6 if i != 1 else 2.2,
            rx=14, font_size=10.5, text_fill="#312E81", bold=True,
        )
        c.arrow([(sx, sy + bh + 2), (sx, 271)], color="#B45309", width=1.4)
        c.arrow([(sx, fy - 2), (sx, 305)], color="#0F766E", width=1.4)

    # Split arrows from Input Image (Stem label cleanly offset left of wire!)
    c.arrow([(ix + iw + 2, 268), (104, 268), (104, 166), (stage_xs[0] - bar_widths[0] / 2 - 3, 166)], color="#B45309", width=1.7)
    c.arrow([(ix + iw + 2, 296), (104, 296), (104, 428), (stage_xs[0] - bar_widths[0] / 2 - 3, 428)], color="#0F766E", width=1.7)
    c.text(92, 214, "Stem", size=9.5, weight="bold", fill="#475569", rotate=-90)

    # ---------- Multi-Scale Pyramid Decoder (tight, balanced container) ----------
    c.container(554, 164, 298, 250, title="Multi-Scale Pyramid Decoder", fill="#F8FAFC", stroke="#2563EB", stroke_width=1.4, rx=10, dashed=True, title_size=11.5, title_fill="#1E3A8A")
    # Compact architectural summary badge inside top of decoder
    c.module_box(588, 192, 230, 24, "Stage Refinement: 2× Up + Concat + 3×3 Conv", fill="#EFF6FF", stroke="#93C5FD", stroke_width=1.0, rx=11, font_size=9.4, text_fill="#1E40AF")

    dec_xs = [590, 666, 742, 816]
    dec_hs = [40, 56, 74, 92]
    dec_ws = [38, 30, 24, 18]

    c.arrow([(stage_xs[3] + 33, 288), (dec_xs[0] - dec_ws[0] / 2 - 3, 288)], color="#4338CA", width=1.8)
    c.text(522, 275, "Ffuse⁴", size=9.8, italic=True, font=SERIF_FONT, fill="#312E81")

    for idx, (dx, dh, dw) in enumerate(zip(dec_xs, dec_hs, dec_ws)):
        scale_num = 4 - idx
        top_y = 288 - dh / 2
        if idx == 0:
            c.raw(
                f'<rect x="{dx - dw/2:.1f}" y="{top_y:.1f}" width="{dw}" height="{dh}" rx="3" '
                f'fill="{DEC_FILL}" stroke="{DEC_STROKE}" stroke-width="1.6"/>',
                layer="modules",
            )
            c.text(dx, 288, "8C", size=10, weight="bold", fill="#1E3A8A")
            c.text(dx, top_y - 12, "Bottleneck", size=9.5, weight="bold", fill="#1E3A8A")
        else:
            skip_w = 10
            up_w = dw
            total_w = skip_w + up_w
            lx = dx - total_w / 2
            c.raw(
                f'<rect x="{lx:.1f}" y="{top_y:.1f}" width="{skip_w}" height="{dh}" rx="2" '
                f'fill="{FUSE_FILL}" stroke="{FUSE_STROKE}" stroke-width="1.4" stroke-dasharray="3,2"/>',
                layer="modules",
            )
            c.raw(
                f'<rect x="{lx + skip_w:.1f}" y="{top_y:.1f}" width="{up_w}" height="{dh}" rx="2" '
                f'fill="{DEC_FILL}" stroke="{DEC_STROKE}" stroke-width="1.5"/>',
                layer="modules",
            )
            c.text(lx + skip_w + up_w / 2, 288, f"{2**(scale_num-1)}C" if scale_num > 1 else "C", size=9.5, weight="bold", fill="#1E3A8A")
            c.text(dx, top_y - 11, f"H/{2**(scale_num+1)}", size=9.5, italic=True, font=SERIF_FONT, fill="#475569")

        if idx < 3:
            right_edge = (dx + dw / 2) if idx == 0 else (dx + (10 + dw) / 2)
            next_left = dec_xs[idx + 1] - (10 + dec_ws[idx + 1]) / 2
            c.arrow([(right_edge + 2, 288), (next_left - 2, 288)], color="#15803D", width=1.8)
            c.text((right_edge + next_left) / 2, 275, "↑2×", size=9.5, weight="bold", fill="#15803D")

    # Skip lanes in clean corridor y=314..338
    skip_lanes = [
        (2, 314, dec_xs[1] - (10 + dec_ws[1]) / 2 + 5, 288 + dec_hs[1] / 2 + 2),
        (1, 326, dec_xs[2] - (10 + dec_ws[2]) / 2 + 5, 288 + dec_hs[2] / 2 + 2),
        (0, 338, dec_xs[3] - (10 + dec_ws[3]) / 2 + 5, 288 + dec_hs[3] / 2 + 2),
    ]
    for si, lane_y, dst_x, dst_y in skip_lanes:
        src_x = stage_xs[si] + 32
        c.arrow(
            [(src_x, 294), (src_x + 12, 294), (src_x + 12, lane_y), (dst_x, lane_y), (dst_x, dst_y)],
            color="#4338CA", width=1.4, dashed=True, rounded=5,
        )
    c.text(702, 386, "Multi-Scale Fused Skip Concatenations (s = 1, 2, 3)", size=9.8, italic=True, fill="#3730A3")

    # Output Head & Segmentation Map
    ox, oy, ow, oh = 868, 255, 64, 66
    c.arrow([(dec_xs[3] + (10 + dec_ws[3]) / 2 + 2, 288), (ox - 2, 288)], color="#0F766E", width=1.8)
    c.raw(f'<rect x="{ox}" y="{oy}" width="{ow}" height="{oh}" rx="4" fill="#EEF2FF" stroke="#1E3A8A" stroke-width="1.5"/>', layer="modules")
    c.raw(f'<path d="M {ox+2},{oy+2} L {ox+36},{oy+2} L {ox+26},{oy+40} L {ox+2},{oy+34} Z" fill="#60A5FA" opacity="0.85"/>', layer="modules")
    c.raw(f'<path d="M {ox+36},{oy+2} L {ox+ow-2},{oy+2} L {ox+ow-2},{oy+44} L {ox+26},{oy+40} Z" fill="#34D399" opacity="0.85"/>', layer="modules")
    c.raw(f'<path d="M {ox+2},{oy+34} L {ox+26},{oy+40} L {ox+ow-2},{oy+44} L {ox+ow-2},{oy+oh-2} L {ox+2},{oy+oh-2} Z" fill="#FBBF24" opacity="0.85"/>', layer="modules")
    c.text(ox + ow / 2, oy - 14, "1×1 + Up", size=9.5, weight="bold", fill="#0F766E")
    c.text(ox + ow / 2, oy + oh + 16, "Seg. Map", size=11, weight="bold", fill="#1E293B")
    c.text(ox + ow / 2, oy + oh + 31, "H × W × K", size=10, italic=True, font=SERIF_FONT, fill="#475569")

    # ---------- Bottom Legend ----------
    c.container(22, 526, 910, 70, fill="#F8FAFC", stroke="#CBD5E1", stroke_width=1.1, rx=8, dashed=False)
    leg_y1, leg_y2 = 547, 574
    c.arrow([(44, leg_y1), (78, leg_y1)], color="#B45309", width=1.8)
    c.text(86, leg_y1, "Spatial DW-Conv + ↓2×", size=10.2, anchor="start", fill="#334155")
    c.arrow([(240, leg_y1), (274, leg_y1)], color="#0F766E", width=1.8)
    c.text(282, leg_y1, "Spectral FFT-Mix + ↓2×", size=10.2, anchor="start", fill="#334155")
    c.arrow([(442, leg_y1), (476, leg_y1)], color="#15803D", width=1.8)
    c.text(484, leg_y1, "Up-Conv 2× + 3×3 Refine", size=10.2, anchor="start", fill="#334155")
    c.arrow([(658, leg_y1), (692, leg_y1)], color="#4338CA", width=1.5, dashed=True)
    c.text(700, leg_y1, "Fused Skip Connection", size=10.2, anchor="start", fill="#334155")

    c.raw(f'<rect x="48" y="{leg_y2-7}" width="22" height="14" rx="2" fill="{SP_FILL}" stroke="{SP_STROKE}" stroke-width="1.3"/>', layer="modules")
    c.text(80, leg_y2, "Spatial Feature Map", size=10.2, anchor="start", fill="#334155")
    c.raw(f'<rect x="244" y="{leg_y2-7}" width="22" height="14" rx="2" fill="{FR_FILL}" stroke="{FR_STROKE}" stroke-width="1.3"/>', layer="modules")
    c.text(276, leg_y2, "Frequency Feature Map", size=10.2, anchor="start", fill="#334155")
    c.raw(f'<rect x="446" y="{leg_y2-7}" width="10" height="14" rx="1.5" fill="{FUSE_FILL}" stroke="{FUSE_STROKE}" stroke-width="1.2" stroke-dasharray="2,1.5"/>', layer="modules")
    c.raw(f'<rect x="456" y="{leg_y2-7}" width="14" height="14" rx="1.5" fill="{DEC_FILL}" stroke="{DEC_STROKE}" stroke-width="1.2"/>', layer="modules")
    c.text(480, leg_y2, "Skip Concatenated Decoder Tensor", size=10.2, anchor="start", fill="#334155")
    c.raw(f'<rect x="676" y="{leg_y2-7}" width="28" height="14" rx="7" fill="{FUSE_FILL}" stroke="{FUSE_STROKE}" stroke-width="1.4"/>', layer="modules")
    c.text(712, leg_y2, "CSGF Bridge (Expanded →)", size=10.2, anchor="start", fill="#312E81", weight="bold")

    # ---------- Panel (b): Zoomed CSGF ----------
    c.container(968, 48, 372, 548, fill="#F8FAFF", stroke="#4338CA", stroke_width=1.6, rx=12, dashed=True)
    cx = 1154
    lx_sp, rx_fr = 1044, 1264

    c.module_box(lx_sp - 56, 536, 112, 34, "Spatial Fspˢ", fill=SP_FILL, stroke=SP_STROKE, font_size=11, bold=True, text_fill="#78350F")
    c.module_box(rx_fr - 56, 536, 112, 34, "Freq. Ffrˢ", fill=FR_FILL, stroke=FR_STROKE, font_size=11, bold=True, text_fill="#134E4A")

    c.module_box(cx - 64, 468, 128, 30, "Channel Concat", fill="#FFFFFF", stroke="#475569", font_size=11, bold=True)
    c.arrow([(lx_sp + 22, 534), (lx_sp + 22, 514), (cx - 28, 514), (cx - 28, 500)], color="#B45309", width=1.5)
    c.arrow([(rx_fr - 22, 534), (rx_fr - 22, 514), (cx + 28, 514), (cx + 28, 500)], color="#0F766E", width=1.5)

    c.module_box(cx - 76, 408, 152, 30, "Global Avg. Pool (GAP)", fill="#EEF2FF", stroke="#4338CA", font_size=10.8)
    c.arrow([(cx, 466), (cx, 440)], color="#312E81", width=1.6)

    c.module_box(cx - 84, 344, 168, 34, "1×1 Conv + Sigmoid (σ)", fill="#E0E7FF", stroke="#4338CA", font_size=11, bold=True, text_fill="#312E81")
    c.arrow([(cx, 406), (cx, 380)], color="#312E81", width=1.6)

    c.op_circle(lx_sp, 286, "×", r=13, fill="#FEF3C7", stroke="#B45309", font_size=15)
    c.op_circle(rx_fr, 286, "×", r=13, fill="#CCFBF1", stroke="#0F766E", font_size=15)

    c.arrow([(cx - 42, 342), (cx - 42, 316), (lx_sp + 20, 316), (lx_sp + 11, 297)], color="#4338CA", width=1.5)
    c.text(cx - 74, 305, "w_sp", size=10.2, italic=True, font=SERIF_FONT, weight="bold", fill="#312E81")
    c.arrow([(cx + 42, 342), (cx + 42, 316), (rx_fr - 20, 316), (rx_fr - 11, 297)], color="#4338CA", width=1.5)
    c.text(cx + 74, 305, "w_fr", size=10.2, italic=True, font=SERIF_FONT, weight="bold", fill="#312E81")

    c.arrow([(lx_sp - 26, 534), (lx_sp - 26, 330), (lx_sp, 330), (lx_sp, 301)], color="#B45309", width=1.6)
    c.arrow([(rx_fr + 26, 534), (rx_fr + 26, 330), (rx_fr, 330), (rx_fr, 301)], color="#0F766E", width=1.6)

    c.op_circle(cx, 232, "+", r=13, fill="#FFFFFF", stroke="#1E293B", font_size=16)
    c.arrow([(lx_sp, 271), (lx_sp, 232), (cx - 15, 232)], color="#B45309", width=1.6)
    c.arrow([(rx_fr, 271), (rx_fr, 232), (cx + 15, 232)], color="#0F766E", width=1.6)

    c.module_box(cx - 98, 154, 196, 36, "3×3 Conv + Norm + GELU", fill="#DBEAFE", stroke="#1D4ED8", font_size=11, bold=True, text_fill="#1E3A8A")
    c.arrow([(cx, 217), (cx, 192)], color="#1E293B", width=1.6)

    c.op_circle(cx, 110, "+", r=12, fill="#FFFFFF", stroke="#1E293B", font_size=15)
    c.arrow([(cx, 152), (cx, 124)], color="#1E293B", width=1.6)
    c.arrow([(cx, 206), (cx - 122, 206), (cx - 122, 110), (cx - 14, 110)], color="#475569", width=1.4)
    c.text(cx - 134, 158, "Residual", size=9.5, fill="#475569", rotate=-90)

    c.module_box(cx - 82, 58, 164, 30, "Fused Skip  Ffuseˢ", fill=FUSE_FILL, stroke=FUSE_STROKE, stroke_width=1.8, font_size=11.5, bold=True, text_fill="#312E81")
    c.arrow([(cx, 96), (cx, 90)], color="#312E81", width=1.6)

    c.save(out_svg)


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "ms2f_net.svg"
    build_diagram(out)
    print(f"Wrote {out}")
