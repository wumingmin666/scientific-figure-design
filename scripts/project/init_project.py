#!/usr/bin/env python3
"""Create a new versioned scientific-figure project from bundled JSON templates."""
from __future__ import annotations

import argparse
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[2]
TEMPLATES = SKILL_ROOT / "templates" / "project"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("target", type=Path)
    parser.add_argument("--project-id", required=True)
    parser.add_argument("--name", required=True)
    args = parser.parse_args()
    target = args.target.expanduser().resolve()
    if target.exists() and any(target.iterdir()):
        raise SystemExit(f"Refusing to initialize non-empty directory: {target}")
    (target / "models").mkdir(parents=True, exist_ok=True)
    for name in ("sources", "concepts", "assets", "reconstruction", "exports", "logs", "delivery"):
        (target / name).mkdir(exist_ok=True)
    for template in TEMPLATES.glob("*.json"):
        destination = target / ("project-state.json" if template.name == "project-state.json" else f"models/{template.name}")
        shutil.copy2(template, destination)
    state_path = target / "project-state.json"
    state = json.loads(state_path.read_text(encoding="utf-8"))
    state["project_id"] = args.project_id
    state["name"] = args.name
    state["updated_at"] = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
