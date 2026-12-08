# Phase 4 — Professional Vector Reconstruction

## Goal

Rebuild the approved concept as a structured, editable Illustrator document whose geometry and object semantics are explicit and reproducible.

## Preconditions

- Gate B explicitly authorizes reconstruction of the exact frozen concept.
- Scientific Content, Design Brief, approved concept, target dimensions, and required formats are current.
- Adapter capability is reported honestly; generated scripts alone do not prove execution.

## Environment and adapter selection

Read `../technical/illustrator-adapters.md`. Run the read-only doctor first. Prefer a verified connected interface, then the bundled native adapter, and initialize the bundled MCP only when repeated structured calls justify it. Ask before persistent configuration or installation. Smoke-test into a versioned temporary output and record evidence.

## Decomposition

Classify every visible element as native vector, parameterized component, editable text, connector, chart from real data, placed raster, or decoration. Map scientific elements to `SCI-*`; assign stable `OBJ-*`, `CONN-*`, `TXT-*`, and `IMG-*` IDs. Avoid a single full-canvas image except as a temporary locked reference layer.

## Figure specification

Compile `figure-spec.json` with:

- document units, artboards, dimensions, bleed/safe area, color mode/profile;
- design tokens for color, type, stroke, spacing, radius, and arrowheads;
- named layers and z-order;
- object bounds, anchors, ports, style tokens, source mapping, and reconstruction method;
- connector endpoints and routing semantics;
- text content, font policy, overflow behavior, and formula treatment;
- placed-asset paths, hashes, crop, licensing/provenance, and replacement instructions;
- export profiles and validation expectations.

Use deterministic coordinates; use relative constraints in planning, then resolve them before execution. Keep connectors attached semantically to ports rather than decorative line endpoints.

## Illustrator construction

Use the shared JSX engine for both native and MCP routes. Recommended layers: `00_METADATA`, `01_BACKGROUND`, `02_STRUCTURE`, `03_CONNECTORS`, `04_TEXT`, `05_RASTERS`, `06_ANNOTATIONS`, and `99_REFERENCE`. Keep reference imagery locked and non-exporting when possible.

Preserve native text unless a required final export needs outlining; retain an editable source copy before outlining. Avoid image trace except for justified organic assets; inspect and simplify any traced paths. Never flatten the deliverable to hide editability defects.

## Checkpoints

Render after document setup, structural geometry, connectors, typography, and final styling. At each checkpoint inspect actual output, not only script return values. Compare against the frozen concept and Scientific Content Model. Record object counts, missing IDs, overset text, placed assets, fonts, and execution logs.

## Exit

Phase 4 exits only with an actual versioned editable source plus a rendered preview, or with a clearly labeled unexecuted reconstruction package when Illustrator is unavailable. The latter proceeds to only those Phase 5 checks that are technically possible; it is not an `.ai` delivery.
