from __future__ import annotations

import json
import importlib.util
import re
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_SPEC = importlib.util.spec_from_file_location("sfd_validate_models", ROOT / "scripts" / "validation" / "validate_models.py")
assert VALIDATOR_SPEC and VALIDATOR_SPEC.loader
VALIDATOR_MODULE = importlib.util.module_from_spec(VALIDATOR_SPEC)
VALIDATOR_SPEC.loader.exec_module(VALIDATOR_MODULE)


class StaticSkillTests(unittest.TestCase):
    def test_all_json_files_parse(self) -> None:
        for path in ROOT.rglob("*.json"):
            with self.subTest(path=path):
                json.loads(path.read_text(encoding="utf-8-sig"))

    def test_templates_validate_when_jsonschema_available(self) -> None:
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema is not installed; syntax test still ran")
        mapping = {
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
        for template_name, schema_name in mapping.items():
            with self.subTest(template=template_name):
                instance = json.loads((ROOT / "templates" / "project" / template_name).read_text(encoding="utf-8"))
                schema = json.loads((ROOT / "schemas" / schema_name).read_text(encoding="utf-8"))
                jsonschema.Draft202012Validator(schema).validate(instance)
        smoke = json.loads((ROOT / "tests" / "fixtures" / "smoke-figure-spec.json").read_text(encoding="utf-8"))
        schema = json.loads((ROOT / "schemas" / "figure-spec.schema.json").read_text(encoding="utf-8"))
        jsonschema.Draft202012Validator(schema).validate(smoke)

    def test_reconstruction_schema_rejects_more_than_three_search_rounds(self) -> None:
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema is not installed")
        instance = json.loads((ROOT / "templates" / "project" / "reconstruction-record.json").read_text(encoding="utf-8"))
        instance["asset_records"] = [{
            "id": "ASSET-001", "inventory_id": "INV-001", "strategy": "freeicon_then_huatu",
            "search": {"status": "stopped", "rounds": [
                {"round": 1, "query": "a", "sources": [], "candidates": []},
                {"round": 2, "query": "b", "sources": [], "candidates": []},
                {"round": 3, "query": "c", "sources": [], "novel_search_rationale": "new metaphor", "candidates": []},
                {"round": 3, "query": "retry", "sources": [], "novel_search_rationale": "retry", "candidates": []}
            ], "stop_reason": "max_rounds", "selected_candidate_id": None},
            "adaptation": None, "custom_redraw": None, "final_decision": "pending", "approved_asset_path": None,
            "sha256": None, "local_validation": {"status": "not_run", "context_preview_path": None, "overlay_path": None, "diff_path": None, "evidence": []}
        }]
        schema = json.loads((ROOT / "schemas" / "reconstruction-record.schema.json").read_text(encoding="utf-8"))
        errors = list(jsonschema.Draft202012Validator(schema).iter_errors(instance))
        self.assertTrue(errors)

    def test_reconstruction_schema_requires_novel_third_round_rationale(self) -> None:
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema is not installed")
        instance = json.loads((ROOT / "templates" / "project" / "reconstruction-record.json").read_text(encoding="utf-8"))
        instance["asset_records"] = [{
            "id": "ASSET-001", "inventory_id": "INV-001", "strategy": "freeicon_then_huatu",
            "search": {"status": "stopped", "rounds": [
                {"round": 1, "query": "a", "sources": [], "candidates": []},
                {"round": 2, "query": "b", "sources": [], "candidates": []},
                {"round": 3, "query": "c", "sources": [], "novel_search_rationale": "", "candidates": []}
            ], "stop_reason": "max_rounds", "selected_candidate_id": None},
            "adaptation": None, "custom_redraw": None, "final_decision": "pending", "approved_asset_path": None,
            "sha256": None, "local_validation": {"status": "not_run", "context_preview_path": None, "overlay_path": None, "diff_path": None, "evidence": []}
        }]
        schema = json.loads((ROOT / "schemas" / "reconstruction-record.schema.json").read_text(encoding="utf-8"))
        errors = list(jsonschema.Draft202012Validator(schema).iter_errors(instance))
        self.assertTrue(errors)

    def test_reconstruction_semantics_count_retries_and_require_render_review(self) -> None:
        record = json.loads((ROOT / "templates" / "project" / "reconstruction-record.json").read_text(encoding="utf-8"))
        record["analysis"]["object_inventory"] = [{
            "id": "INV-001", "object_id": "OBJ-001", "category": "complex_icon", "scientific_ids": [],
            "bbox": {"x": 0, "y": 0, "width": 10, "height": 10, "coordinate_space": "reference_px"},
            "semantic_requirement": "target", "structural_requirement": "round", "style_requirement": "outline",
            "editability_requirement": "native paths", "complexity": "complex", "asset_record_id": "ASSET-001"
        }]
        record["asset_records"] = [{
            "id": "ASSET-001", "inventory_id": "INV-001", "strategy": "freeicon_then_huatu",
            "search": {"status": "stopped", "rounds": [{"round": 2, "query": "target", "sources": ["lucide"], "candidates": [{
                "id": "CAND-001", "source": "lucide", "source_asset_id": "target", "source_url": None,
                "downloaded_path": "assets/target.svg", "rendered_path": None, "actual_rendered": False, "sha256": None,
                "license": {"name": "ISC", "status": "verified", "source_url": None, "attribution": None}, "reviews": []
            }]}], "stop_reason": "suitable_candidate", "selected_candidate_id": "CAND-001"},
            "adaptation": None, "custom_redraw": None, "final_decision": "approved_freeicon",
            "approved_asset_path": "assets/target.svg", "sha256": None,
            "local_validation": {"status": "passed", "context_preview_path": "assets/target-context.png", "overlay_path": None, "diff_path": None, "evidence": ["checked"]}
        }]
        failures = VALIDATOR_MODULE.validate_reconstruction_record(record)
        self.assertTrue(any("sequential" in failure for failure in failures))
        self.assertTrue(any("actually rendered" in failure for failure in failures))
        self.assertTrue(any("missing review domains" in failure for failure in failures))

    def test_phase5_ready_rejects_unexecuted_illustrator(self) -> None:
        record = json.loads((ROOT / "templates" / "project" / "reconstruction-record.json").read_text(encoding="utf-8"))
        record["phase5_ready"] = True
        record["phase5_scope"] = "full"
        record["blocking_reasons"] = []
        failures = VALIDATOR_MODULE.validate_reconstruction_record(record)
        self.assertTrue(any("completed Huatu analysis" in failure for failure in failures))
        self.assertTrue(any("actual Illustrator execution" in failure for failure in failures))

    def test_limited_phase5_handoff_preserves_unavailable_adapter_fallback(self) -> None:
        record = json.loads((ROOT / "templates" / "project" / "reconstruction-record.json").read_text(encoding="utf-8"))
        record["analysis"]["status"] = "completed"
        record["drawing"]["mode"] = "unavailable"
        record["drawing"]["status"] = "unavailable"
        record["phase5_ready"] = True
        record["phase5_scope"] = "limited_unexecuted"
        record["blocking_reasons"] = ["Illustrator unavailable; validate only the unexecuted reconstruction package."]
        self.assertEqual(VALIDATOR_MODULE.validate_reconstruction_record(record), [])

    def test_text_objects_require_explicit_preserved_alignment(self) -> None:
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema is not installed")
        instance = json.loads((ROOT / "tests" / "fixtures" / "smoke-figure-spec.json").read_text(encoding="utf-8"))
        instance["objects"][2].pop("text_layout")
        schema = json.loads((ROOT / "schemas" / "figure-spec.schema.json").read_text(encoding="utf-8"))
        errors = list(jsonschema.Draft202012Validator(schema).iter_errors(instance))
        self.assertTrue(errors)

    def test_external_tool_versions_are_pinned_without_config_overwrite(self) -> None:
        lock = json.loads((ROOT / "adapters" / "external-tools.lock.json").read_text(encoding="utf-8"))
        self.assertEqual(lock["tools"]["huatu"]["version"], "1.1.0")
        self.assertEqual(lock["tools"]["freeicon-mcp"]["package"], "freeicon-mcp@0.1.4")
        self.assertIn("without explicit authority", lock["configuration_policy"])

    def test_adapter_config_keeps_external_tools_out_of_render_fallback(self) -> None:
        config = json.loads((ROOT / "adapters" / "adapter-config.json").read_text(encoding="utf-8"))
        self.assertEqual(config["selection_order"], ["connected", "native", "bundled_mcp", "manual"])
        self.assertIn("never", config["configuration_policy"])
        self.assertIn("never an Illustrator adapter replacement", config["external_tools_role"])

    def test_skill_local_links_exist(self) -> None:
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        for relative in re.findall(r"\]\(([^)]+)\)", text):
            if "://" not in relative:
                with self.subTest(relative=relative):
                    self.assertTrue((ROOT / relative).exists())

    def test_mcp_initialize_and_tools_list(self) -> None:
        messages = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
        ]
        run = subprocess.run(
            [sys.executable, str(ROOT / "adapters" / "mcp" / "server.py")],
            input="".join(json.dumps(m) + "\n" for m in messages),
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(run.returncode, 0, run.stderr)
        replies = [json.loads(line) for line in run.stdout.splitlines() if line.strip()]
        self.assertEqual(replies[0]["result"]["serverInfo"]["name"], "scientific-figure-design-illustrator")
        names = {tool["name"] for tool in replies[1]["result"]["tools"]}
        self.assertEqual(names, {"illustrator_doctor", "illustrator_render"})

    def test_status_does_not_claim_illustrator_verification(self) -> None:
        status = (ROOT / "IMPLEMENTATION_STATUS.md").read_text(encoding="utf-8")
        self.assertIn("not tested against a local Adobe Illustrator instance", status)


if __name__ == "__main__":
    unittest.main()
