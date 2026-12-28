"""Synthetic, file-only checks. No study data, inference or external service."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/validate_joint_review_plan.py"
SPEC = importlib.util.spec_from_file_location("prediction_review", SCRIPT)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)
EXAMPLE = ROOT / "assets/clinical-prediction-plan.example.json"


class ClinicalPredictionTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        self.schema = Draft202012Validator(json.loads(validator.SCHEMA_PATH.read_text(encoding="utf-8")))
        self.context = self.plan["prediction"]

    def scope(self, tasks, features, target="prognosis"):
        self.context.update(target=target, tasks=tasks, features=features)
        return set().union(*validator.prediction_requirements(self.context).values())

    def accept_through(self, last):
        for package in self.plan["review_packages"]:
            package.update(status="accepted", human_decision_reference="decision.json",
                           authority_references=["synthetic-evidence.json"])
            if package["package_id"] == last:
                break

    def codes(self):
        return {issue["code"] for issue in validator.validate_cross_fields(self.plan)}

    def test_named_plan_cli_preserves_source_and_pending_is_not_acceptance(self):
        before = EXAMPLE.read_bytes()
        result = subprocess.run([sys.executable, "-B", str(SCRIPT), "--plan", str(EXAMPLE)],
                                capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(result.stdout), {"result": "valid", "issues": []})
        self.assertEqual(before, EXAMPLE.read_bytes())
        self.accept_through("P1")
        self.assertIn("prediction_unresolved", self.codes())

    def test_development_only(self):
        self.assertEqual(self.scope(["development"], []), {
            "target_timing", "input_availability", "partition_integrity", "missing_inputs",
            "development_information", "internal_validation", "performance",
            "applicability", "clinical_claims"})

    def test_external_only_does_not_train(self):
        checks = self.scope(["external_evaluation"], ["multiple_sources"])
        self.assertLessEqual({"precision", "untouched_evaluation", "source_mapping"}, checks)
        self.assertNotIn("development_information", checks)

    def test_repeated_is_not_necessarily_alerting(self):
        checks = self.scope(["development"], ["repeated"])
        self.assertLessEqual({"risk_set", "outcome_observation"}, checks)
        self.assertNotIn("alarm_accounting", checks)
        self.assertIn("alarm_accounting", self.scope(["development"], ["alerts"]))

    def test_diagnostic_and_survival(self):
        self.assertIn("reference_standard", self.scope(["comparison"], [], "diagnosis"))
        for feature in ("time_to_event", "competing_events"):
            self.assertIn("outcome_observation", self.scope(["development"], [feature]))

    def test_update_increment_comparison(self):
        checks = self.scope(["update", "external_evaluation", "incremental_value"],
                            ["machine_learning"])
        self.assertLessEqual({"comparison_fairness", "update_separation", "tuning_isolation",
                              "untouched_evaluation", "internal_validation"}, checks)

    def test_incomplete_check_set_or_out_of_order(self):
        del self.context["checks"]["input_availability"]
        self.assertIn("prediction_checks", self.codes())
        self.plan["review_packages"].reverse()
        self.assertIn("prediction_order", self.codes())

    def test_problems_cannot_be_accepted_or_bypassed(self):
        checks = self.context["checks"]
        for key in checks:
            checks[key] = "reviewed"
        self.accept_through("R3")
        self.assertEqual(self.codes(), set())
        for key in checks:
            with self.subTest(key=key):
                checks[key] = "concern"
                self.assertIn("prediction_unresolved", self.codes())
                checks[key] = "reviewed"
        checks["input_availability"] = "limited"
        self.assertIn("prediction_limit", self.codes())
        self.plan["review_packages"][3]["notes"] = ["Restrict to available sources."]
        self.assertFalse(self.codes())
        self.plan["review_packages"][3]["status"] = "reopened"
        self.assertIn("prediction_dependency", self.codes())

    def test_evidence_and_results_are_required(self):
        self.accept_through("R4")
        self.plan["review_packages"][1]["authority_references"] = []
        self.assertLessEqual({"prediction_dependency", "prediction_results"}, self.codes())
        self.plan["review_packages"][1]["authority_references"] = ["../example.json"]
        self.assertIn("unsafe_project_reference", self.codes())

    def test_version_and_scope_are_bound(self):
        self.assertTrue(self.schema.is_valid(self.plan))
        for key, value in (("schema_version", "1.0.0"), ("prediction", None)):
            self.assertFalse(self.schema.is_valid(dict(self.plan, **{key: value})))
        for task in ("association", "randomized_trial", "causal_effect", "formatting"):
            self.context["tasks"] = [task]
            self.assertFalse(self.schema.is_valid(self.plan))

    def test_no_implicit_migration_or_automatic_selection(self):
        base = json.loads((ROOT / "tests/fixtures/joint_review_plan/valid/default_observational_draft.json").read_text())
        self.assertTrue(self.schema.is_valid(base))
        self.assertFalse(self.schema.is_valid(dict(base, prediction=self.context)))
        base["review_packages"][0]["package_id"] = "P1"
        self.assertFalse(self.schema.is_valid(base))
        self.plan["profile"]["profile_selection_human_decision_reference"] = None
        self.assertIn("missing_human_decision_reference", self.codes())

    def test_assistant_entry_and_linked_checks(self):
        entry = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("references/clinical-prediction.md", entry)
        self.assertIn("Never add methods to the first navigator response", entry)
        text = (ROOT / "references/clinical-prediction.md").read_text(encoding="utf-8")
        for item in ("Pure association", "existing Study", "diagnosis", "prognosis",
                     "Critical check", "clinical-prediction-review.md", "manuscript-writing-and-linked-review.md"):
            self.assertIn(item.lower(), (entry + text).lower())
        guide = (ROOT / "references/clinical-prediction-review.md").read_text(encoding="utf-8")
        for key in self.context["checks"]:
            self.assertIn(key, guide)

    def test_complete_synthetic_review_and_reopen_bounds(self):
        for key in self.context["checks"]:
            self.context["checks"][key] = "reviewed"
        self.accept_through("R10")
        unit = dict(unit_id="synthetic-cohort", assembly_mode="parallel",
                    status="accepted", display_reconciliation_status="completed",
                    authority_references=["run.json"], display_references=["flow.svg"],
                    claim_references=["results.md"])
        self.plan["review_packages"][8]["results_work_units"] = [unit]
        self.assertTrue(self.schema.is_valid(self.plan))
        self.assertFalse(self.codes())
        unit["display_reconciliation_status"] = "pending"
        self.assertIn("prediction_results", self.codes())
        unit["display_reconciliation_status"] = "not_required"
        self.assertIn("prediction_results", self.codes())
        unit["display_references"] = []
        self.assertFalse(self.codes())
        self.plan["profile"]["profile_selection_human_decision_reference"] = " ../decision.json"
        self.assertIn("unsafe_project_reference", self.codes())

    def test_release_record_stays_commit_neutral(self):
        release = ROOT / "system/11_distribution_installation_and_release"
        record = json.loads((release / "V1_22_RELEASE_CONTROL_CANDIDATE.json").read_text())
        schema = json.loads((release / "release_control_record.schema.json").read_text())
        Draft202012Validator(schema).validate(record)
        self.assertEqual(record["candidate_identity"]["intended_tag"], "v1.22.0")
        self.assertEqual(record["candidate_identity"]["exact_commit"], "0" * 40)
        self.assertIsNone(record["c4_release_authorization_reference"])
        self.assertIsNone(record["post_release_verification_reference"])
