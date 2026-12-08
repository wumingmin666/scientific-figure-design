#!/usr/bin/env python3
"""Zero-dependency, on-demand MCP stdio adapter for the bundled native runners.

This server never claims Illustrator verification. It reports runner output and file
existence; visual/document inspection remains a separate validation step.
"""
from __future__ import annotations

import json
import os
import platform
import subprocess
import sys
from pathlib import Path
from typing import Any

PROTOCOL_VERSION = "2024-11-05"
HERE = Path(__file__).resolve().parent
ADAPTERS = HERE.parent


def _inside(path: Path, root: Path) -> Path:
    resolved = path.expanduser().resolve()
    resolved.relative_to(root.expanduser().resolve())
    return resolved


def _run(command: list[str]) -> dict[str, Any]:
    completed = subprocess.run(command, text=True, capture_output=True, check=False)
    parsed: Any = None
    if completed.stdout.strip():
        try:
            parsed = json.loads(completed.stdout)
        except json.JSONDecodeError:
            parsed = completed.stdout.strip()
    return {
        "exit_code": completed.returncode,
        "stdout": parsed,
        "stderr": completed.stderr.strip(),
    }


def doctor() -> dict[str, Any]:
    system = platform.system()
    if system == "Windows":
        return _run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ADAPTERS / "bootstrap" / "doctor.ps1")])
    if system == "Darwin":
        return _run(["/bin/sh", str(ADAPTERS / "bootstrap" / "doctor.sh")])
    return {"exit_code": 1, "stdout": None, "stderr": f"Unsupported platform: {system}"}


def render(arguments: dict[str, Any]) -> dict[str, Any]:
    root = Path(arguments["project_root"])
    spec = _inside(Path(arguments["spec_path"]), root)
    output = _inside(Path(arguments["output_path"]), root)
    if spec.suffix.lower() != ".json" or output.suffix.lower() != ".ai":
        raise ValueError("spec_path must be .json and output_path must be .ai")
    if output.exists() and not arguments.get("allow_overwrite", False):
        raise FileExistsError(f"Refusing to overwrite: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    system = platform.system()
    if system == "Windows":
        command = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ADAPTERS / "native" / "windows" / "run-illustrator.ps1"), "-SpecPath", str(spec), "-OutputPath", str(output), "-ProjectRoot", str(root.resolve())]
        if arguments.get("allow_overwrite", False):
            command.append("-AllowOverwrite")
    elif system == "Darwin":
        if arguments.get("allow_overwrite", False):
            raise ValueError("macOS native runner does not enable overwrite; use a versioned output path")
        command = ["osascript", str(ADAPTERS / "native" / "macos" / "run-illustrator.applescript"), str(spec), str(output), str(ADAPTERS / "engine" / "main.jsx"), str(root.resolve())]
    else:
        raise RuntimeError(f"Unsupported platform: {system}")
    result = _run(command)
    result["output_exists"] = output.exists()
    result["capability"] = "smoke_tested" if result["exit_code"] == 0 and output.exists() else "unavailable"
    result["verified"] = False
    return result


TOOLS = [
    {
        "name": "illustrator_doctor",
        "description": "Read-only discovery of the bundled Illustrator adapter. Does not launch or test Illustrator.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "illustrator_render",
        "description": "Render a validated figure specification through the native Illustrator adapter. Requires paths under project_root and does not imply visual verification.",
        "inputSchema": {
            "type": "object",
            "required": ["project_root", "spec_path", "output_path"],
            "properties": {
                "project_root": {"type": "string"},
                "spec_path": {"type": "string"},
                "output_path": {"type": "string"},
                "allow_overwrite": {"type": "boolean", "default": False},
            },
            "additionalProperties": False,
        },
    },
]


def response(request_id: Any, result: Any = None, error: Any = None) -> dict[str, Any]:
    message: dict[str, Any] = {"jsonrpc": "2.0", "id": request_id}
    if error is not None:
        message["error"] = error
    else:
        message["result"] = result
    return message


def handle(message: dict[str, Any]) -> dict[str, Any] | None:
    method = message.get("method")
    request_id = message.get("id")
    if method == "initialize":
        return response(request_id, {"protocolVersion": PROTOCOL_VERSION, "capabilities": {"tools": {}}, "serverInfo": {"name": "scientific-figure-design-illustrator", "version": "1.0.0"}})
    if method == "notifications/initialized":
        return None
    if method == "ping":
        return response(request_id, {})
    if method == "tools/list":
        return response(request_id, {"tools": TOOLS})
    if method == "tools/call":
        params = message.get("params", {})
        name = params.get("name")
        arguments = params.get("arguments", {})
        try:
            value = doctor() if name == "illustrator_doctor" else render(arguments) if name == "illustrator_render" else (_ for _ in ()).throw(ValueError(f"Unknown tool: {name}"))
            return response(request_id, {"content": [{"type": "text", "text": json.dumps(value, ensure_ascii=False)}], "isError": False})
        except Exception as exc:  # return an MCP tool error, not a server crash
            return response(request_id, {"content": [{"type": "text", "text": str(exc)}], "isError": True})
    if request_id is None:
        return None
    return response(request_id, error={"code": -32601, "message": f"Method not found: {method}"})


def main() -> int:
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            incoming = json.loads(line)
            outgoing = handle(incoming)
            if outgoing is not None:
                sys.stdout.write(json.dumps(outgoing, ensure_ascii=False, separators=(",", ":")) + "\n")
                sys.stdout.flush()
        except Exception as exc:
            sys.stdout.write(json.dumps(response(None, error={"code": -32603, "message": str(exc)}), separators=(",", ":")) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
