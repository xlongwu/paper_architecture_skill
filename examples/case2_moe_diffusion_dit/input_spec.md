# Case 2 Input Model Specification: RouteDiT (Adaptive Sparse-MoE Diffusion Transformer)

## Source Description (Paper Methods + PyTorch Pseudocode Summary)
We propose **RouteDiT**, a scalable Diffusion Transformer replacing dense FFN layers with a **Condition-Aware Shared+Routed Sparse MoE** layer while retaining **adaLN-Zero** conditioning:

1. **Macro Latent Diffusion Backbone**:
   - Inputs: Noised latent tensor `z_t ∈ ℝ^{32×32×4}`, diffusion timestep `t`, and text/class condition `c`.
   - `z_t` passes through `Patchify (p=2) + 2D Pos Embed` → `256 × D` patch tokens.
   - `t` (Sinusoidal Embed + MLP) and `c` (Condition Embed) are summed (`⊕`) into a unified conditioning vector `y ∈ ℝ^D`.
   - Tokens pass through `N × RouteDiT Block`, then `Final adaLN + Linear & Unpatchify` to predict velocity `v_θ ∈ ℝ^{32×32×4}`.
2. **Core Innovation A — adaLN-Zero Modulated Multi-Head Attention**:
   - Conditioning vector `y` passes through `SiLU + Linear` to regress six modulation scalars `(γ_1, β_1, α_1, γ_2, β_2, α_2)`.
   - Pre-norm tokens undergo `Scale & Shift (γ_1, β_1)` → `RoPE Multi-Head Self-Attention` → `Gate Scale (α_1)` → residual `⊕`.
3. **Core Innovation B — Condition-Aware Sparse MoE FFN (DeepSeek-style Shared + Routed)**:
   - After `LayerNorm + Scale & Shift (γ_2, β_2)`, each token `u_i` is processed in parallel by:
     - `N_s = 2` always-active **Shared Experts** capturing common visual/structural priors.
     - `N_r = 8` **Routed Experts**, where a **Condition-Aware Router** takes `[u_i; y]` and outputs Top-2 softmax gating weights `(g_1, g_2)` (illustrated with a Top-2 probability bar chart) to activate only 2 experts per token (`⊗` weighted sum).
   - Shared + weighted routed outputs sum (`⊕`), pass through `Gate Scale (α_2)`, and rejoin the outer residual stream (`⊕`).

## Visualization Goals
- Macro vertical backbone on the left expanding cleanly into TWO right-hand micro detail panels (Condition-Aware Sparse MoE + adaLN-Zero RoPE Attention).
- Clearly distinguish active Top-2 routed experts, inactive experts, always-on shared experts, and conditioning modulation paths.
