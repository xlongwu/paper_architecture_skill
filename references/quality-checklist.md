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

### 3. Scientific Color Strategy & Anti-Template Audit
- [ ] **No AI / Web-UI template look**: Does NOT rely on Tailwind/Web-UI palettes, blue-purple gradients, uniform macaron boxes, or identical light-fill + same-hue-dark-stroke cards everywhere.
- [ ] **Clear visual hierarchy**: Ordinary compute blocks recede in calm neutrals/muted tones; core innovation(s) stand out via deliberate contrast, stroke weight, or localized accent color—elements do NOT all compete at the same lightness and saturation.
- [ ] **Color semantics & area balance**: Identical module/data types share consistent color meaning; whitespace and neutral tones dominate the canvas area; no gratuitous tinted backdrop boxes, gradients, or shadows.
- [ ] **High text contrast & print legibility**: All labels remain sharp and readable when scaled down to ~50% (journal column width) and in grayscale print.
- [ ] **Compact legend** present whenever ≥ 3 visual encodings (colors, dashes, hatches, badges) are used.

### 4. Technical Visual Richness & Deliverables
- [ ] Visual primitives reflect real technical semantics (waveforms, cuboids, graphs, matrices, trapezoids, token strips, histograms)—not monotonous uniform rectangles.
- [ ] `.svg` (editable source), `.pdf` (exact-size vector), and `.png` (high-DPI preview) are all generated and verified.

## Stage C: Iteration Rule
- If any layout, routing, or text defect appears, edit the source script/SVG, re-render PNG & PDF, and re-inspect the PNG.
- **Color-strategy reset rule**: If the rendered PNG looks like an AI template, web dashboard, or commercial infographic, **redesign the overall color strategy** (fill-to-stroke grammar, neutral area ratio, focal contrast) rather than merely swapping one or two HEX codes.
