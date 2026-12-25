---
name: paper-architecture
description: >-
  Design and draw publication-grade deep learning model architecture diagrams from
  natural-language descriptions, paper Methods sections, PyTorch/TensorFlow/JAX code,
  configs, sketches, or existing figures. Retrieves and inspects curated reference
  architecture figures (30 top-venue papers), transfers composable visual design patterns,
  generates editable vector diagrams (SVG + PDF + PNG + source script), and iterates
  through mandatory visual inspection. Use for 模型架构图、网络结构图、论文方法图、
  architecture diagram, system overview figure, or upgrading a rough architecture sketch.
---

# paper-architecture

Generate original, publication-grade model architecture figures grounded in real model structure and informed by a curated 30-paper reference library (`references/reference-index.json`).

## When to Use
- Drawing a new model architecture or system overview figure from a paper Methods section, Markdown doc, model code (PyTorch / TensorFlow / JAX), config file, or natural-language description.
- Upgrading a rough sketch or an existing architecture diagram to top-venue publication quality (NeurIPS, ICML, ICLR, CVPR, ICCV, Nature).
- Expanding specific novel modules (e.g., attention, MoE routing, diffusion modulation, GNN encodings, continuous ODE dynamics) alongside a macro pipeline.

Do **not** use for experimental result plots (bar/line/scatter charts) or statistical tables.

## Core Principles
1. **Truthful to the model**: Represent actual inputs, outputs, compute modules, dataflow, tensor semantics, and core innovations. Never fabricate modules, connections, or equations; flag genuine structural ambiguities explicitly.
2. **Design transfer, not template cloning**: Retrieve 2–5 complementary references and **actually view their PNGs** before designing. Combine strong elements across different papers (e.g., macro layout from one, graph/matrix visual from another, color restraint from a third) into an original figure tailored to the target model.
3. **Technical richness over generic flowcharts**: Use domain-meaningful primitives (proportional feature bars, 3D cuboids, waveforms, token strips, graphs, attention heatmaps/masks, router histograms, trapezoids, continuous ODE curves) instead of uniform rectangles and straight arrows.
4. **Scientific color strategy, never AI/Web-UI templates**: Avoid Tailwind CSS / Web-UI palettes, blue-purple gradients, uniform macaron colors, or giving every module a uniform light-fill + same-hue dark border. Derive color area ratio, value/saturation contrast, fill-to-stroke relationship, and localized emphasis from the inspected reference figures so visual weight matches structural importance.
5. **Mandatory visual verification**: Never deliver uninspected SVG/TikZ code. Always run static validation, render to PNG, **view the PNG directly**, and iterate until zero overlaps, clipping, routing flaws, or AI-template styling remain.

## Progressive Resource Map (Load On Demand Only)

Do **not** load all 30 reference figures or every reference doc on every run. Load only what the current step requires:

| Need | Resource to Read / Run |
|---|---|
| Parsing code, Methods, configs, or sketches into a clean spec | `references/architecture-semantics.md` |
| Searching the 30-figure library by architecture, flow, or visual element | Run `scripts/search_references.py` (reads `references/reference-index.json`) |
| Composing cross-model layout & visual patterns | `references/design-patterns.md` (load matching pattern sections) |
| Visual hierarchy, scientific color strategy, typography & anti-flowchart guidance | `references/visual-guidelines.md` |
| Non-prescriptive paper color strategies (fill/stroke & area ratios) | `assets/palettes/academic-palettes.json` |
| Optional Python SVG primitives (composable, non-rigid) | `assets/components/svg_primitives.py` |
| Static geometry check + PNG/PDF rendering | `scripts/validate_diagram.py`, `scripts/render_preview.py` |
| Final delivery rubric | `references/quality-checklist.md` |

---

## Six-Stage Workflow

### Stage 1: Model Understanding
Read the user's input (Methods text, code, config, sketch, or combination). If inputs are dense or code-heavy, consult `references/architecture-semantics.md`.
Extract a concise structural spec before designing:
- Inputs/outputs and their concrete data forms (images, waveforms, graphs, tokens, latents) + key shapes.
- Macro stages and dominant flow direction.
- **1–3 core innovations** that deserve visual spotlighting or zoomed micro-expansion.
- Parallel branches, residual/skip links, fusion operators (`+`, `×`, `Concat`, `Cross-Attn`), conditioning signals, frozen vs trainable parts, and train/inference or cyclic loops.
- Any missing/ambiguous critical connections (confirm with user or mark clearly; never invent).

