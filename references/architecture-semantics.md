# Model Architecture Understanding & Abstraction Protocol

Before selecting references or drawing a single box, extract an **evidence-grounded structural specification** from the user's source materials.

## 1. Input-Specific Extraction Strategy

| Input Type | What to Extract | What to Filter Out (Boilerplate) |
|---|---|---|
| **Paper Methods / Markdown** | Problem formulation, stage hierarchy, novel modules, equations (fusion, gating, loss/conditioning), tensor dimensions, train vs inference behavior. | Standard optimizer hyperparameters, dataset preprocessing boilerplate, ablation table numbers unless contrasting variants. |
| **PyTorch / JAX / TF Code** | `nn.Module` hierarchy, `forward()` control flow, branch splits/merges (`torch.cat`, `+`, cross-attn), shape transforms (`view`/`rearrange`/`einsum`), repeated `nn.ModuleList` depth (`N×`), frozen `requires_grad=False` backbones, conditioning args (`t`, `cond`, `edge_index`). | `dropout`, `contiguous()`, `dtype` casts, logging/assert statements, device transfers, helper wrappers that do not alter computation semantics. |
| **Model Config (YAML/JSON)** | Layer counts (`num_layers`), hidden dims, multi-scale strides/channels, MoE expert counts (`num_experts`, `top_k`), hybrid layer interleaving schedules. | Training batch size, lr scheduler, checkpoint paths, distributed sharding flags. |
| **User Sketch / Existing Figure** | Intended topology, reading direction, grouping boundaries, user's naming conventions, and pain points to improve visually while preserving factual connectivity. | Accidental misalignment, uneven spacing, or low-level visual artifacts in the draft. |
| **Natural Language Description** | Core architectural story, inputs/outputs, named novel blocks, key dataflow dependencies. | Ambiguous omissions (flag explicitly instead of inventing!). |

## 2. Mandatory Structural Spec (Internal Checklist Before Designing)

Summarize these 8 items before retrieving references:
1. **Inputs & Outputs**: Modality, concrete representation (image grid, waveform, graph $G=(V,E)$, token sequence, latent $z_t$), and shape if provided.
2. **Macro Stages & Reading Order**: Major sequential or parallel phases (e.g., Encoder → Fusion → Dynamics → Decoder).
3. **Core Innovation(s) (1–3 items)**: Which exact module(s) deserve visual emphasis or zoomed micro-expansion?
4. **Dataflow & Interactions**: Serial paths, parallel branches, skip/residual connections, cross-attention, fusion operators (`+`, `×`, `Concat`, `Gate`).
5. **Conditioning & Auxiliary Signals**: Timestep $t$, text/prompt embeddings, graph adjacency/edge attributes, external retrieval, frozen vs trainable weights.
6. **Tensor Shape / Axis Semantics**: Key shape transitions (e.g., $B \times C \times H \times W$ or $N \times T \times D$) or axis inversions worth annotating.
7. **Train vs Inference / Iterative Loops**: Masked tokens, contrastive loss, KV caching, recycling, or multi-step diffusion/ODE rollouts—only when actually present in the model.
8. **Uncertainties / Gaps**: Any missing connection, unverified block internal, or unspecified fusion rule.

## 3. Fidelity & Abstraction Rules
- **Zero fabrication**: Never invent layers, attention heads, MoE routers, skip connections, or equations not supported by the user's input.
- **Explicit uncertainty handling**:
  - If a minor detail (e.g., exact hidden dim `D=768` or exact `N×` count) is omitted, use generic accurate symbols (`D`, `N×`) or omit the number rather than fabricating one.
  - If a core structural link (e.g., whether two branches merge via addition, concatenation, or cross-attention) is genuinely ambiguous and alters the diagram's meaning, ask the user concisely or clearly mark the assumption in your delivery note.
- **Right level of abstraction**: A paper architecture figure explains **how the model thinks**, not a raw ONNX/TorchViz node dump. Collapse repetitive linear/norm/activation triplets inside non-novel sub-blocks into a clean named module (e.g., `ResBlock`, `Image Encoder`), while expanding the paper's novel module(s) in full mathematical clarity.
