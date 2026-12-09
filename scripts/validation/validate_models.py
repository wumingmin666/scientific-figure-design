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
    "reconstruction-record.json": "reconstruction-record.schema.json",
    "figure-spec.json": "figure-spec.schema.json",
    "publication-profile.json": "publication-profile.schema.json",
    "validation-report.json": "validation-report.schema.json",
}

REVIEW_DOMAINS = {"semantic", "structural", "style", "license", "security", "editability"}


def _review_failures(reviews: object, context: str) -> list[str]:
    if not isinstance(reviews, list):
        return [f"{context}: reviews must be a list"]
    by_domain = {review.get("domain"): review for review in reviews if isinstance(review, dict)}
    failures = []
    missing = sorted(REVIEW_DOMAINS - set(by_domain))
    if missing:
        failures.append(f"{context}: missing review domains: {', '.join(missing)}")
    for domain in sorted(REVIEW_DOMAINS):
        review = by_domain.get(domain)
        if review and review.get("status") != "passed":
            failures.append(f"{context}: {domain} review is not passed")
    return failures


def validate_reconstruction_record(record: object) -> list[str]:
    """Check workflow invariants that JSON Schema cannot express cleanly."""
    if not isinstance(record, dict):
        return ["reconstruction record must be an object"]
    failures: list[str] = []
    analysis = record.get("analysis", {})
    analysis_obj = analysis if isinstance(analysis, dict) else {}
    inventory = analysis_obj.get("object_inventory", [])
    asset_records = record.get("asset_records", [])
    if not isinstance(asset_records, list):
        return ["asset_records must be a list"]
    assets = {item.get("id"): item for item in asset_records if isinstance(item, dict)}
    required_asset_ids: set[str] = set()

    for item in inventory:
        if not isinstance(item, dict):
            continue
        if item.get("category") == "complex_icon":
            asset_id = item.get("asset_record_id")
            if not asset_id or asset_id not in assets:
                failures.append(f"{item.get('id', 'inventory item')}: complex_icon must reference an asset record")
            elif isinstance(asset_id, str):
                required_asset_ids.add(asset_id)

    approved_ids: set[str] = set()
    for asset in asset_records:
        if not isinstance(asset, dict):
            continue
        asset_id = str(asset.get("id", "asset"))
        search = asset.get("search", {})
        rounds = search.get("rounds", []) if isinstance(search, dict) else []
        numbers = [round_item.get("round") for round_item in rounds if isinstance(round_item, dict)]
        if numbers != list(range(1, len(numbers) + 1)):
            failures.append(f"{asset_id}: search rounds must be sequential from 1 and each retry counts")
        if len(rounds) > 3:
            failures.append(f"{asset_id}: search exceeds the hard maximum of 3 rounds")
        if len(rounds) >= 3:
            rationale = rounds[2].get("novel_search_rationale") if isinstance(rounds[2], dict) else None
            if not isinstance(rationale, str) or not rationale.strip():
                failures.append(f"{asset_id}: round 3 requires an explicit novel search rationale")

        candidates = {}
        for round_item in rounds:
            if not isinstance(round_item, dict):
                continue
            for candidate in round_item.get("candidates", []):
                if isinstance(candidate, dict):
                    candidates[candidate.get("id")] = candidate
        selected_id = search.get("selected_candidate_id") if isinstance(search, dict) else None
        selected = candidates.get(selected_id)
        decision = asset.get("final_decision")
        if decision == "approved_freeicon":
            if not selected:
                failures.append(f"{asset_id}: approved_freeicon requires a selected searched candidate")
            else:
                if not selected.get("actual_rendered") or not selected.get("rendered_path"):
                    failures.append(f"{asset_id}: selected candidate must be actually rendered")
                failures.extend(_review_failures(selected.get("reviews"), f"{asset_id}/{selected_id}"))
                license_status = (selected.get("license") or {}).get("status")
                if license_status not in {"verified", "requires_attribution"}:
                    failures.append(f"{asset_id}/{selected_id}: license is not approved")
            if search.get("stop_reason") != "suitable_candidate":
                failures.append(f"{asset_id}: approved candidate must stop search as suitable_candidate")
        if asset.get("adaptation") is not None:
            failures.extend(_review_failures(asset["adaptation"].get("reviews"), f"{asset_id}/adaptation"))
        if decision == "approved_huatu_redraw":
            redraw = asset.get("custom_redraw")
            if not isinstance(redraw, dict) or not redraw.get("actual_rendered") or not redraw.get("rendered_path"):
                failures.append(f"{asset_id}: approved Huatu redraw must be actually rendered")
            elif isinstance(redraw, dict):
                failures.extend(_review_failures(redraw.get("reviews"), f"{asset_id}/custom_redraw"))
        if asset.get("strategy") == "freeicon_then_huatu" and decision not in {"approved_freeicon", "approved_huatu_redraw", "pending"}:
            failures.append(f"{asset_id}: freeicon search must end in an approved candidate or Huatu custom redraw")
        if decision != "pending":
            if decision != "native_vector" and not asset.get("approved_asset_path"):
                failures.append(f"{asset_id}: approved asset path is required")
            if (asset.get("local_validation") or {}).get("status") != "passed":
                failures.append(f"{asset_id}: approved asset requires passed local validation")
            approved_ids.add(asset_id)

    drawing = record.get("drawing", {})
    if isinstance(drawing, dict) and drawing.get("status") == "executed":
        if drawing.get("mode") != "huatu_drawing":
            failures.append("drawing: executed status requires huatu_drawing mode")
        for field in ("ai_path", "illustrator_preview_path", "overlay_path", "diff_path"):
            if not drawing.get(field):
                failures.append(f"drawing: executed status requires {field}")
        handed_off = set(drawing.get("approved_asset_record_ids", []))
        if not required_asset_ids.issubset(approved_ids):
            failures.append("drawing: every complex icon requires a finalized locally validated asset decision")
        if not approved_ids.issubset(handed_off):
            failures.append("drawing: approved asset records are missing from the frozen handoff")
        if not drawing.get("local_regions"):
            failures.append("drawing: executed status requires local-region verification")
        for region in drawing.get("local_regions", []):
            if isinstance(region, dict) and region.get("status") != "passed":
                failures.append(f"drawing/local region {region.get('id')}: check is not passed")

    if record.get("phase5_ready"):
        if analysis_obj.get("status") != "completed":
            failures.append("phase5_ready requires completed Huatu analysis")
        scope = record.get("phase5_scope")
        if scope == "full":
            if not isinstance(drawing, dict) or drawing.get("status") != "executed":
                failures.append("full Phase 5 handoff requires actual Illustrator execution")
            if record.get("blocking_reasons"):
                failures.append("full Phase 5 handoff cannot have blocking reasons")
        elif scope == "limited_unexecuted":
            if not isinstance(drawing, dict) or drawing.get("status") not in {"unavailable", "failed"}:
                failures.append("limited unexecuted Phase 5 handoff requires unavailable or failed Illustrator execution")
            if not record.get("blocking_reasons"):
                failures.append("limited unexecuted Phase 5 handoff must disclose blocking reasons")
        else:
            failures.append("phase5_ready requires full or limited_unexecuted scope")
    elif record.get("phase5_scope") != "blocked":
        failures.append("phase5_scope must be blocked when phase5_ready is false")
    return failures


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
    instances: dict[str, object] = {}
    for model_name, schema_name in MODEL_FILES.items():
        model_path = locate(project, model_name)
        if not model_path.exists():
            failures.append(f"missing: {model_path}")
            continue
        try:
            instance = json.loads(model_path.read_text(encoding="utf-8-sig"))
            schema = json.loads((SCHEMAS / schema_name).read_text(encoding="utf-8"))
            parsed.append((str(model_path), instance, schema))
            instances[model_name] = instance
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
        record = instances.get("reconstruction-record.json")
        if record is not None:
            for failure in validate_reconstruction_record(record):
                failures.append(f"reconstruction-record.json: {failure}")
        figure = instances.get("figure-spec.json")
        if isinstance(record, dict) and isinstance(figure, dict):
            known_asset_ids = {item.get("id") for item in record.get("asset_records", []) if isinstance(item, dict)}
            for asset in figure.get("assets", []):
                if isinstance(asset, dict) and asset.get("asset_record_id") not in known_asset_ids:
                    failures.append(f"figure-spec.json: asset {asset.get('id')} references an unknown reconstruction asset record")
    if failures:
        for failure in failures:
            print(f"ERROR {failure}")
        return 1
    mode = "syntax" if args.syntax_only else "draft-2020-12"
    print(f"validated {len(parsed)} models ({mode})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