### Stage 2: Reference Retrieval & Visual Inspection
Run `scripts/search_references.py` using either a holistic query or multi-facet search for hybrid models:
```bash
# Single-family or general search
python <skill_dir>/scripts/search_references.py --query "<architecture + flow + elements>" --top 4

# Hybrid model (e.g., GNN + Time Series + Neural ODE): retrieves complementary refs across facets
python <skill_dir>/scripts/search_references.py --facets "<facet 1>" "<facet 2>" "<facet 3>" --top 4
```
Select **2–5 complementary references** and **open their PNG files directly** via `read_file`. Note specifically which element you are borrowing from each (e.g., macro layout from `[A]`, micro callout framing from `[B]`, tensor/graph primitive from `[C]`, color restraint from `[D]`).

### Stage 3: Architecture Diagram Design
Consult relevant sections of `references/design-patterns.md`, `references/visual-guidelines.md`, and `assets/palettes/academic-palettes.json` as needed. Decide:
- **Canvas size & aspect ratio**: Single-column (`~560–720 px` wide) vs double-column (`~1050–1420 px` wide).
- **Macro layout & expansion strategy**: Horizontal pipeline, vertical stack, U-shape, split-panel macro+micro, macro-left + dual-micro right, or hub-and-spoke.
- **Scientific color & visual encodings**: Design a model-specific color strategy informed by the inspected reference PNGs—decide neutral-vs-accent area ratio, fill-to-stroke relationship (e.g., uniform dark/black stroke, borderless flat fills, or monochrome boxes + colored wires), and semantic roles so ordinary layers visually recede and core innovations stand out. Do not force the model into a preset palette or uniform tinted-card styling.
- **Coordinate plan**: Lay out major panel bounding boxes and wire channels on paper/comments before writing drawing code to prevent collisions and wire crossings.

### Stage 4: Vector Drawing
Choose the most appropriate editable vector medium for the task and user preference:
- **Default (recommended)**: Reproducible Python script generating clean, semantic native **SVG** (optionally importing `assets/components/svg_primitives.py` for common primitives while adding custom raw SVG wherever the model needs bespoke visuals).
- **Alternatives when requested or better suited**: Direct hand-authored SVG, TikZ (`.tex` compiled via `xelatex`/`pdflatex`), or draw.io XML (`.drawio`).

Keep coordinates parameterized in the generator script so layout adjustments during Stage 6 take seconds.

### Stage 5: Validation & Mandatory Visual Inspection
1. Run static SVG geometry validation:
   ```bash
   python <skill_dir>/scripts/validate_diagram.py <output.svg>
   ```
2. Render high-DPI PNG preview and publication-ready vector PDF:
   ```bash
   python <skill_dir>/scripts/render_preview.py <output.svg> --all --scale 2.5
   ```
3. **Inspect `<output.png>` directly with `read_file`** against `references/quality-checklist.md`. Check:
   - Structural faithfulness (zero missing/wrong arrows or invented modules).
   - Zero text-box overflow, label-wire collisions, clipped edges, or cramped spacing.
   - Clean arrow terminations, minimal crossings, balanced whitespace, and print-scale legibility.
   - Authentic academic color aesthetic: verify color semantics, visual hierarchy, color area ratio, and text contrast; if the figure looks like an AI template, Web-UI dashboard, or commercial infographic, rethink the overall color strategy rather than swapping individual HEX values.

### Stage 6: Iterative Refinement & Delivery
Fix every defect spotted during Stage 5 in the source script/SVG, re-run validation + `render_preview.py --all`, and visually re-verify the updated PNG.

#### Default Deliverables
Unless the user specifies otherwise, deliver:
1. `<name>.svg` — Editable vector master.
2. `<name>.pdf` — Exact-size vector PDF ready for LaTeX/Word manuscripts.
3. `<name>.png` — High-DPI preview raster (visually verified).
4. `generate_<name>.py` (or `.tex` / `.drawio`) — Reproducible source script.
5. Brief summary noting: selected reference figures & borrowed design elements, structural assumptions (if any), and visual check results.
