# Architecture Diagram Design Patterns

Distilled from visual inspection of the 30 reference figures in `reference-index.json`. Treat these patterns as **composable design grammar**, not rigid templates: combine a macro layout from one pattern with micro-elements or color semantics from others.

---

## 1. Multi-Branch Parallel Extraction & Fusion
- **Reference Figures**: `[10] MMDiT`, `[11] ControlNet`, `[18] CLIP`, `[22] SAM`, `[30] AlphaFold 3`
- **When to use**: Models processing multiple modalities, scales, or parallel expert/conditioning branches that merge via concatenation, cross-attention, addition, or gating.
- **Core visual mechanics**:
  - Give each parallel branch a distinct low-saturation hue and keep that color consistent on tokens/wires up to the fusion node (`[18]`, `[10]`).
  - Use explicit fusion junctions: `⊕` for residual/element-wise sum (`[11]`, `[22]`), `⊙` or juxtaposed 2D block rectangles for channel/token concatenation (`[10]`, `[02]`), or a bridging `Cross-Attention` bar (`[08]`, `[19]`).
  - For frozen-backbone + trainable side-branch architectures, contrast gray locked modules (padlock/snowflake icon) against a colored dashed container for the trainable branch (`[11]`, `[19]`).

## 2. Multi-Scale Hierarchical Architecture
- **Reference Figures**: `[02] U-Net`, `[04] Swin Transformer`, `[11] ControlNet`, `[23] TimesNet`
- **When to use**: Pyramidal vision backbones, encoder-decoder segmentation/restoration networks, or multi-period/multi-resolution temporal models.
- **Core visual mechanics**:
  - **Proportional geometry**: Encode spatial resolution via bar height (`[02]`) or box width (`[11]`) and channel depth via bar width so resolution transitions are visible without reading text.
  - **Staged horizontal tracks**: Group stages in dashed rounded boxes (`Stage 1..4`, `×2 / ×6`) with an aligned tensor-shape track (`H/4×W/4×C → H/32×W/32×8C`) along the top (`[04]`).
  - **Skip connections**: Route horizontal gray or colored skip arrows across matching scales; denote channel concatenation by abutting a hollow/differently-tinted bar onto the decoder bar (`[02]`).

## 3. Encoder–Decoder & Asymmetric Capacity
- **Reference Figures**: `[01] Transformer`, `[06] DETR`, `[21] MAE`, `[22] SAM`, `[28] Latent ODE`
- **When to use**: Seq2seq models, query-based detectors/decoders, masked autoencoders, and heavy-encoder / light-decoder foundation models.
- **Core visual mechanics**:
  - **Dual-tower vertical** (`[01]`): Encoder left, decoder right, cross-attention bridge wire cleanly linking encoder output to decoder middle layer.
  - **Zoned horizontal banner** (`[06]`): Partition left-to-right into dashed vertical zones (`backbone | encoder | decoder | heads`) with color-tracked query slots.
  - **Capacity-proportional sizing** (`[21]`, `[22]`): Make the heavyweight encoder visually tall/wide and the lightweight decoder compact to communicate compute asymmetry instantly.

## 4. Transformer Stack & Residual Sublayers
- **Reference Figures**: `[01] Transformer`, `[03] ViT`, `[04] Swin Transformer`, `[05] ConvNeXt`, `[09] DiT`
- **When to use**: Stacked repeated blocks (`N×` / `L×`) with Pre-Norm or Post-Norm residual pathways and alternating sublayers.
- **Core visual mechanics**:
  - Enclose repeated layers inside one soft-gray or dashed container labeled `N×` / `L×` (`[01]`, `[03]`, `[09]`).
  - Draw orthogonal rounded residual bypass wires around each sublayer converging into `⊕` (Pre-Norm: `[03]`, `[09]`) or an `Add & Norm` bar (Post-Norm: `[01]`).
  - For alternating block pairs (e.g., local + shifted window, spatial + temporal), link two successive blocks side-by-side via a serpentine connector (`[04]`).
  - For lightweight micro-block comparisons, place activations/norms (`LN`, `GELU`, channel dim `96-d`) as clean labels beside arrows instead of extra boxes (`[05]`).

