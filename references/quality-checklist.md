# Architecture Diagram Quality Checklist

Every diagram MUST pass both **automated SVG validation** and **direct visual inspection of the rendered PNG** before delivery.

## Stage A: Automated Static Check (`validate_diagram.py`)
Run: `python <skill_dir>/scripts/validate_diagram.py <diagram.svg>`
- [ ] Zero XML parse errors, duplicate IDs, or broken `url(#...)` marker/pattern references.
- [ ] Explicit `width`, `height`, and `viewBox` attributes match canvas bounds.
- [ ] No shapes or text elements clipped outside `viewBox`.
- [ ] No text smaller than `8.5–9 px` at standard double-column width.
- [ ] Zero unresolved text-overflow warnings inside boxes (or visually verified clean in PNG).

## Stage B: Mandatory Visual Inspection (Read the Rendered PNG)
Render via `render_preview.py --all` and inspect the `.png` directly using `read_file`:

### 1. Structural & Scientific Accuracy
- [ ] Every module, arrow, skip connection, conditioning bus, and loop matches the verified model specification—no hallucinated blocks or missing connections.
- [ ] Arrow directions unambiguously reflect real forward/reverse/feedback dataflow.
- [ ] Macro overview and micro zoomed expansion(s) use **identical names, symbols, and colors** for the expanded module and its inputs/outputs.
- [ ] Core innovation(s) visually dominate over boilerplate components.

### 2. Layout, Routing & Spacing
- [ ] Dominant reading direction is immediately obvious within 2 seconds.
- [ ] Zero text overlapping boxes, arrows, borders, or other labels.
- [ ] Arrowheads touch target boundaries cleanly (neither floating far away nor stabbing into text).
- [ ] Minimal wire crossings; long skips/loops route cleanly outside dense module cores.
- [ ] Balanced whitespace and margins on all four sides (no lopsided empty corner or cramped edge).

### 3. Visual Semantics & Publication Polish
- [ ] Visual primitives reflect real technical semantics (waveforms, cuboids, graphs, matrices, trapezoids, token strips, histograms)—not monotonous uniform rectangles.
- [ ] Color coding is semantically consistent, harmonious, low-saturation, and explained via a compact legend whenever ≥ 3 visual encodings are used.
- [ ] Typography is crisp, aligned, and remains legible if scaled down to ~50% (journal column print size).
- [ ] Both `.svg` (editable source) and `.pdf` (vector for LaTeX/Word) + `.png` (high-DPI preview) are generated and verified.

## Stage C: Iteration Rule
If **any** item in Stage B fails (even a minor label squeeze, crooked wire, arrow touching text, or imbalanced panel), edit the SVG / generator script, re-render PNG & PDF, and re-inspect the PNG until clean. Do not declare completion on uninspected output.
