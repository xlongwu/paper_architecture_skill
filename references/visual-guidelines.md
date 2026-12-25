# Visual Design Guidelines for Academic Architecture Diagrams

These guidelines distill high-impact visual standards from NeurIPS, ICML, ICLR, CVPR, ICCV, and Nature figures (`[01]`–`[30]`). They exist to elevate clarity and structural fidelity—never to lock every figure into one look.

## 1. Visual Hierarchy & Restraint
- **Reserve emphasis for the contribution**: Keep boilerplate modules (standard projections, embeddings, frozen encoders, baseline variants) in calm low-saturation neutrals (`#F4F5F7`, `#EFEFEF`, or faded opacity as in `[09]`, `[30]`). Assign vivid or distinct fills to the core innovation, active paths, or semantic modalities.
- **Two high-performing editorial modes**:
  1. **Semantic pastel fills** (`[01]`, `[09]`, `[12]`): Each functional role (Attention, FFN, Norm, Conditioning, Routing) owns one consistent soft pastel hue; keep total distinct hues ≤ 5–6.
  2. **Nature monochrome-module + colored-wire mode** (`[30]`): Keep all compute boxes calm off-white (`#F4F5F7`) and shift semantic color exclusively onto dataflow wires and tiny tensor swatch icons—ideal for dense multi-stage pipelines.
- **Avoid decorative clutter**: Skip drop shadows, heavy 3D bevels, glossy gradients, and saturated neon backgrounds. Use isometric 3D cuboids (`[25]`), offset stacked cards (`[12]`, `[17]`, `[23]`), or subtle vector-field backgrounds (`[27]`) **only** when they carry technical semantics (tensor axes, multi-head/k-branch multiplicity, continuous dynamics).

## 2. Layout, Alignment & Whitespace
- **Single dominant reading axis**: Flow cleanly **left-to-right** (wide banners, double-column papers: `[04]`, `[06]`, `[22]`, `[30]`) or **bottom-to-top / top-to-bottom** (deep stacked blocks, single-column papers: `[01]`, `[05]`, `[11]`). Avoid meandering S-curves unless comparing sequential pairs (`[04]`).
- **Grid alignment & consistent spacing**: Align module centers or edges along explicit coordinate columns/rows. Maintain consistent gaps (`14–24 px` between adjacent sibling blocks; `24–40 px` between major functional panels; `16–24 px` outer canvas margin).
- **Information density matched to page width**:
  - Single-column figure (~3.3 in / 85 mm): Target logical SVG width `520–720 px`, minimal text, clean vertical or compact nested layout (`[05]`, `[08]`, `[11]`).
  - Double-column figure (~6.8 in / 175 mm): Target logical SVG width `1000–1450 px`, supports macro + 1–2 micro expansions or zoned horizontal pipeline (`[09]`, `[12]`, `[25]`, `[30]`).

## 3. Typography & Mathematical Notation
- **Font pairing**: Use clean sans-serif (`Arial, 'Helvetica Neue', sans-serif`) for module labels and titles; use serif italic (`'Times New Roman', Georgia, serif`) or Unicode math symbols (`⊕`, `⊗`, `⊙`, `σ`, `γ`, `β`, `α`, `μ`, `×`, `∈`, `ℝ`) for variables, tensor shapes, and equations.
- **Minimum readable sizes** (at typical `1000–1300 px` double-column SVG width):
  - Panel titles / section headers: `13–15 px` bold.
  - Module names: `11–13 px` medium/bold.
  - Edge labels, tensor shapes, legend items: `9.5–11 px`.
  - **Hard floor**: Avoid `< 9 px` text—when shrunk to journal column width it becomes unreadable.
- **Keep labels crisp**: Prefer 1–3 word noun phrases inside boxes (`Multi-Head Attention`, `Patch Merging`, `ODE Solver`). Move dimensions (`H/4×W/4×C`) or lightweight ops (`LN`, `GELU`, `×3`) beside arrows or along a dedicated shape rail (`[04]`, `[05]`, `[24]`).

## 4. Lines, Arrows & Containers
- **Stroke hierarchy**:
  - Primary dataflow arrows: `1.6–2.0 px` dark slate/black (`#1E293B`), rounded orthogonal corners (`rx=5–8 px`) or smooth cubic Béziers.
  - Secondary / conditioning / feedback / zoom callouts: `1.2–1.5 px`, often dashed (`stroke-dasharray="5,3.5"`) or colored (`[08]`, `[12]`, `[30]`).
  - Module outlines: `1.2–1.6 px` (or borderless flat pastel cards as in `[09]`).
  - Grouping containers: `1.2–1.5 px` dashed (`stroke-dasharray="6,4"`) with very pale tint (`#F8FAFC`) or transparent fill.
- **Minimize wire crossings**: Reorder branch positions or route long skip/feedback wires cleanly along the outer perimeter (`[01]`, `[16]`, `[30]`). Never let an arrow pass through text or cut across an unrelated box label.
- **Explicit legend when encoding ≥ 3 semantics**: Place a compact legend in a natural corner or bottom strip whenever colors, line dashes, hatches, or badges encode distinct meanings (e.g., frozen vs trainable `[19]`, cached KV `[12]`, op-arrow types `[02]`, token modalities `[13]`).

## 5. Technical Visual Richness (Anti-Flowchart Principle)
Never flatten every architecture into identical monochrome rectangles + straight arrows. Match visual primitives to data semantics:
- **Spatial feature maps** → proportional bars (`[02]`) or 3D feature slabs
- **Token / patch sequences** → color-coded square strips or numbered pills (`[03]`, `[06]`, `[13]`, `[21]`)
- **Multivariate tensors** → 3D segmented cuboids with labeled axes (`[25]`)
- **Time series** → actual 1D waveforms or folded 2D strips (`[23]`, `[24]`, `[25]`)
- **Graphs** → concrete 4–6 node graphs + pairwise/edge matrices (`[26]`)
- **Attention / similarity** → heatmaps, mask grids, or diagonal similarity matrices (`[18]`, `[20]`, `[25]`)
- **MoE routing** → mini probability bar charts + active/inactive expert contrast (`[12]`, `[16]`)
- **Continuous dynamics** → irregular time axes + wavy ODE curves + vertical discrete jumps (`[28]`)
- **Projections / encoders** → tapering trapezoids (`[08]`, `[14]`, `[18]`, `[29]`)
