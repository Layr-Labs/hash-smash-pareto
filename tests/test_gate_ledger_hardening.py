"""Malformed-ledger rejection, host cross-check, gate cost rubric, workflow gating and parity."""

from copy import deepcopy
import http.server
import json
import os
from pathlib import Path
import threading
import unittest
from unittest.mock import patch

from judge import gate_ledger_review as review
from judge import lanes
from judge.prompts import load_system_prompt
from pareto import gate_ledger as switch
from scripts import frozen_pareto_results as frozen
from scripts import frozen_pareto_results_v2 as frozen_v2
from scripts import gate_ledger_engine as engine
from scripts import pareto_gate_ledger as live
from tests import gate_ledger_fixtures as fx
from tests import inactive_parity
from tests.test_gate_ledger_pipeline import ALL, Harness, evaluation
from verifier.errors import VerificationError

ROOT = Path(__file__).resolve().parents[1]
LINES = fx.lines()


def malformed(mutate):
    value = deepcopy(fx.ledger())
    mutate(value)
    return json.dumps(value).encode()


MALFORMED = {
    "cap table is a list": malformed(lambda v: v["categories"][0]["cap"].update(table=[])),
    "count_basis is an object": malformed(lambda v: v["categories"][0].update(count_basis={})),
    "op is a list": malformed(lambda v: v["categories"][0].update(count={"op": [], "value": "1"})),
    "100k-deep nesting": b"[" * 100000 + b"]" * 100000,
}


class MalformedLedgerTests(unittest.TestCase):
    def test_engine_rejects_each_shape_with_a_verification_error(self):
        proof = fx.PROOF.encode()
        for name, data in MALFORMED.items():
            with self.subTest(name), self.assertRaises(VerificationError):
                engine.evaluate_bytes(data, proof)

    def test_pipeline_writes_a_rejection_and_exits_zero(self):
        for name, data in MALFORMED.items():
            with self.subTest(name):
                harness = Harness(self)
                self.assertLessEqual(len(data), engine.MAX_LEDGER_BYTES)
                (harness.candidate / "gate-ledger.json").write_bytes(data)
                self.assertEqual(harness.run(ALL, evaluation()), [0, 0, 0, 0])
                outcome = harness.outcome()
                self.assertFalse(outcome["valid"])
                self.assertIn("Gate ledger rejected at intake", outcome["reason"])
                self.assertEqual(harness.judge_calls, 0)
                self.assertFalse(harness.score()["valid"])

    def test_deeply_nested_claim_is_a_rejection(self):
        harness = Harness(self)
        # Small enough for the claim size limit, deep enough to exceed the parser recursion.
        (harness.candidate / "claim.json").write_bytes(b"[" * 30000 + b"]" * 30000)
        codes = harness.run(["intake"], evaluation())
        self.assertEqual(codes, [0])
        self.assertFalse(harness.outcome()["valid"])
        self.assertIn("nesting exceeds the parser limit", harness.outcome()["reason"])

    def test_memory_penalty_uses_an_exact_upward_context(self):
        # 28-digit default arithmetic would round this sum down to ...000000000000.
        time_log2 = "123456789012345.000000000000"
        self.assertEqual(engine.upward_score(time_log2, "20.0000000000000000000000000000000000001"),
                         "123456789012345.000000000001")
        self.assertEqual(engine.upward_score("10.000000000000", "11"), "10.000000000000")
        with self.assertRaises(VerificationError):
            engine.evaluate(dict(fx.ledger(), memory_log2_bytes="1" * 7), LINES)


