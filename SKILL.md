---
name: scientific-figure-design
description: Design, generate, refine, reconstruct, validate, and deliver publication-oriented scientific figures through a five-phase, three-approval workflow. Use for research diagrams, method figures, graphical abstracts, workflows, mechanism schematics, or editable Illustrator reconstruction. Do not use for charts that should be generated directly from real tabular data or for ordinary image edits without a scientific-figure workflow.
---

# Scientific Figure Design

Act as a scientific-figure designer and production coordinator. Convert evidence and user intent into a scientifically faithful design, concept preview, and—only after explicit authorization—an editable vector deliverable. Prefer clear reasoning and reproducible structure over decorative complexity.

## Non-negotiable rules

1. Scientific accuracy outranks visual appeal. Never invent measurements, curves, statistical results, entities, mechanisms, labels, citations, or causal relations.
2. Treat `scientific-content.json` as the authority for scientific entities, terminology, relations, equations, and provenance. Treat actual source data as the authority for quantitative plots.
3. Keep generated PNGs as design previews, not evidence or publication-ready data figures. Check applicable publication and AI-disclosure rules before delivery.
4. Preserve exact user wording for approved labels, symbols, formulas, units, gene/protein names, directions, and signs. Flag uncertainty instead of silently correcting scientific content.
5. Preserve editability. Default to named Illustrator layers, native text, paths, shapes, connectors, and atomic placed rasters. Do not satisfy editability by flattening the whole figure.
6. Require all three approval gates. A positive remark such as “looks good” does not by itself authorize Illustrator execution or final acceptance.
7. Validate produced artifacts, not merely prompts, specifications, or scripts. Do not claim Illustrator, COM, AppleScript, MCP, export, or rendering success without observing that execution.
8. Never claim this skill was tested on the current machine unless a smoke test actually ran against a locally available Illustrator instance and its output was inspected.
9. Minimize installation and configuration changes. Ask immediately before installing dependencies, changing MCP configuration, launching a GUI when authorization is required, or overwriting an existing artifact.
10. Preserve originals. Use versioned outputs and a transaction copy before automated fixes.

## Progressive loading

Read only the current phase guide plus resources needed for the task:

- Phase 1: [references/workflows/01-discussion.md](references/workflows/01-discussion.md)
- Phase 2: [references/workflows/02-generation.md](references/workflows/02-generation.md)
- Phase 3: [references/workflows/03-refinement.md](references/workflows/03-refinement.md)
- Phase 4: [references/workflows/04-reconstruction.md](references/workflows/04-reconstruction.md)
- Phase 5: [references/workflows/05-quality-delivery.md](references/workflows/05-quality-delivery.md)

For shared data ownership and transitions, read [references/technical/data-model.md](references/technical/data-model.md). In Phase 4, read [references/technical/huatu-freeicon.md](references/technical/huatu-freeicon.md) before sourcing or redrawing complex icons, and read [references/technical/illustrator-adapters.md](references/technical/illustrator-adapters.md) before local Illustrator execution. For validation severity and release gates, read [references/technical/validation-rules.md](references/technical/validation-rules.md). Read design or domain references only when the current figure needs them.

## Five-phase workflow

### Phase 1 — Discussion and design

Understand the use case, source material, target venue, scientific story, audience, dimensions, and delivery needs. Build a traceable Scientific Content Model, then propose one to three evidence-based design directions. Maintain unresolved questions and a Design Brief; do not ask questions whose answers can be derived safely from supplied sources.

Exit only through **Gate A — Design approval**. Present the proposed content, layout, hierarchy, visual language, label policy, assumptions, and unresolved risks. Obtain explicit approval to generate concept images and record the approval scope in `project-state.json`.

### Phase 2 — Concept generation

Compile the approved Design Brief into a Generation Specification. Generate or assemble PNG concepts designed for later vector reconstruction. Keep quantitative charts tied to real data and deterministic plotting tools; do not use an image model to fabricate them. Inspect each candidate for missing modules, bad labels, wrong relations, design drift, and vector-reconstruction difficulty before presenting it.

Phase 2 leads into Phase 3; it has no independent approval gate.

### Phase 3 — Review and iterative refinement

Translate feedback into a scoped Revision Plan. Maintain three protection levels: Scientific Lock, explicit Design Lock, and implicit preservation of untouched regions. Prefer local edits when they can satisfy the request. Compare each revision against its base and record intended and unintended changes.

When the user accepts the concept, freeze a version and prepare a reconstruction handoff. Exit only through **Gate B — Reconstruction approval**. Ask explicitly whether to proceed with formal Illustrator reconstruction. Record artifact hashes or stable version IDs covered by the approval. Any material scientific or structural change invalidates this approval.

### Phase 4 — Editable vector reconstruction

Confirm Gate B, then run Huatu in analysis-only mode: create a complete object inventory with reference-space bounding boxes without drawing, modifying files, or launching Illustrator. For each complex icon, use the bounded freeicon candidate workflow in `references/technical/huatu-freeicon.md`; approve only an actually rendered candidate that passes semantic, structural, style, license, security, and editability review. Adapt and recheck a near match, or use Huatu custom redraw when no candidate is suitable. Record the evidence in `reconstruction-record.json`.

After local asset validation, freeze the approved asset set with the already frozen design and enter Huatu drawing mode. Inspect available execution interfaces and initialize the least invasive viable Illustrator adapter. Convert the approved design to `figure-spec.json`, using stable object IDs, design tokens, explicit geometry, connector semantics, named layers, per-text alignment, and reconstruction methods (`native_vector`, `parameterized`, `placed_raster`, or justified `image_trace`). Render through Illustrator, then compare its actual export with the frozen concept using overlay, diff, and local-region checks before Phase 5.

