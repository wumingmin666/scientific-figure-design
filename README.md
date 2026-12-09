# scientific-figure-design v1.1

An installable Codex skill for a five-phase scientific-figure workflow: discussion, PNG concept generation, iterative refinement, editable Illustrator reconstruction, and validated publication delivery.

Phase 4 now integrates Huatu analysis/drawing modes with bounded freeicon candidate sourcing. Complex icons default to two search rounds, permit a third only for a recorded novel direction, and never exceed three rounds including retries. Selected assets must be actually rendered and reviewed for semantics, structure, style, license, security, editability, and local-context fit before Illustrator reconstruction.

## Install

Copy the `scientific-figure-design` directory into the active Codex skills directory, then restart or refresh skill discovery. The skill is discoverable implicitly and can also be invoked as `$scientific-figure-design`.

## Start a project

```powershell
python scripts/project/init_project.py C:\path\to\figure-project --project-id figure-001 --name "Method overview"
```

Validate project JSON syntax without additional packages:

```powershell
python scripts/validation/validate_models.py C:\path\to\figure-project --syntax-only
```

Full Draft 2020-12 validation uses the optional `jsonschema` Python package. Install it only when allowed in the target environment.

The Phase 4 `reconstruction-record.json` preserves the object inventory, bboxes, search rounds, candidate evidence, adaptations/custom redraws, approved asset IDs, Illustrator render evidence, overlay/diff paths, and local checks.

## Illustrator adapters

Phase 4 first runs the read-only platform doctor. The default Windows path is COM → shared JSX; the default macOS path is AppleScript → shared JSX. The bundled zero-dependency Python MCP server is started only on demand and delegates to those native runners.

The adapter source is implemented but has not been tested against a local Adobe Illustrator instance in this package build. Static checks and mock protocol tests do not establish Illustrator compatibility. See `IMPLEMENTATION_STATUS.md`.

Huatu and freeicon are external workflow dependencies, not Illustrator adapters. The tested compatibility snapshot is recorded in `adapters/external-tools.lock.json` (Huatu workflow v1.1.0; freeicon-mcp v0.1.4). Reuse compatible connected versions; do not overwrite user skill/MCP configuration or install a pinned version without explicit authority.

## Safety

The runners refuse to overwrite by default. MCP rendering restricts input/output paths to an explicit project root. Three user approvals control concept generation, formal reconstruction, and final acceptance; operating-system/tool permissions remain separate.