class HostCrossCheckTests(unittest.TestCase):
    def evidence(self, ledger):
        result = engine.evaluate(ledger, LINES)
        return {"submission": {"gate_ledger": ledger,
                               "proof_markdown_line_numbered": "\n".join(LINES),
                               "untrusted_experiment_source_texts": {}},
                "engine_result": result}

    def test_accept_with_a_higher_extracted_count_becomes_a_reject(self):
        ledger = fx.ledger()
        evidence = self.evidence(ledger)
        accepted = fx.review_for(ledger)
        accepted["category_checks"][0]["extracted_count"] = str(
            int(accepted["category_checks"][0]["extracted_count"]) + 1)
        review.validate_review(accepted, evidence)
        converted, items = review.host_cross_check(accepted, evidence)
        self.assertEqual(items, [ledger["categories"][0]["id"]])
        self.assertEqual(converted["verdict"], "reject")
        self.assertEqual(converted["findings"][-1]["kind"], "count")
        self.assertEqual(converted["findings"][-1]["severity"], "blocking")
        review.validate_review(converted, evidence)
        self.assertEqual(accepted["verdict"], "accept")  # input untouched
        self.assertIn("Host cross-check", review.rejection_reason(converted))

    def test_lower_bound_matching_and_rejects_are_left_alone(self):
        ledger = fx.ledger()
        ledger["categories"][0]["count_basis"] = "lower_bound"
        ledger = fx.finalize(ledger)
        evidence = self.evidence(ledger)
        accepted = fx.review_for(ledger)
        accepted["category_checks"][0]["extracted_count"] = "9" * 40
        self.assertEqual(review.host_cross_check(accepted, evidence)[1], [])
        exact = fx.review_for(fx.ledger())
        self.assertEqual(review.host_cross_check(exact, self.evidence(fx.ledger()))[1], [])
        rejected = fx.review_for(fx.ledger(), "reject")
        rejected["category_checks"][0]["extracted_count"] = "9" * 40
        self.assertEqual(review.host_cross_check(rejected, self.evidence(fx.ledger()))[0], rejected)

    def test_target_compressions_are_cross_checked(self):
        ledger = fx.ledger()
        accepted = fx.review_for(ledger)
        accepted["target_compression_check"]["extracted_count"] = "1"
        self.assertEqual(review.host_cross_check(accepted, self.evidence(ledger))[1], ["target_compressions"])

    def test_pipeline_rejects_with_the_host_finding(self):
        harness = Harness(self)
        original = fx.review_for

        def understated(value, verdict="accept"):
            result = original(value, verdict)
            result["category_checks"][1]["extracted_count"] = str(
                int(result["category_checks"][1]["extracted_count"]) * 2)
            return result

        with patch.object(fx, "review_for", understated):
            self.assertEqual(harness.run(ALL, evaluation()), [0, 0, 0, 0])
        dossier = json.loads((harness.paths.work / live.ACCOUNTING_FILE).read_text())
        self.assertEqual((dossier["judge_verdict"], dossier["verdict"]), ("accept", "reject"))
        self.assertIn("Host cross-check", harness.outcome()["reason"])
        self.assertFalse(harness.score()["valid"])


class CostRubricTests(unittest.TestCase):
    def test_inactive_prompts_are_the_v1_rubrics(self):
        for stage in lanes.LANE_STAGES:
            prompt = load_system_prompt(stage, "cost-skeptic-v1")
            rubric = (lanes.PROMPT_DIR / f"{stage.replace('_', '-')}-v1.md").read_text().strip()
            self.assertIn(f"REVIEW STAGE: {stage}\n{rubric}\n", prompt)
        self.assertNotIn("collision-gates-v2", load_system_prompt("lane_cost", "cost-skeptic-v1"))

    def test_activated_cost_lane_uses_the_gate_rubric_only(self):
        before = {stage: load_system_prompt(stage, "formal-proof-v1") for stage in lanes.LANE_STAGES}
        with lanes.rubric_overrides(switch.VALIDITY_RUBRICS):
            during = {stage: load_system_prompt(stage, "formal-proof-v1") for stage in lanes.LANE_STAGES}
        self.assertEqual(before, {stage: load_system_prompt(stage, "formal-proof-v1") for stage in lanes.LANE_STAGES})
        changed = [stage for stage in lanes.LANE_STAGES if before[stage] != during[stage]]
        self.assertEqual(changed, ["lane_cost"])
        self.assertIn("canonical-complete-hash-equivalents", during["lane_cost"])
        self.assertNotIn("conversion to target-compressions", during["lane_cost"])
        with self.assertRaises(ValueError), lanes.rubric_overrides({"lane_cost": "../x.md"}):
            pass

    def test_gate_path_judges_under_the_override_and_the_switch_pins_it(self):
        seen = []
        harness = Harness(self)
        from scripts import pareto_pipeline as pipeline
        with patch.object(pipeline, "ROOT", harness.root), \
                patch.object(pipeline, "select_track", return_value=harness.track), \
                patch.object(pipeline.original.RunPaths, "for_track", return_value=harness.paths), \
                patch.object(pipeline.original, "run_judge",
                             side_effect=lambda _p: seen.append(dict(lanes._RUBRIC_OVERRIDES)) or 0), \
                patch.dict(os.environ, {"YUKON_EVALUATION": json.dumps(evaluation())}):
            pipeline.run("intake", "blake3")
            pipeline.run("judge", "blake3")
        with patch.object(pipeline, "ROOT", harness.root), \
                patch.object(pipeline.original.RunPaths, "for_track", return_value=harness.paths), \
                patch.object(pipeline, "select_track", return_value=harness.track), \
                patch.object(pipeline.original, "run_judge",
                             side_effect=lambda _p: seen.append(dict(lanes._RUBRIC_OVERRIDES)) or 0), \
                patch.dict(os.environ, {"YUKON_EVALUATION": json.dumps(evaluation(active=False))}):
            pipeline.run("judge", "blake3")
        self.assertEqual(seen, [switch.VALIDITY_RUBRICS, {}])
        pins = {row["path"] for row in switch.pinned_files()}
        self.assertIn("judge/prompts/lane-cost-v2.md", pins)


