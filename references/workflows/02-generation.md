# Phase 2 — Concept Image Generation

## Goal

Compile an approved design into one or more inspectable PNG concepts that communicate composition and visual language while remaining practical to reconstruct as editable vector artwork.

## Preconditions

- Gate A is approved and current.
- `scientific-content.json` and `design-brief.json` validate.
- Any real-data panel has an identified data/code source and is excluded from generative fabrication.

## Generation specification

Build `generation-spec.json` from—not parallel to—the Design Brief. Include:

- canvas ratio, background, safe area, and intended preview resolution;
- named regions with relative bounds and reading order;
- graphic objects mapped to `SCI-*` entities and relation IDs;
- exact-label, placeholder-label, or text-free mode;
- visual hierarchy, palette roles, typography intent, connector semantics;
- references classified as content, style, layout, element, or sketch references;
- negative constraints and vector-reconstruction constraints;
- acceptance checks and a capped retry policy.

## Execution modes

- Whole-figure generation: coherent illustrative composition with low text density.
- Multiple candidates: layout choice remains meaningfully uncertain.
- Region generation and composition: scientific control or local iteration matters more than global generative coherence.
- Deterministic assembly: exact labels, data plots, equations, or geometry dominate.

## Reconstruction-aware design

Prefer separated shapes, clear silhouettes, consistent strokes, limited effects, visible connector endpoints, and repeatable components. Avoid decorative texture, ambiguous overlaps, pseudo-3D effects, and lighting that obscure semantics. Complex biological or material renderings may remain atomic rasters if documented and replaceable.

## Inspection before presentation

Compare the actual output with both authoritative models. Check:

1. scientific entities, relations, directions, labels, signs, and omissions;
2. regional composition and reading order;
3. design-token consistency and hierarchy;
4. spurious or duplicated objects;
5. text corruption and placeholder policy;
6. vector-reconstruction feasibility;
7. provenance and disclosure needs.

Do not show a candidate with a known critical scientific error as if it were acceptable. Auto-repair at most twice for the same unchanged failure; otherwise explain the limitation and revise the generation mode.

## Output

Save immutable candidate versions and metadata under a project `concepts/` directory. Record the tool/method, prompt/spec version, references, inspection result, and hash. Continue to Phase 3 with no independent gate.
