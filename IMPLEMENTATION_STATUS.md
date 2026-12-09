# Implementation Status

## Implemented

- `SKILL.md` orchestration with five phases, progressive loading, three explicit approval gates, approval invalidation, scientific-accuracy rules, default adapter routing, and evidence-bounded completion criteria.
- Five detailed workflow references plus shared data-model, adapter, validation, design, and troubleshooting references.
- Phase 4 Huatu analysis-only → object inventory/bbox → bounded freeicon search/review → adaptation or Huatu redraw → local validation → Huatu drawing → Illustrator overlay/diff/local verification workflow.
- Nine Draft 2020-12 JSON Schemas and matching project templates, including `reconstruction-record.json`.
- Project initialization, model validation, and delivery hashing utilities.
- Windows COM runner, macOS AppleScript runner, shared ExtendScript/JSX engine, read-only doctors, project-local bootstrappers, and an on-demand standard-library MCP server.
- Static unit tests, schema/template tests when `jsonschema` is available, MCP handshake/tool-list test, and an Illustrator smoke-test fixture.

## Statically verified in this build

- Skill structure/frontmatter validation.
- JSON and JSON Schema syntax.
- Template conformance where the local `jsonschema` package is available.
- Phase 4 negative cases for search limits, third-round rationale, retry accounting, actual candidate rendering/review, explicit text alignment, Phase 5 readiness, dependency pins, and adapter separation.
- Python compilation and unit tests.
- MCP initialize and `tools/list` behavior without launching Illustrator.
- PowerShell parser checks for bundled `.ps1` files when Windows PowerShell is available.
- Shared JSX JavaScript syntax after checking an unchanged `.js` copy with Node.js.
- Archive creation and file inventory.

The read-only Windows doctor on the build host detected the `Illustrator.Application` COM registration. This is discovery evidence only: Illustrator was not launched, no JSX was executed, and no `.ai` or preview was produced.

## Not verified

- The adapters are not tested against a local Adobe Illustrator instance.
- Windows COM object creation, `DoJavaScript`, `.ai` save, and Illustrator export behavior are unverified.
- macOS AppleScript application discovery, automation permission, `do javascript`, and save/export behavior are unverified.
- macOS shell and AppleScript syntax were not verified on a macOS host.
- JSX behavior across Illustrator versions, fonts, color profiles, complex paths, connector arrowheads, and PDF/SVG/PNG exporters is unverified.
- No real `.ai` artifact or Illustrator-rendered preview is included.
- End-to-end scientific figure quality, venue compliance, and Gate C acceptance require a real project and user review.
- Huatu/freeicon compatibility was checked against the documented Huatu v1.1.0 workflow and the connected freeicon MCP reporting v0.1.4; no live asset search, login, configuration rewrite, or Illustrator handoff was performed for this package update.

Static success must not be reported as Illustrator success. The first real use should run the read-only doctor, a reversible smoke test, and independent output inspection before the adapter state is upgraded from `detected` or `configured` to `smoke_tested`/`verified`.
