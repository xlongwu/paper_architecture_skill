#!/usr/bin/env python3
"""Retrieve complementary architecture reference figures from reference-index.json.

Supports both holistic keyword/facet matching and multi-aspect search for hybrid models
(e.g., querying graph + time-series + continuous-ode simultaneously to get 2-5 diverse references).

Examples:
  python search_references.py --query "multi-scale fusion encoder decoder skip" --top 4
  python search_references.py --facets "graph attention" "time series variate" "neural ode continuous" --top 5
  python search_references.py --category moe diffusion --element router-mini-barchart --top 4
  python search_references.py --list-all
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple


DEFAULT_INDEX = Path(__file__).resolve().parent.parent / "references" / "reference-index.json"

# Lightweight synonym / concept expansion for architectural terms (English & Chinese)
SYNONYMS: Dict[str, List[str]] = {
    "transformer": ["attention", "mha", "self-attention", "pre-norm", "block"],
    "注意力": ["attention", "mha", "cross-attention", "matrix", "heatmap"],
    "多尺度": ["multi-scale", "hierarchical", "pyramid", "u-net", "stage", "resolution"],
    "多分支": ["parallel", "dual-stream", "multi-branch", "fusion", "branch", "multi-encoder"],
    "融合": ["fusion", "concat", "cross-attention", "aggregation", "bridge"],
    "编码器": ["encoder", "encoder-decoder", "backbone"],
    "解码器": ["decoder", "encoder-decoder", "unpatch", "head"],
    "残差": ["residual", "skip", "shortcut", "plus-operator"],
    "跳连": ["skip-connection", "residual", "u-net"],
    "扩散": ["diffusion", "denoising", "latent", "dit", "ddpm", "mmdit", "flow"],
    "条件": ["conditioning", "adaln", "cross-attention", "controlnet", "modulation", "prompt"],
    "专家": ["moe", "expert", "router", "sparse", "switch", "deepseek"],
    "路由": ["router", "moe", "sparse-routing", "top-1", "top-k"],
    "状态空间": ["ssm", "mamba", "gating", "linear-attention", "state-space"],
    "时序": ["time-series", "temporal", "waveform", "patch", "variate", "period", "irregular"],
    "时间序列": ["time-series", "temporal", "waveform", "patch", "variate", "period"],
    "图网络": ["gnn", "graph", "node", "edge", "spatial", "centrality", "graphormer"],
    "图神经网络": ["gnn", "graph", "node", "edge", "spatial", "graphormer"],
    "动力学": ["ode", "continuous-dynamics", "trajectory", "vector-field", "latent-ode", "neural-ode"],
    "连续": ["continuous", "ode", "trajectory", "irregular", "neural-ode"],
    "多模态": ["multimodal", "vlm", "cross-modal", "dual-stream", "clip", "flamingo", "blip", "omni"],
    "冻结": ["frozen", "padlock", "snowflake", "trainable", "adapter", "controlnet"],
    "局部展开": ["macro-micro", "inset", "callout", "zoom", "expansion"],
    "局部放大": ["macro-micro", "inset", "callout", "zoom", "expansion"],
    "对比": ["comparison", "ablation", "side-by-side", "variant", "contrastive"],
    "掩码": ["mask", "masked", "mae", "attention-mask", "self-supervised"],
    "世界模型": ["world-model", "rl", "dreamer", "rollout", "imagination", "discrete-latent"],
    "科学": ["ai4science", "biomolecular", "alphafold", "pairformer", "recycling", "nature"],
    "gnn": ["graph", "node", "edge", "graphormer", "spatial", "centrality"],
    "moe": ["expert", "router", "sparse", "switch", "deepseek"],
    "ode": ["continuous-dynamics", "neural-ode", "latent-ode", "trajectory", "vector-field"],
    "ssm": ["mamba", "gated", "deltanet", "state-space", "linear-attention"],
    "vit": ["patch", "token", "vision", "transformer"],
    "unet": ["u-net", "multi-scale", "skip-connection", "hourglass"],
    "u-net": ["unet", "multi-scale", "skip-connection", "hourglass"],
    "dit": ["diffusion", "adaln", "modulation", "transformer"],
    "cnn": ["conv", "u-net", "convnext", "multi-scale", "feature-bar"],
}


def tokenize(text: str) -> List[str]:
    if not text:
        return []
    raw = re.findall(r"[a-zA-Z0-9][a-zA-Z0-9\-\+]*|[\u4e00-\u9fff]+", text.lower())
    tokens: List[str] = []
    for tok in raw:
        tokens.append(tok)
        if tok in SYNONYMS:
            tokens.extend(SYNONYMS[tok])
        # Also check Chinese substrings against SYNONYMS
        if re.search(r"[\u4e00-\u9fff]", tok):
            for k, vals in SYNONYMS.items():
                if k in tok and k != tok:
                    tokens.extend(vals)
    return list(dict.fromkeys(tokens))


def resolve_image_path(entry: Dict[str, Any], library_root: str) -> Path:
    root_raw = os.environ.get("PAPER_ARCH_REF_ROOT") or library_root
    root = Path(root_raw)
    if not root.is_absolute():
        root = Path(__file__).resolve().parent.parent / root
    return root / entry["image_path"]


def score_figure(
    fig: Dict[str, Any],
    query_tokens: Sequence[str],
    categories: Sequence[str],
    layouts: Sequence[str],
    elements: Sequence[str],
    styles: Sequence[str],
) -> Tuple[float, List[str]]:
    score = 0.0
    reasons: List[str] = []

    cat_text = " ".join(fig.get("architecture_category", [])).lower()
    mech_text = " ".join(fig.get("structural_mechanisms", [])).lower()
    elem_text = " ".join(fig.get("graphic_elements", [])).lower()
    layout_text = (fig.get("layout_type", "") + " " + fig.get("flow_direction", "")).lower()
    style_text = " ".join(fig.get("visual_style_tags", [])).lower()
    body_text = " ".join([
        fig.get("model", ""),
        fig.get("paper_title", ""),
        fig.get("suitable_for", ""),
        fig.get("color_coding", ""),
        " ".join(fig.get("best_transferable_features", [])),
    ]).lower()

    model_lower = fig.get("model", "").lower()
    matched_hits: List[str] = []
    for tok in query_tokens:
        if len(tok) < 2:
            continue
        hit = False
        if tok == model_lower or (len(tok) >= 3 and tok in model_lower):
            score += 6.0
            hit = True
        if tok in cat_text:
            score += 3.5
            hit = True
        if tok in mech_text:
            score += 3.5
            hit = True
        if tok in elem_text:
            score += 2.5
            hit = True
        if tok in layout_text:
            score += 2.0
            hit = True
        if tok in style_text:
            score += 1.5
            hit = True
        if tok in body_text:
            score += 1.2
            hit = True
        if hit:
            matched_hits.append(tok)

    for c in categories:
        if c.lower() in cat_text or c.lower() in mech_text:
            score += 5.0
            reasons.append(f"category:{c}")
    for l in layouts:
        if l.lower() in layout_text:
            score += 4.5
            reasons.append(f"layout:{l}")
    for e in elements:
        if e.lower() in elem_text:
            score += 4.5
            reasons.append(f"element:{e}")
    for s in styles:
        if s.lower() in style_text:
            score += 3.5
            reasons.append(f"style:{s}")

    if matched_hits:
        reasons.append("matched:" + ",".join(matched_hits[:8]))
    return score, reasons


def search_multi_facet(
    figures: List[Dict[str, Any]],
    facets: Sequence[str],
    top_k: int,
) -> List[Tuple[Dict[str, Any], float, List[str]]]:
    """Select complementary figures covering distinct facets of a hybrid architecture."""
    selected: Dict[str, Tuple[Dict[str, Any], float, List[str]]] = {}
    # First pick the strongest distinct figure per facet
    for facet in facets:
        ftoks = tokenize(facet)
        ranked = []
        for fig in figures:
            sc, reasons = score_figure(fig, ftoks, [], [], [], [])
            if sc > 0:
                ranked.append((fig, sc, [f"facet({facet})"] + reasons))
        ranked.sort(key=lambda x: x[1], reverse=True)
        picked = 0
        for fig, sc, reasons in ranked:
            fid = fig["id"]
            if fid not in selected:
                selected[fid] = (fig, sc, reasons)
                picked += 1
                if picked >= max(1, top_k // max(1, len(facets))):
                    break
            else:
                # Boost figure that satisfies multiple facets
                old_fig, old_sc, old_r = selected[fid]
                selected[fid] = (old_fig, old_sc + sc * 0.5, old_r + reasons)

    # Fill remaining slots with combined query score
    all_toks = tokenize(" ".join(facets))
    combined = []
    for fig in figures:
        sc, reasons = score_figure(fig, all_toks, [], [], [], [])
        combined.append((fig, sc, reasons))
    combined.sort(key=lambda x: x[1], reverse=True)
    for fig, sc, reasons in combined:
        if len(selected) >= top_k:
            break
        if fig["id"] not in selected and sc > 0:
            selected[fig["id"]] = (fig, sc, reasons)

    results = list(selected.values())
    results.sort(key=lambda x: x[1], reverse=True)
    return results[:top_k]


def main() -> int:
    parser = argparse.ArgumentParser(description="Search architecture reference figures.")
    parser.add_argument("--index", type=Path, default=DEFAULT_INDEX, help="Path to reference-index.json")
    parser.add_argument("--query", "-q", default="", help="Free-text query describing model architecture, flow, or visual needs")
    parser.add_argument("--facets", nargs="+", default=[], help="Multiple architectural facets for hybrid models (picks complementary refs)")
    parser.add_argument("--category", nargs="*", default=[], help="Filter/boost architecture categories")
    parser.add_argument("--layout", nargs="*", default=[], help="Filter/boost layout types")
    parser.add_argument("--element", nargs="*", default=[], help="Filter/boost graphic elements")
    parser.add_argument("--style", nargs="*", default=[], help="Filter/boost visual style tags")
    parser.add_argument("--top", "-k", type=int, default=4, help="Number of references to return (default: 4)")
    parser.add_argument("--list-all", action="store_true", help="List all indexed figures concisely")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")
    args = parser.parse_args()

    data = json.loads(args.index.read_text(encoding="utf-8"))
    library_root = data.get("library_root", "")
    figures: List[Dict[str, Any]] = data.get("figures", [])

    if args.list_all:
        for fig in figures:
            img_p = resolve_image_path(fig, library_root)
            exists = "OK" if img_p.exists() else "MISSING"
            print(f"[{fig['id']}] {fig['model']} ({fig['venue']} {fig['year']}) | {fig['layout_type']} | {', '.join(fig['architecture_category'])} | {exists}")
        return 0

    if args.facets:
        results = search_multi_facet(figures, args.facets, args.top)
    else:
        qtoks = tokenize(args.query)
        scored = []
        for fig in figures:
            sc, reasons = score_figure(fig, qtoks, args.category, args.layout, args.element, args.style)
            if sc > 0 or not (qtoks or args.category or args.layout or args.element or args.style):
                scored.append((fig, sc, reasons))
        scored.sort(key=lambda x: x[1], reverse=True)
        results = scored[: args.top]

    if args.as_json:
        out = []
        for fig, sc, reasons in results:
            item = dict(fig)
            item["resolved_image_path"] = str(resolve_image_path(fig, library_root))
            item["score"] = round(sc, 2)
            item["match_reasons"] = reasons
            out.append(item)
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    if not results:
        print("No matching reference figures found. Try broader architectural or visual keywords.")
        return 0

    for rank, (fig, sc, reasons) in enumerate(results, 1):
        img_p = resolve_image_path(fig, library_root)
        print(f"#{rank} [{fig['id']}] {fig['model']} ({fig['venue']} {fig['year']}, Fig.{fig['figure']})  [score={sc:.1f}]")
        print(f"    Image:   {img_p} ({'exists' if img_p.exists() else 'NOT FOUND'})")
        print(f"    Layout:  {fig['layout_type']} | Flow: {fig['flow_direction']}")
        print(f"    Match:   {'; '.join(reasons)}")
        print(f"    Color:   {fig['color_coding']}")
        print(f"    Borrow:  " + " | ".join(fig.get("best_transferable_features", [])[:2]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