## 5. Attention Internals & Structural Matrix Visuals
- **Reference Figures**: `[10] MMDiT`, `[12] DeepSeek-V3`, `[20] BLIP-2`, `[25] iTransformer`, `[26] Graphormer`
- **When to use**: Custom attention mechanisms (MLA, joint multimodal attention, variate attention, graph-biased attention, multi-task masking).
- **Core visual mechanics**:
  - Show `Q, K, V` projections explicitly via stacked 3D offset cards (`[12]`, `[26]`) or split symmetric dual-stream columns converging into a shared `Attention` bar (`[10]`).
  - Replace abstract "Attention" boxes with concrete matrix visuals when the mask or bias is the contribution: 4×4 shaded mask grids (`[20]`), actual correlation heatmaps (`[25]`), or `N×N` spatial/edge bias matrices feeding into `⊕` before `SoftMax` (`[26]`).
  - Mark inference-cached states (e.g., compressed KV latent) with diagonal hatching + an explicit legend badge (`[12]`).

## 6. Graph Neural Networks & Relational Message Passing
- **Reference Figures**: `[26] Graphormer`, `[30] AlphaFold 3`
- **When to use**: GNNs, Graph Transformers, molecular/spatio-temporal graphs, pairwise interaction models.
- **Core visual mechanics**:
  - Render a compact 4–6 node concrete graph (`v_1..v_5`) where node radius encodes degree/centrality and edge color/dash encodes edge type (`[26]`).
  - Visually bridge graph topology to tensor computation using a curly brace or direct arrows into `N×N` pairwise/edge matrices and `1×N` node vectors (`[26]`, `[30]`).
  - For dual-track node (`Single`) + pairwise (`Pair`) updates, keep two aligned horizontal tracks with mini 1D/2D swatch icons and a dashed bottom `Recycling` feedback loop (`[30]`).

## 7. Diffusion Process, Latent Space & Conditional Modulation
- **Reference Figures**: `[07] DDPM`, `[08] Latent Diffusion`, `[09] DiT`, `[10] MMDiT`, `[11] ControlNet`, `[30] AlphaFold 3`
- **When to use**: Denoising diffusion, rectified flow, score-based generative models, conditional generation.
- **Core visual mechanics**:
  - **Process chain** (`[07]`): Shaded latent circles vs white clean node with solid reverse (`p_θ`) vs dashed curved forward (`q`) arrows.
  - **Multi-space nesting** (`[08]`): Separate `Pixel Space`, `Latent Space`, and `Conditioning` via color-tinted containers; indicate iterative denoising via a compact `×(T-1)` loop or dashed `Diffusion iterations` loop (`[30]`).
  - **Adaptive modulation (adaLN / FiLM)** (`[09]`, `[10]`): Route conditioning (`t, y, c`) through an MLP into a clean side-bus delivering scalar parameters `(γ, β, α)` directly to `Scale, Shift` and `Scale` cards.
  - **Variant spotlighting** (`[09]`): Place alternative conditioning designs beside the proposed block at ~35% opacity so the proposed mechanism immediately owns visual focus.

## 8. Mixture-of-Experts (MoE) & Dynamic Routing
- **Reference Figures**: `[12] DeepSeek-V3`, `[16] Switch Transformer`
- **When to use**: Sparse MoE, shared + routed expert architectures, token-conditional dynamic networks.
- **Core visual mechanics**:
  - Place a compact `Router` module directly beneath a mini probability bar chart (`Top-K_r`) (`[12]`, `[16]`).
  - Distinguish active selected experts (bold outline or solid incoming arrows) from inactive experts (soft pastel / muted) and always-on `Shared Experts` (distinct color, e.g., green vs blue in `[12]`).
  - Route scalar gating weights along dashed/colored arcs into `⊗` multipliers above each active expert, then converge into `⊕` (`[12]`, `[16]`).

