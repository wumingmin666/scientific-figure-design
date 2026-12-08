#!/usr/bin/env python3
"""Validate project JSON models against bundled schemas.

Full schema validation uses the optional `jsonschema` package. `--syntax-only`
performs dependency-free JSON parsing and required-file checks.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[2]
SCHEMAS = SKILL_ROOT / "schemas"
MODEL_FILES = {
    "project-state.json": "project-state.schema.json",
    "scientific-content.json": "scientific-content.schema.json",
    "design-brief.json": "design-brief.schema.json",
    "generation-spec.json": "generation-spec.schema.json",
    "revision.json": "revision.schema.json",
    "figure-spec.json": "figure-spec.schema.json",
    "publication-profile.json": "publication-profile.schema.json",
    "validation-report.json": "validation-report.schema.json",
}


def locate(project: Path, name: str) -> Path:
    direct = project / name
    return direct if direct.exists() else project / "models" / name


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("project", type=Path)
    parser.add_argument("--syntax-only", action="store_true")
    args = parser.parse_args()
    project = args.project.expanduser().resolve()
    failures: list[str] = []
    parsed: list[tuple[str, object, object]] = []
    for model_name, schema_name in MODEL_FILES.items():
        model_path = locate(project, model_name)
        if not model_path.exists():
            failures.append(f"missing: {model_path}")
            continue
        try:
            instance = json.loads(model_path.read_text(encoding="utf-8-sig"))
            schema = json.loads((SCHEMAS / schema_name).read_text(encoding="utf-8"))
            parsed.append((str(model_path), instance, schema))
        except Exception as exc:
            failures.append(f"{model_path}: {exc}")
    if not args.syntax_only:
        try:
            import jsonschema
        except ImportError:
            failures.append("full validation unavailable: install jsonschema or use --syntax-only")
        else:
            for path, instance, schema in parsed:
                try:
                    jsonschema.Draft202012Validator(schema).validate(instance)
                except Exception as exc:
                    failures.append(f"{path}: {exc}")
    if failures:
        for failure in failures:
            print(f"ERROR {failure}")
        return 1
    mode = "syntax" if args.syntax_only else "draft-2020-12"
    print(f"validated {len(parsed)} models ({mode})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
