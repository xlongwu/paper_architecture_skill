# Case 1 Design Notes: MS²F-Net

## Selected Reference Figures & Transfer Plan
Retrieved via `scripts/search_references.py` and visually inspected prior to design:

1. **`[02] U-Net (MICCAI 2015, Fig. 1)`** (`02_U-Net_Fig1.png`)
   - **Borrowed**: Proportional bar heights encoding spatial resolution (`1/4 → 1/32 → 1/4`), dual-tinted concatenated skip-plus-upsampled decoder bars, and compact bottom arrow-operation legend.
2. **`[04] Swin Transformer (ICCV 2021, Fig. 3)`** (`04_Swin_Transformer_Fig3.png`)
   - **Borrowed**: Top aligned horizontal tensor-shape track (`H/4×W/4×C` → `H/32×W/32×8C`) + vertical dashed divider separating macro pipeline `(a)` from micro block expansion `(b)`.
3. **`[11] ControlNet (ICCV 2023, Fig. 3)`** (`11_ControlNet_Fig3.png`)
   - **Borrowed**: Clear two-hue visual contrast between parallel encoder streams (warm amber Spatial Conv branch vs cool teal Frequency Spectral branch) feeding per-scale bridges.
4. **`[23] TimesNet (ICLR 2023, Fig. 3)`** (`23_TimesNet_Fig3.png`)
   - **Borrowed**: 2D spectral/frequency visual cue distinguishing the frequency-domain mixing path from standard spatial convolution.

## Visual & Layout Choices
- **Canvas**: `1360 × 620 px` double-column horizontal figure.
- **Left Panel (a)**: Left-to-right dual parallel encoders converging through 4 indigo `CSGF` bridges into an ascending feature pyramid decoder with routed skip connections (`s=1, 2, 3`).
- **Right Panel (b)**: Dashed zoom callout expanding `CSGF` (Concat → GAP + 1×1 Conv + σ → complementary gates `w_sp, w_fr` → `⊗` → `⊕` → 3×3 residual refinement).
