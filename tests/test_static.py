from __future__ import annotations

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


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
