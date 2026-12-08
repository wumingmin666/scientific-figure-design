# scientific-figure-design v1.0

An installable Codex skill for a five-phase scientific-figure workflow: discussion, PNG concept generation, iterative refinement, editable Illustrator reconstruction, and validated publication delivery.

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

## Illustrator adapters

Phase 4 first runs the read-only platform doctor. The default Windows path is COM → shared JSX; the default macOS path is AppleScript → shared JSX. The bundled zero-dependency Python MCP server is started only on demand and delegates to those native runners.

The adapter source is implemented but has not been tested against a local Adobe Illustrator instance in this package build. Static checks and mock protocol tests do not establish Illustrator compatibility. See `IMPLEMENTATION_STATUS.md`.

## Safety

The runners refuse to overwrite by default. MCP rendering restricts input/output paths to an explicit project root. Three user approvals control concept generation, formal reconstruction, and final acceptance; operating-system/tool permissions remain separate.