class WorkflowGatingTests(unittest.TestCase):
    def classify(self, request, family="blake3"):
        output = ROOT / "pareto/.yukon-test-classify.txt"
        self.addCleanup(output.unlink, missing_ok=True)
        with patch.dict(os.environ, {"YUKON_EVALUATION": json.dumps(request)}):
            self.assertEqual(frozen_v2.main(["classify", "--family", family, "--github-output", str(output)]), 0)
        return dict(line.split("=", 1) for line in output.read_text().splitlines())

    def test_accounting_job_runs_only_for_the_activated_envelope(self):
        self.assertEqual(self.classify(evaluation(active=False)), {"retained": "false", "gate_ledger": "false"})
        self.assertEqual(self.classify(evaluation()), {"retained": "false", "gate_ledger": "true"})
        base = {"policies": __import__("pareto.scoring", fromlist=["x"]).evaluation_policies("poseidon"),
                "fields": {"scores": True, "validity": True}}
        self.assertEqual(self.classify(base, "poseidon"), {"retained": "false", "gate_ledger": "false"})
        workflow = (ROOT / ".github/workflows/pareto-review.yml").read_text()
        accounting = workflow.split("  accounting:\n", 1)[1].split("  score:\n", 1)[0]
        self.assertIn("if: needs.classify.outputs.gate_ledger == 'true'", accounting)
        score = workflow.split("  score:\n", 1)[1]
        self.assertIn("needs.accounting.result == 'skipped' && needs.classify.outputs.gate_ledger != 'true'", score)
        self.assertIn("name: hashsmash-review-${{ inputs.family }}-pareto", score)
        self.assertNotIn("AWS_BEARER_TOKEN_BEDROCK", score)


class RedirectTests(unittest.TestCase):
    def test_cross_host_redirect_strips_authorization(self):
        seen = {}

        class Target(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                seen["target"] = self.headers.get("Authorization")
                self.send_response(200)
                self.send_header("Content-Length", "2")
                self.end_headers()
                self.wfile.write(b"ok")

            def log_message(self, *_):
                pass

        target = http.server.HTTPServer(("127.0.0.1", 0), Target)

        class Origin(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                seen["origin"] = self.headers.get("Authorization")
                self.send_response(302)
                self.send_header("Location", f"http://localhost:{target.server_port}/asset")
                self.send_header("Content-Length", "0")
                self.end_headers()

            def log_message(self, *_):
                pass

        origin = http.server.HTTPServer(("127.0.0.1", 0), Origin)
        for server in (origin, target):
            threading.Thread(target=server.serve_forever, daemon=True).start()
            self.addCleanup(server.server_close)
            self.addCleanup(server.shutdown)
        body = frozen._read_url(f"http://127.0.0.1:{origin.server_port}/release", "SECRET", maximum=10)
        self.assertEqual(body, b"ok")
        self.assertEqual(seen, {"origin": "Bearer SECRET", "target": None})


class InactiveParityTests(unittest.TestCase):
    def test_inactive_scores_equal_master_for_every_family(self):
        golden = json.loads((ROOT / "tests/fixtures/inactive-score-parity-845d9566.json").read_text())
        current = inactive_parity.run_all(ROOT)
        self.assertEqual(sorted(current), ["blake3", "poseidon", "sha256", "sha3-256"])
        for family in current:
            with self.subTest(family):
                self.assertEqual(inactive_parity.comparable(current[family]),
                                 inactive_parity.comparable(golden[family]))
                self.assertTrue(current[family]["valid"])
                self.assertIsNotNone(current[family]["scores"])


if __name__ == "__main__":
    unittest.main()
