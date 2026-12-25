# Visual Design & Scientific Color Guidelines

Distilled from real figures in NeurIPS, ICML, ICLR, CVPR, ICCV, MICCAI, and Nature (`[01]`–`[30]`). These guidelines serve structural clarity and scientific expression—never lock every architecture into a single aesthetic or preset palette.

## 1. Scientific Color Optimization (科研绘图配色优化)

Color must serve **scientific information encoding, structural organization, and visual hierarchy**, rather than decorative richness or uniform prettiness.

- **Avoid templated AI / Web-UI palettes**:
  - Do **not** mechanically apply Tailwind CSS / Web-UI color sets, blue-purple gradients, uniform macaron palettes, or commercial infographic styling.
  - Do **not** draw every module with the uniform "light-tinted fill + same-hue darker border" card pattern.
- **Learn color structure—not just HEX codes—from inspected reference figures**:
  - When viewing retrieved reference PNGs, study five structural properties: **(1) hue pairing**, **(2) value & saturation contrast**, **(3) color area allocation** (typically 65–85% clean white/neutral space), **(4) fill-to-stroke relationship**, and **(5) localized emphasis**.
  - Notice how top-venue papers actually style fills and strokes:
    - *Uniform dark/black stroke on calm semantic fills* (`[01] Transformer`, `[12] DeepSeek-V3`, `[14]/[15] Mamba`, `[26] Graphormer`)
    - *Borderless flat muted cards* (`[09] DiT`, `[21] MAE`, `[19] Flamingo`)
    - *Monochrome off-white modules with thin neutral borders + colored semantic wires* (`[30] AlphaFold 3`)
    - *Clean white unboxed canvas + colored trajectories/states* (`[28] Latent ODE`, `[02] U-Net`)
    - *Pure monochrome black-on-white* (`[05] ConvNeXt`, `[04] Swin macro`)
- **Maintain strict color semantics**:
  - Assign color by functional role, data modality, flow track, or architectural level.
  - Identical or equivalent module types must share one color semantic; never assign a different color to every box just to create variety.
- **Establish clear visual primary–secondary hierarchy**:
  - Balance neutral tones, primary/supporting colors, and focal accents so ordinary compute blocks (standard Linear, Norm, Embedding, frozen backbones) visually recede while the paper's core innovation(s) stand out immediately.
  - Avoid giving all elements similar lightness, saturation, and visual prominence. Secondary baselines can be muted in neutral gray or reduced opacity (`[09]`, `[11]`).
- **Avoid decorative over-styling; allow purposeful high-saturation accents**:
  - Skip gradients, drop shadows, glossy 3D bevels, and decorative tinted backgrounds that carry no structural meaning.
  - High-saturation colors **are** welcome when they have an explicit focal purpose (e.g., crimson variable labels `A, X, B, C, Y` in `[15]`, active query color tracking in `[06]`, bold focal trajectories in `[28]`, or active Top-K highlight in `[16]`).
- **Stay flexible—no global fixed palette**:
  - Do not enforce a global fixed palette or arbitrary caps on hue count, chroma, or saturation. Tailor the color strategy to each model's topology, information density, inspected references, and target publication style so visual design adapts to model structure—not vice versa.
- **Audit overall color strategy on rendered PNGs**:
  - During visual inspection, evaluate semantic consistency, primary–secondary hierarchy, color area balance, text contrast, and overall academic restraint.
  - If the figure drifts into an AI-template, Web-UI component, or commercial infographic appearance, **rethink the overall color strategy** (neutral ratio, fill/stroke grammar, container background removal) rather than tweaking individual HEX values.

