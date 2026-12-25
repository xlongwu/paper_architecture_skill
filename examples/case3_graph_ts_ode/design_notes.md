# Case 3 Design Notes: ST-GraphODE (Spatio-Temporal Variate Graph Neural ODE)

## Selected Reference Figures & Transfer Plan
Retrieved via `scripts/search_references.py --facets` and visually inspected prior to design:

1. **`[28] Latent ODE (NeurIPS 2019, Fig. 2)`** (`28_Latent_ODE_Fig2.png`)
   - **Borrowed**: Bidirectional irregular-tick time axes (`t_K ← ... ← t_0` reverse encoder; `t_0 → ... → t_M` forward decoder), wavy emerald `ODE` trajectories interspersed with crisp vertical discrete `Graph-GRU` jump arrows, variational `[μ, σ]` bottleneck capsule with `~`, and dashed coral `ODESolve(...)` forward decoder box.
2. **`[26] Graphormer (NeurIPS 2021, Fig. 1)`** (`26_Graphormer_Fig1.png`)
   - **Borrowed**: Concrete 5-node degree-scaled sensor graph (`v_1..v_5`) with color-coded dashed physical edges linked via a clean curly brace to `5×5 Spatial Encoding (B_sp)` and `5×5 Edge Encoding (B_edge)` matrices injecting directly into `⊕` between `Scale` and `SoftMax`.
3. **`[25] iTransformer (ICLR 2024, Fig. 4)`** (`25_iTransformer_Fig4.png`)
   - **Borrowed**: Color-coded multivariate waveforms (cyan, teal, amber) and isometric 3D segmented node/variate cuboids with explicit colored `Nodes (N)` and `Features (D)` axis arrows.
4. **`[27] Neural ODE (NeurIPS 2018, Fig. 1)` & `[30] AlphaFold 3 (Nature 2024, Fig. 1d)`**
   - **Borrowed**: Subtle continuous vector-field quiver cue on the derivative output `dZ/dt` (`[27]`) and Nature-editorial visual restraint with color-coded semantic flow paths (`[30]`).

## Visual & Layout Choices
- **Canvas**: `1360 × 700 px` **Two-Tier Layout**:
  - **Top Tier (a)**: Complete continuous-time bidirectional encoder–posterior–decoder pipeline with irregular timestamps, observed-vs-extrapolation shading, and actual multivariate input/forecast waveforms.
  - **Bottom Tier (b)**: Dedicated zoomed micro-expansion of the **Graph-Biased ODE Vector Field** `dZ/dt = f_θ(Z(t), G)` connecting 3D node cuboids, Graphormer-style attention bias matrices, and the sensor topology graph.
