from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from retina_agent import Agent, Case, evaluate, validated


class AgentTests(TestCase):
    def test_untrusted_proposal_cannot_override_quality(self):
        def unexpected(_case):
            self.fail("Prediction tool must not run")
        report = Agent(unexpected, propose=lambda *_: "predict").assess(Case("a", "fail", None))
        self.assertTrue(report["planner_disagreed"])
        self.assertEqual(report["status"], "image_unusable")

    def test_backend_timeout_falls_back(self):
        def timeout(_case):
            raise TimeoutError
        self.assertEqual(Agent(timeout).assess(Case("a", "pass", None))["status"], "model_unavailable")

    def test_nan_is_rejected(self):
        self.assertIsNone(validated({"score": float("nan"), "deferred": False, "model_version": "x"}))

    def test_evaluation_checks_sources_and_tool_calls(self):
        with TemporaryDirectory() as directory:
            rows = evaluate(Path(__file__).with_name("scenarios.json"), Path(directory))
            guarded = [row for row in rows if row["strategy"] == "guarded"]
            self.assertTrue(all(row["exact_sources"] and row["exact_facts"] and row["exact_tool_sequence"]
                                and row["correct_status"] for row in guarded))
            self.assertGreater(sum(row["unnecessary_prediction"] for row in rows), 0)