## 2. Layout, Alignment & Whitespace
- **Single dominant reading axis**: Flow cleanly **left-to-right** (wide banners, double-column papers: `[04]`, `[06]`, `[22]`, `[30]`) or **bottom-to-top / top-to-bottom** (deep stacked blocks, single-column papers: `[01]`, `[05]`, `[11]`). Avoid meandering S-curves unless comparing sequential pairs (`[04]`).
- **Grid alignment & consistent spacing**: Align module centers or edges along explicit coordinate columns/rows. Maintain consistent gaps (`14–24 px` between adjacent sibling blocks; `24–40 px` between major functional panels; `16–24 px` outer canvas margin).
- **Prefer clean white canvas over stacked tinted boxes**: Only draw grouping containers when grouping clarifies structural hierarchy (`N×` repeat blocks, distinct domains like Pixel vs Latent Space, or macro-to-micro expansion frames). Even then, prefer subtle white/near-white fill with a crisp dashed or hairline border over heavy colored backdrop boxes.
- **Information density matched to page width**:
  - Single-column figure (~3.3 in / 85 mm): Target logical SVG width `520–720 px`, minimal text, clean vertical or compact nested layout (`[05]`, `[08]`, `[11]`).
  - Double-column figure (~6.8 in / 175 mm): Target logical SVG width `1000–1450 px`, supports macro + 1–2 micro expansions or zoned horizontal pipeline (`[09]`, `[12]`, `[25]`, `[30]`).

## 3. Typography & Mathematical Notation
- **Font pairing**: Use clean sans-serif (`Arial, 'Helvetica Neue', sans-serif`) for module labels and titles; use serif italic (`'Times New Roman', Georgia, serif`) or clean Unicode math symbols (`⊕`, `⊗`, `⊙`, `σ`, `γ`, `β`, `α`, `μ`, `×`, `∈`, `ℝ`) for variables, tensor shapes, and equations.
- **Minimum readable sizes** (at typical `1000–1360 px` double-column SVG width):
  - Panel titles / section headers: `13–15 px` bold.
  - Module names: `11–13 px` medium/bold.
  - Edge labels, tensor shapes, legend items: `9.5–11 px`.
  - **Hard floor**: Avoid `< 9 px` text—when shrunk to journal column width it becomes unreadable.
- **Keep labels crisp**: Prefer 1–3 word noun phrases inside boxes (`Multi-Head Attention`, `Patch Merging`, `ODE Solver`). Move dimensions (`H/4×W/4×C`) or lightweight ops (`LN`, `GELU`, `×3`) beside arrows or along a dedicated shape rail (`[04]`, `[05]`, `[24]`).

## 4. Lines, Arrows & Containers
- **Stroke hierarchy**:
  - Primary dataflow arrows: `1.5–1.9 px` dark charcoal/black (`#1A1A1A` or semantic track color), rounded orthogonal corners (`rx=5–8 px`) or smooth cubic Béziers.
  - Secondary / conditioning / feedback / zoom callouts: `1.1–1.4 px`, dashed or muted gray (`#666666`).
  - Module outlines: Match the chosen fill-to-stroke grammar (uniform `#1A1A1A`/`#333333` stroke, thin neutral `#999999` stroke, or borderless `none`—avoid reflexively matching every border to a darker shade of its fill).
- **Minimize wire crossings**: Reorder branch positions or route long skip/feedback wires cleanly along the outer perimeter (`[01]`, `[16]`, `[30]`). Never let an arrow pass through text or cut across an unrelated box label.
- **Explicit legend when encoding ≥ 3 semantics**: Place a compact legend in a natural corner or bottom strip whenever colors, line dashes, hatches, or badges encode distinct meanings (`[02]`, `[12]`, `[13]`, `[19]`).

## 5. Technical Visual Richness (Anti-Flowchart Principle)
Match visual primitives to real model semantics rather than drawing uniform rectangles:
- **Spatial feature maps** → proportional bars (`[02]`) or proportional-width stacks (`[11]`)
- **Token / patch sequences** → square token strips or numbered pills (`[03]`, `[06]`, `[13]`, `[21]`)
- **Multivariate tensors** → 3D segmented cuboids with labeled axes (`[25]`)
- **Time series** → actual 1D waveforms or folded 2D strips (`[23]`, `[24]`, `[25]`)
- **Graphs** → concrete 4–6 node graphs + pairwise/edge matrices (`[26]`)
- **Attention / similarity** → heatmaps, mask grids, or diagonal similarity matrices (`[18]`, `[20]`, `[25]`)
- **MoE routing** → mini probability bar charts + active/inactive expert contrast (`[12]`, `[16]`)
- **Continuous dynamics** → irregular time axes + wavy ODE curves + vertical discrete jumps (`[28]`)
- **Projections / encoders** → tapering trapezoids (`[08]`, `[14]`, `[18]`, `[29]`)
