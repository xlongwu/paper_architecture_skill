# Case 2 Quality Check Report: RouteDiT

- **Deliverables**: `routedit.svg`, `routedit.pdf`, `routedit.png`, `generate_routedit.py`
- **Static SVG Validation (`validate_diagram.py`)**: `PASS (0 errors, 0 warnings)` — 60 rects, 55 paths, 24 circles, 93 text nodes, explicit `1340×760` viewBox.
- **Visual Inspection Iterations**: 3 passes
  - *Pass 1 findings*: Multi-line `Scaled Dot-Product Attention` box overlapped its `H Heads` sublabel (fixed globally in `svg_primitives.py`); residual wire crossed `Token u_i`; `E_6` aggregation wire and `To MoE` magenta wire cut across other modules; macro `RouteDiT Block` top `⊕` touched the dashed frame.
  - *Pass 2 findings*: One stray duplicate residual wire still touched the Panel (a) title; `Top-2` label sat close to the purple conditioning arrow.
  - *Pass 3 verification*: Clean single residual path routed cleanly beneath `Scale (α₂)` into the bottom of `⊕`; `Top-2 Gating` legend neatly positioned right of the router histogram; zero overlaps across macro column and both micro panels.
- **Result**: PASS — Crisp macro-left + dual-micro-right layout clearly contrasting shared vs Top-2 active vs idle experts alongside the adaLN-Zero conditioning bus.
