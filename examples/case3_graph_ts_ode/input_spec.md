# Case 3 Input Model Specification: ST-GraphODE (Spatio-Temporal Variate Graph Neural ODE)

## Source Description (Hybrid Architecture Specification)
We propose **ST-GraphODE** for forecasting irregularly sampled multivariate spatio-temporal sensor networks:

1. **Inputs**:
   - Irregularly sampled multivariate time series `X = {x(t_0), x(t_1), ..., x(t_K)}` across `N` sensor nodes (e.g., `v_1..v_5`) with non-uniform timestamps `t_0 < t_1 < ... < t_K`.
   - Sensor topology graph `G = (V, E)` with adjacency distances (Spatial Encoding matrix `B_sp ∈ ℝ^{N×N}`) and typed physical links (Edge Encoding matrix `B_edge ∈ ℝ^{N×N}`).
2. **Stage 1 — Reverse-Time Graph ODE-RNN Encoder**:
   - Processes observations backward (`t_K → ... → t_1 → t_0`) along an irregular time axis.
   - Between consecutive timestamps, latent node states evolve continuously via a **Graph Neural ODE** (`ODE` smooth green trajectories).
   - At each irregular observation timestamp `t_k`, a discrete **Graph-GRU Update** injects new sensor observations `x(t_k)` (vertical jump arrows) modulated by neighbor topology.
   - Outputs variational posterior parameters `q(Z_0 | X, G) = N(μ, σ)` at `t_0`, from which initial latent graph state `Z_0 ~ q(Z_0)` is sampled.
3. **Stage 2 — Forward Continuous Coupled Graph Neural ODE Decoder**:
   - Integrates `Z(t_0..t_M) = ODESolve(f_θ(Z(t), G), Z_0, (t_0..t_M))` forward across arbitrary target query timestamps (including extrapolation `t > t_K`).
   - A lightweight `Readout Head` maps each continuous state `Z(t_m)` back to predicted multivariate waveforms `\hat{x}(t_m)`.
4. **Core Innovation — Micro Expansion of Graph-Biased ODE Vector Field `dZ/dt = f_θ(Z(t), G)`**:
   - Node states `Z(t)` (represented as 3D variate/feature cuboids across nodes) enter `Q, K, V` projections.
   - Graph Spatial (`B_sp`) and Edge (`B_edge`) matrices extracted from graph `G` are added (`⊕`) directly to scaled attention logits (`QK^T / √d + B_sp + B_edge`) before `SoftMax`, followed by `Value MatMul + Gated Residual MLP` to produce the instantaneous derivative `dZ/dt`.

## Visualization Goals
- Combine **irregular continuous-time ODE trajectories**, **concrete graph topology + spatial/edge bias matrices**, **multivariate waveforms**, and **3D node-feature cuboids** in one cohesive, uncluttered figure with a dedicated micro-panel for `f_θ(Z(t), G)`.
