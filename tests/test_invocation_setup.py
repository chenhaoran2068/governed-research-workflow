"""Synthetic fixtures only. No host installation or model call."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
BLOCK = (ROOT / "assets/AGENTS.research.template.md").read_text(encoding="utf-8")
CHECK = ROOT / "scripts/verify_startup_instructions.py"


class InvocationSetupTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.path = self.root / "AGENTS.md"

    def run_check(self, path, code):
        result = subprocess.run([sys.executable, "-B", str(CHECK), "--file", str(path)],
                                text=True, capture_output=True, cwd=self.root)
        self.assertEqual(result.returncode, code, result.stderr)
        self.assertFalse(result.stderr)
        self.assertNotIn("owner-text", result.stdout)
        self.assertNotIn(str(self.root), result.stdout)
        if code != 2:
            self.assertIn("invocation not verified", result.stdout)

    def test_exact_block_no_mutation(self):
        for name in ("AGENTS.md", "AGENTS.override.md"):
            path = self.root / name
            text = "owner-text\n" + BLOCK + "\nother policy"
            data = text.replace("\n", "\r\n").encode("utf-8-sig")
            path.write_bytes(data)
            self.run_check(path, 0)
            self.assertEqual(path.read_bytes(), data)

    def test_manual_review(self):
        for text in ("owner-text", BLOCK * 2, BLOCK.replace("Route:", "route:"),
                     BLOCK.replace("routing-v1", "routing-v0"), BLOCK.split("<!-- END")[0],
                     "    " + BLOCK, BLOCK + "<!-- BEGIN governed-research-workflow:routing-v2 -->"):
            self.path.write_bytes(text.encode())
            self.run_check(self.path, 1)

    def test_refuse_other_targets(self):
        for path in (self.path, "AGENTS.md", self.root / "other.md",
                     self.root / "child" / ".." / "AGENTS.md"):
            self.run_check(path, 2)
        self.path.mkdir()
        self.run_check(self.path, 2)
        self.assertEqual(list(self.root.iterdir()), [self.path])

    def test_refuse_invalid_input(self):
        for data in (b"\xff", b"\0", b"a" * (1024**2 + 1)):
            self.path.write_bytes(data)
            self.run_check(self.path, 2)

    def test_reject_links(self):
        target = self.root / "owner-text"
        target.write_text(BLOCK, encoding="utf-8")
        try:
            self.path.symlink_to(target)
        except OSError:
            self.skipTest("links unavailable")
        self.run_check(self.path, 2)

    def test_template_and_controls(self):
        self.assertFalse((ROOT / "AGENTS.md").exists())
        self.assertEqual(BLOCK.count("<!--"), 2)
        for route in ("insufficient_information", "v1_8_primary_route_candidate",
                      "v1_8_with_specialist_review", "specialist_module_required"):
            self.assertIn("- " + chr(96) + "Route: " + route + chr(96) + "\n", BLOCK)
        guide = (ROOT / "references/invocation-setup.md").read_text(encoding="utf-8")
        for phrase in ("<approved-project>/.agents/skills/", "Systems/governed-research-workflow/",
                       "manual", "Workspace (recommended)", "Global (optional)", "approval",
                       "No choice means no write", "backup", "override", "unverified",
                       "nested repositories", "rollback", CHECK.name):
            self.assertIn(phrase, guide)
        for term in ("$governed-research-workflow", "references/clinical-prediction.md",
                     "never restart intake", "association-only", "formatting", "paper alone"):
            self.assertIn(term, BLOCK)

    def test_release_control(self):
        folder = ROOT / "system/11_distribution_installation_and_release"
        record = json.loads((folder / "V1_23_RELEASE_CONTROL_CANDIDATE.json").read_text(encoding="utf-8"))
        schema = json.loads((folder / "release_control_record.schema.json").read_text(encoding="utf-8"))
        Draft202012Validator(schema).validate(record)
        self.assertEqual(record["candidate_identity"]["intended_tag"], "v1.23.0")
        self.assertEqual(record["candidate_identity"]["exact_commit"], "0" * 40)
        self.assertIsNone(record["c4_release_authorization_reference"])
        self.assertIsNone(record["post_release_verification_reference"])
