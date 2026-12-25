# Case 1 Input Model Specification: MS²F-Net (Multi-Branch Multi-Scale Fusion Network)

## Source Description (Paper Methods Excerpt)
We propose **MS²F-Net**, a dual-branch, multi-scale feature extraction and fusion architecture for high-resolution dense segmentation (`H × W × 3` input image → `H × W × K` segmentation map):

1. **Dual Parallel Encoders (4 Hierarchical Scales: `1/4, 1/8, 1/16, 1/32`)**:
   - **Spatial Branch** (4 stages, channels `C, 2C, 4C, 8C`): Depthwise-separable Conv blocks extracting local texture and boundary geometry.
   - **Frequency-Context Branch** (4 stages, channels `C, 2C, 4C, 8C`): Fast Fourier / Wavelet Spectral Mixing blocks capturing global periodic and long-range structural context.
2. **Cross-Scale Gated Fusion (CSGF) — Core Innovation**:
   - At every scale `s ∈ {1, 2, 3, 4}`, spatial features `F_sp^s` and frequency features `F_fr^s` enter a **CSGF** bridge.
   - Inside CSGF: both branches are concatenated (`Concat`), squeezed via Global Average Pooling + `1×1 Conv` + `Sigmoid` to generate complementary spatial/frequency gating weights `(w_sp, w_fr)`, applied via element-wise multiplication (`⊗`), summed (`⊕`), and refined by a lightweight `3×3` residual projection to emit fused skip features `F_fuse^s`.
3. **Multi-Scale Feature Pyramid Decoder**:
   - Starting from the coarsest fused bottleneck `F_fuse^4 (H/32 × W/32 × 8C)`, each decoder stage applies `2× Up-Conv`, concatenates the corresponding scale skip tensor `F_fuse^s`, and refines via `3×3 Conv + Norm + GELU` back to `H/4 × W/4 × C`, followed by a `1×1 Conv + Upsample` segmentation head producing `H × W × K`.

## Visualization Goals
- Clearly show the **dual parallel multi-scale branches**, **resolution/channel hierarchy**, **per-scale CSGF bridges**, **skip concatenation decoder**, and a **zoomed expansion of the CSGF module**.
- Target format: Double-column publication figure.
