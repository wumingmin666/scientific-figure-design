# Illustrator Adapters

## Capability states

Report adapter state with evidence:

- `detected`: an executable/application/interface appears present.
- `configured`: required paths/config exist.
- `smoke_tested`: a minimal request completed and produced an expected artifact/log.
- `verified`: the produced artifact was independently inspected.
- `unavailable`: a required capability is absent or failed.

Never convert `detected` into “working” without a smoke test. Never claim Illustrator was tested merely because static adapter tests pass.

## Selection order

Huatu drawing mode and freeicon candidate search do not change this order. They prepare reconstruction decisions and assets; they are not Illustrator transports.

1. Reuse an already connected, verified Illustrator interface when available.
2. On Windows use `adapters/native/windows/run-illustrator.ps1`, which launches/attaches through COM and calls the shared JSX engine.
3. On macOS use `adapters/native/macos/run-illustrator.applescript` through `osascript` and the same JSX engine.
4. Start `adapters/mcp/server.py` only when a persistent structured interface is useful. The MCP adapter delegates to the native runners; it is not a second drawing engine.
5. If execution remains unavailable, produce an unexecuted reconstruction bundle and manual instructions.

## Initialization

Run `adapters/bootstrap/doctor.ps1` on Windows or `doctor.sh` on macOS. Doctor scripts must be read-only. Bootstrap scripts may create local project configuration but must not silently install software or edit a global MCP client.

Before a persistent change, explain exactly what will be written and request permission. Prefer zero-dependency native execution. The bundled MCP server uses only the Python standard library; a compatible Python runtime is its sole additional requirement.

## Native call contract

The runner accepts:

- required `SpecPath`: absolute or resolved project path to `figure-spec.json`
- required `OutputPath`: a new/versioned `.ai` destination
- optional `EnginePath`: defaults to `adapters/engine/main.jsx`
- optional `LogPath`
- `Doctor`/dry-run mode where supported

It passes arguments to the shared engine, waits for a structured JSON result, checks output existence, and exits nonzero on failure. It must refuse to overwrite unless explicitly allowed.

## Smoke test

The smoke test creates a temporary one-artboard document with one named layer, rectangle, text label, and connector; saves a versioned `.ai`; exports a preview; inspects file existence and the engine result; and cleans up only its own temporary files. Mark the run `verified` only after inspecting the preview or structured document report.

## Security and recovery

- Accept JSON spec files, not arbitrary user-supplied JSX, through MCP tools by default.
- Restrict output paths to an explicitly supplied project root.
- Quote paths, reject unexpected extensions, and never interpolate JSON into shell source.
- Preserve original files and logs.
- Retry once after re-discovery/reattachment; retry again only when a relevant condition changed.
- Treat application dialogs, missing fonts, and unsaved-document prompts as blocking unless a safe deterministic response is defined.

## Manual fallback

If no adapter is executable, provide `figure-spec.json`, `main.jsx`, assets, expected output path, and exact manual steps. State: “adapter package generated; Illustrator execution not verified.”
