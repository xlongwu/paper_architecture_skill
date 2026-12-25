# `paper-architecture` — Academic Model Architecture Diagram Skill

An Agent Skill for designing and drawing publication-grade deep learning model architecture diagrams from natural-language descriptions, paper Methods sections, PyTorch/TensorFlow/JAX code, model configs, or rough sketches.

Grounded in a visually analyzed **30-paper reference library** (NeurIPS, ICML, ICLR, CVPR, ICCV, ECCV, MICCAI, Nature, JMLR), `paper-architecture` retrieves complementary reference figures, transfers composable visual design patterns across papers, generates editable vector diagrams (**SVG + PDF + PNG + reproducible Python script**), and enforces a mandatory render-and-inspect visual verification loop.

---

## Showcase Examples (Generated & Visually Verified)

### 1. Multi-Branch Multi-Scale Feature Extraction & Fusion (`MS²F-Net`)
Horizontal dual-branch spatial/frequency pyramid with proportional resolution bars, fused skip concatenations, and zoomed `CSGF` micro-expansion (transferring visual grammar from U-Net, Swin Transformer, ControlNet, and TimesNet).

![MS2F-Net Architecture](examples/case1_multiscale_fusion/ms2f_net.png)

### 2. Adaptive Sparse-MoE Diffusion Transformer (`RouteDiT`)
Macro-left + dual-micro-right composition contrasting always-active Shared Experts, Top-2 active vs idle Routed Experts with a gating probability histogram, and an `adaLN-Zero` modulation bus (transferring from DeepSeek-V3, DiT, Switch Transformer, and MMDiT).

![RouteDiT Architecture](examples/case2_moe_diffusion_dit/routedit.png)

### 3. Hybrid GNN + Irregular Time Series + Continuous Neural ODE (`ST-GraphODE`)
Two-tier scientific dynamics figure combining bidirectional irregular-tick ODE-RNN / `ODESolve` trajectories with a micro-expanded Graph-Biased ODE Vector Field (`3D` node cuboids, concrete 5-node topology graph, `5×5` spatial/edge bias matrices, and quiver derivative cue; transferring from Latent ODE, Graphormer, iTransformer, Neural ODE, and AlphaFold 3).

![ST-GraphODE Architecture](examples/case3_graph_ts_ode/st_graphode.png)

---

## Directory Structure

```text
paper_architecture_skill/
├── SKILL.md                          # Progressive-disclosure Agent Skill entry point
├── agents/
│   └── openai.yaml                   # Agent interface metadata
├── references/
│   ├── reference-index.json          # Visually verified index of 30 reference figures
│   ├── design-patterns.md            # 12 composable cross-model visual design patterns
│   ├── visual-guidelines.md          # Publication typography, color, layout & anti-flowchart rules
│   ├── architecture-semantics.md     # Extracting faithful specs from Methods, code, configs, sketches
│   └── quality-checklist.md          # Static geometry + rendered PNG inspection gate
├── assets/
│   ├── components/
│   │   └── svg_primitives.py         # Composable, zero-dependency Python SVG primitives
│   └── palettes/
│       └── academic-palettes.json    # 6 academic color palettes distilled from the 30 figures
├── scripts/
│   ├── search_references.py          # Single-query & multi-facet hybrid reference retrieval
│   ├── render_preview.py             # SVG -> high-DPI PNG + exact-size vector PDF renderer
│   └── validate_diagram.py           # Static XML, viewBox, font-size & text-overflow checker
├── examples/                         # 3 end-to-end verified benchmark cases (SVG/PDF/PNG/scripts)
└── README.md
```

---

## Reference Figure Library Setup

To respect original paper copyrights, third-party paper figure PNGs are **not redistributed** in this repository. Instead, `references/reference-index.json` stores visually verified metadata, design-transfer notes, and direct arXiv / publisher source URLs for all 30 reference figures.

To point `search_references.py` to your local figure library:
- Place your reference figures under `assets/reference-figures/figures/` (matching `image_path` entries in `references/reference-index.json`), **or**
- Set the environment variable `PAPER_ARCH_REF_ROOT=/path/to/your/architecture-30`.

---

## Utility Scripts

### 1. Retrieve Complementary Reference Figures
```bash
# General query
python scripts/search_references.py --query "multi-scale encoder decoder skip fusion" --top 4

# Multi-facet retrieval for hybrid models
python scripts/search_references.py --facets "graph attention" "time series variate" "neural ode continuous" --top 4

# List all 30 indexed references
python scripts/search_references.py --list-all
```

### 2. Validate SVG Structure & Geometry
```bash
python scripts/validate_diagram.py path/to/diagram.svg
```

### 3. Render High-DPI PNG & Exact-Size Vector PDF
Auto-detects headless Edge/Chrome, CairoSVG, or Inkscape:
```bash
python scripts/render_preview.py path/to/diagram.svg --all --scale 2.5
```

---

## Extending the Reference Library
1. Add your new reference figure PNG under your local reference folder (e.g. `figures/31_MyModel_Fig2.png`).
2. Inspect the image visually and append one structured JSON entry to `references/reference-index.json`.
3. Link its ID to the matching section (or add a new pattern) in `references/design-patterns.md`.
4. Verify with `python scripts/search_references.py --list-all`.