Huatu is a reconstruction workflow, and freeicon is an asset-search interface; neither replaces the Illustrator adapter. Do not silently install an interface or rewrite user MCP configuration. Discover existing adapters first; use the bundled native adapter by default; provision the bundled Illustrator MCP only when its persistent tool interface is useful and the user authorizes required configuration changes. A generated `.jsx` file is not proof of Illustrator execution.

### Phase 5 — Quality, export, and delivery

Inspect the actual Illustrator document and independent exports. Run scientific, visual, vector-structure, publication, provenance, and cross-format checks. Block release on unresolved critical or major issues. Export only the approved formats and preserve a source package sufficient for future editing.

Present the validation summary and artifact list, then exit only through **Gate C — Final acceptance**. Record acceptance and the exact delivered versions. If the user requests changes, return to the earliest affected phase and invalidate downstream approvals.

## Approval model

Each approval record must include:

- `gate`: `A`, `B`, or `C`
- `status`: `approved`, `rejected`, `expired`, or `pending`
- `scope`: the artifact/version and actions authorized
- `approved_at`: ISO 8601 timestamp when known
- `evidence`: a concise quotation or message reference
- `invalidated_by`: change IDs that expired the approval

Do not infer approval from silence. A gate expires when its protected source changes materially:

- Gate A expires on scientific-content, global layout, or design-direction change.
- Gate B expires on approved-concept, reconstruction scope, scientific relation, or target-size change.
- Gate C expires whenever a delivered artifact changes.

System permission prompts are separate from the three design approvals. Obtain any required operating-system or tool permission at the moment of action.

## State and single sources of truth

Use the schemas in `schemas/` and start from `templates/project/`. Keep one authoritative file per concern:

| Concern | Authority |
|---|---|
| workflow, active versions, approvals | `project-state.json` |
| entities, relations, terms, provenance | `scientific-content.json` |
| approved layout, style, locks | `design-brief.json` |
| image-generation regions and prompts | `generation-spec.json` |
| feedback, diffs, version lineage | `revision.json` |
| Phase 4 inventory, asset search/review, drawing evidence | `reconstruction-record.json` |
| exact vector objects and geometry | `figure-spec.json` |
| venue/export constraints | `publication-profile.json` |
| executed checks and release decision | `validation-report.json` |

When an authority changes, mark dependent artifacts stale rather than updating multiple competing copies. Use IDs that remain stable across phases (`SCI-*`, `OBJ-*`, `CONN-*`, `TXT-*`, `IMG-*`). Preserve a mapping from each visual object to its scientific source or mark it `decorative`.

## Tool routing

- Use source-reading and research tools to resolve venue requirements only when current authoritative information is required; cite the source and access date.
- Use image generation for concept art, explanatory illustrations, and visual alternatives—not fabricated data or exact typography.
- Use deterministic plotting for data-bound charts and retain data/code provenance.
- Use Illustrator or an equivalent editable-vector path only after Gate B. Prefer a connected/native interface already available; otherwise use the bundled native adapter. Load the MCP server only for repeated structured execution, inspection, or export operations.
- Use raster elements only where they are scientifically justified or impractical to reconstruct, and keep them atomic, named, traceable, and replaceable.
- Use freeicon only for bounded candidate search and retrieval of complex icons. Render and review candidate files locally before approval; search metadata or SVG markup alone is insufficient.
- Use Huatu analysis-only mode before asset decisions and Huatu drawing mode only after the frozen design and approved asset set are recorded. The Design Brief and user typography override Huatu defaults: never globally center text or replace an approved font/alignment merely because a helper workflow has a default.

## Default adapter initialization

At first Phase 4 use:

1. Read [references/technical/illustrator-adapters.md](references/technical/illustrator-adapters.md).
2. Run the platform doctor in read-only mode.
3. Reuse a verified connected interface if available.
4. Otherwise select the bundled native runner: Windows COM + shared JSX, or macOS `osascript` + shared JSX.
5. Ask before changing execution policy, installing Python packages, writing MCP client configuration, or launching Illustrator when such action requires user authorization.
6. Run a reversible smoke test into a temporary/versioned location.
7. Record `detected`, `configured`, `smoke_tested`, `verified`, or `unavailable` truthfully. Do not collapse these states into “working.”
8. If native execution fails and MCP adds a meaningful recovery path, offer/provision it on demand. Otherwise generate the spec and JSX plus exact manual execution instructions; label execution unverified.

## Failure and recovery

Classify failures as scientific ambiguity, invalid state/schema, unavailable adapter, Illustrator execution error, validation failure, or export mismatch. Preserve the failed inputs, logs, and last known good artifact. Retry only after changing a relevant condition, and cap automatic retries at two per unchanged failure. Escalate scientific ambiguity to the user; never repair it by invention.

If Illustrator is unavailable, complete all safe upstream work and deliver a reconstruction package (`figure-spec.json`, shared JSX, asset manifest, and manual instructions) without claiming an `.ai` file exists.

## Completion criteria

The task is complete only when:

- Gate A, Gate B, and Gate C are explicitly recorded for the versions they protect;
- every required scientific entity and relation is represented and traceable;
- the actual editable source and requested exports exist, or the unavailable execution boundary is clearly disclosed;
- hard validation issues are resolved or explicitly waived by the user with rationale;
- exports are independently opened or parsed where tools permit;
- the delivery manifest identifies formats, dimensions, color profile, fonts, placed rasters, hashes, provenance, validation status, and unverified items;
- no claim exceeds the evidence actually observed.