## 9. State Space Models (SSM) & Gated Sequence Blocks
- **Reference Figures**: `[14] Mamba`, `[15] Mamba-2`, `[17] Gated DeltaNet`
- **When to use**: Mamba/SSM blocks, linear attention, gated MLP/conv/recurrence hybrids.
- **Core visual mechanics**:
  - Use **trapezoid taper direction** to express channel expansion (widening upward) vs contraction (narrowing upward) without verbose labels (`[14]`, `[15]`, `[17]`).
  - Limit block diagrams to 3 semantic shapes/colors (Linear projection, Sequence transform, Nonlinearity/gating circle) plus one shared side legend (`[14]`, `[15]`).
  - When contrasting sequential vs parallel formulations, keep identical panel frames and place bold accent variable names (`A, X, B, C, Y`) directly on wires (`[15]`).

## 10. Time Series Modeling & Multi-View Tensor Reshaping
- **Reference Figures**: `[23] TimesNet`, `[24] PatchTST`, `[25] iTransformer`, `[28] Latent ODE`
- **When to use**: Forecasting, classification, anomaly detection, irregular or multivariate time series.
- **Core visual mechanics**:
  - Always draw **actual 1D waveform plots** (not empty labeled boxes) for raw inputs and forecasts; color-code individual variates consistently (`[24]`, `[25]`).
  - Show channel independence via parallel single-variate waveform rows passing through one shared vertical backbone bar (`[24]`).
  - Show 1D↔2D period folding via stacked horizontal space bands (`1D Space` → `2D Space` → `1D Space`) containing folded multi-aspect-ratio strips (`[23]`).
  - Show tensor-axis reinterpretation using 3D segmented cuboids with explicit colored `Variate` / `Features` axis arrows (`[25]`).

## 11. Continuous Dynamics & Hybrid Discrete–Continuous Evolution
- **Reference Figures**: `[27] Neural ODE`, `[28] Latent ODE`, `[29] DreamerV3`
- **When to use**: Neural ODE/SDE/CDE, continuous-time GNNs, irregular temporal dynamics, world-model rollouts.
- **Core visual mechanics**:
  - **Irregular timeline + hybrid updates** (`[28]`): Use non-uniform tick marks on the time axis, smooth wavy/curved lines for continuous `ODE` evolution between observations, and crisp vertical jump arrows for discrete `GRU`/GNN updates at observation timestamps.
  - **Phase-plane / vector field** (`[27]`): Overlay bold trajectories with adaptive evaluation dots over a subtle pastel quiver field when explaining continuous vs discrete depth.
  - **Temporal rollout pods** (`[29]`): Group per-timestep deterministic (`h_t`) and stochastic (`z_t`) states inside light vertical rounded pods connected left-to-right by smooth splines.

## 12. Macro Architecture + Micro Module Expansion (Joint Overview & Detail)
- **Reference Figures**: `[03] ViT`, `[04] Swin Transformer`, `[09] DiT`, `[10] MMDiT`, `[12] DeepSeek-V3`, `[16] Switch Transformer`, `[17] Gated DeltaNet`, `[23] TimesNet`, `[25] iTransformer`
- **When to use**: Almost any non-trivial paper architecture where showing both the full system pipeline and 1–4 novel internal mechanisms on one figure is essential.
- **Choose the right expansion topology**:
  - **Split-panel divider** (`[03]`, `[04]`, `[23]`): Vertical dashed line separating macro overview (left) from 1 zoomed block (right).
  - **Macro-left + dual-micro right** (`[12]`): Compact vertical backbone on the left expanding via dashed projection lines into two stacked right-hand detail panels (ideal when a block has two distinct innovations).
  - **Hub-and-spoke** (`[25]`): Central vertical `L×` stack radiating dashed callouts to 3–4 framed detail boxes around it (ideal when every sublayer of a standard block is customized).
  - **Inline inset callout** (`[24]`): Small dotted zoom inset tucked directly beside one stage of a multi-panel diagram.
