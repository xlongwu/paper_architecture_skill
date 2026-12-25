# Case 2 Design Notes: RouteDiT (Adaptive Sparse-MoE Diffusion Transformer)

## Selected Reference Figures & Transfer Plan
Retrieved via `scripts/search_references.py` and visually inspected prior to design:

1. **`[12] DeepSeek-V3 (DeepSeek 2024, Fig. 2)`** (`12_DeepSeek-V3_Fig2.png`)
   - **Borrowed**: **Macro-left + dual-micro-right** stacked dashed blue expansion layout, green Shared Experts vs sky-blue Routed Experts color semantics, mini Top-K router probability bar chart, and circle-vector hidden token bars (`u_i`, `h_i`).
2. **`[09] DiT (ICCV 2023, Fig. 3)`** (`09_DiT_Fig3.png`)
   - **Borrowed**: Clean vertical Latent Diffusion Transformer macro column (`Noised Latent 32×32×4`, `Patchify`, `Embed (t, c)`, `N× Block`, `Final adaLN`, `Linear & Unpatchify`), soft modern pastel cards, and clean conditioning side-bus regressing `(γ, β, α)` modulation scalars.
3. **`[16] Switch Transformer (JMLR 2022, Fig. 2)`** (`16_Switch_Transformer_Fig2.png`)
   - **Borrowed**: Bold dark outline distinguishing active Top-2 experts (`E_2, E_6`) from muted inactive experts, paired with dashed gold gating-weight arcs (`g_1, g_2`) into `⊗` multipliers.
4. **`[10] MMDiT (ICML 2024, Fig. 2)`** (`10_MMDiT_Fig2.png`)
   - **Borrowed**: Compact magenta/plum scalar parameter circles `(γ_1, β_1, α_1, γ_2, β_2, α_2)` and clean `SiLU + Linear` conditioning generator.

## Visual & Layout Choices
- **Canvas**: `1340 × 740 px` vertical-flow macro backbone on the left + two stacked detailed expansion panels on the right (`Condition-Aware Sparse MoE FFN` on top, `adaLN-Zero RoPE Self-Attention` on bottom).
- **Palette**: Modern borderless/soft-outlined editorial palette (warm cream backbone, mint shared experts, sky routed experts, amber attention, lilac conditioning scalars)—clearly distinct from Case 1.
