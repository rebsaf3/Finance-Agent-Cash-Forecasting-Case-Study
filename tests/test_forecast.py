"""Behavioral tests for financial correctness and fail-closed input handling."""

import json
import subprocess
import sys
import tempfile
import unittest
from copy import deepcopy
from decimal import localcontext
from pathlib import Path

from finance_demo.forecast import evaluate

ROOT = Path(__file__).resolve().parents[1]
BASE = json.loads(
    (ROOT / "demos/scenarios/scenario_01_forecast_ok.json").read_text(encoding="utf-8")
)


class ForecastTests(unittest.TestCase):
    def setUp(self):
        self.request = deepcopy(BASE)

    def assert_blocked(self, code, *, status="blocked_validation"):
        result = evaluate(self.request)
        self.assertEqual(result["status"], status, result)
        self.assertIn(code, [gap["code"] for gap in result["gaps"]])
        self.assertEqual(result["forecast"], [])
        self.assertFalse(result["audit"]["calculation_performed"])
        return result

    def test_known_cash_waterfall(self):
        result = evaluate(self.request)
        self.assertEqual(result["status"], "completed")
        self.assertEqual(
            [row["ending_balance"] for row in result["forecast"]],
            ["105000.00", "75000.00", "110000.00"],
        )
        self.assertEqual(result["summary"]["lowest_balance_date"], "2026-02-10")
        self.assertEqual(result["forecast"][1]["inflows"], "0.00")
        self.assertEqual(result["forecast"][0]["transaction_ids"], ["txn_001", "txn_002"])

    def test_exact_decimal_cents(self):
        self.request["inputs"]["opening_balance"]["amount"] = "0.10"
        self.request["inputs"]["transactions"] = [self.request["inputs"]["transactions"][0]]
        self.request["inputs"]["transactions"][0]["amount"] = "0.20"
        self.assertEqual(evaluate(self.request)["summary"]["closing_balance"], "0.30")

    def test_caller_decimal_precision_cannot_change_results(self):
        with localcontext() as context:
            context.prec = 2
            self.assertEqual(evaluate(self.request)["summary"]["closing_balance"], "110000.00")
            self.assertEqual(context.prec, 2)

    def test_selection_gate_cannot_be_overridden(self):
        self.request["selection"] = {}
        self.request["required_selection"] = []
        self.request["constraints"] = {"require_disambiguation": False}
        self.request["inputs"] = "must never be read"
        result = evaluate(self.request)
        self.assertEqual(result["status"], "needs_selection")
        self.assertEqual(
            result["missing_selection"], ["workbook", "forecast_horizon", "entity", "currency"]
        )
        self.assertFalse(result["audit"]["calculation_performed"])

    def test_missing_opening(self):
        del self.request["inputs"]["opening_balance"]
        self.assert_blocked("missing_opening_balance")

    def test_stale_and_future_sources(self):
        for timestamp in ("2026-02-07T17:59:59Z", "2026-02-08T18:00:01Z"):
            with self.subTest(timestamp=timestamp):
                self.request["inputs"]["sources"][0]["updated_at"] = timestamp
                self.assert_blocked("source_freshness")

    def test_exact_freshness_boundary_and_offset(self):
        self.request["inputs"]["sources"][0]["updated_at"] = "2026-02-07T12:00:00-06:00"
        self.assertEqual(evaluate(self.request)["status"], "completed")

    def test_unapproved_and_unknown_sources(self):
        self.request["inputs"]["sources"][0]["approved"] = False
        self.assert_blocked("unapproved_source")
        self.request = deepcopy(BASE)
        self.request["inputs"]["transactions"][0]["source_id"] = "unlisted"
        self.assert_blocked("unknown_source")

    def test_source_scope_mismatch(self):
        for field in ("workbook", "currency", "entity"):
            with self.subTest(field=field):
                self.request = deepcopy(BASE)
                self.request["inputs"]["sources"][0][field] = "other"
                self.assert_blocked("source_scope_mismatch")

    def test_duplicate_transaction(self):
        self.request["inputs"]["transactions"].append(
            deepcopy(self.request["inputs"]["transactions"][0])
        )
        self.assert_blocked("duplicate_or_invalid_id")

    def test_missing_duplicate_and_extra_coverage(self):
        for coverage in (
            ["2026-02-09"],
            ["2026-02-09"] * 3,
            BASE["inputs"]["coverage_dates"] + ["2026-02-12"],
        ):
            with self.subTest(coverage=coverage):
                self.request["inputs"]["coverage_dates"] = coverage
                self.assert_blocked("incomplete_coverage")

    def test_actual_forecast_labels_and_assumptions(self):
        self.request["inputs"]["transactions"][0]["classification"] = "actual"
        self.assert_blocked("classification_mismatch")
        self.request = deepcopy(BASE)
        self.request["inputs"]["transactions"][0]["assumption"] = " "
        self.assert_blocked("missing_assumption")

    def test_historical_actuals(self):
        self.request["as_of"] = "2026-02-09T18:00:00Z"
        self.request["inputs"]["sources"][0]["updated_at"] = "2026-02-09T17:00:00Z"
        for item in self.request["inputs"]["transactions"]:
            if item["date"] == "2026-02-09":
                item["classification"] = "actual"
                del item["assumption"]
        result = evaluate(self.request)
        self.assertEqual(result["status"], "completed")
        self.assertEqual(
            [row["classification"] for row in result["forecast"]],
            ["actual", "forecast", "forecast"],
        )

    def test_money_rejects_floats_nonfinite_precision_and_negative_magnitudes(self):
        for value in (
            0.1,
            100,
            True,
            "NaN",
            "Infinity",
            "1e3",
            "1.001",
            "-1.00",
            "1000000000000.00",
            "01.00",
        ):
            with self.subTest(value=value):
                self.request["inputs"]["transactions"][0]["amount"] = value
                self.assert_blocked("invalid_contract", status="invalid_request")

    def test_date_and_timestamp_contract(self):
        for timestamp in ("2026-02-08T18:00:00", "not-a-date"):
            with self.subTest(timestamp=timestamp):
                self.request["as_of"] = timestamp
                self.assert_blocked("invalid_contract", status="invalid_request")

    def test_outside_horizon(self):
        self.request["inputs"]["transactions"][0]["date"] = "2026-02-12"
        self.assert_blocked("date_outside_horizon")

    def test_opening_date_mismatch(self):
        self.request["inputs"]["opening_balance"]["date"] = "2026-02-08"
        self.assert_blocked("opening_date_mismatch")

    def test_horizon_limits(self):
        for end in ("2026-02-08", "2026-03-12", "2026-02-30"):
            with self.subTest(end=end):
                self.request["selection"]["forecast_horizon"]["end"] = end
                self.assert_blocked("invalid_contract", status="invalid_request")

    def test_large_transaction_warning_preserves_calculation(self):
        self.request["inputs"]["transactions"][2]["amount"] = "75000.00"
        result = evaluate(self.request)
        self.assertEqual(result["status"], "completed_with_warnings")
        self.assertEqual(result["summary"]["lowest_balance"], "30000.00")
        self.assertIn("large_transaction", [warning["code"] for warning in result["warnings"]])

    def test_negative_cash_is_visible(self):
        self.request["inputs"]["opening_balance"]["amount"] = "-1.00"
        result = evaluate(self.request)
        self.assertEqual(result["status"], "completed_with_warnings")
        self.assertIn("negative_balance", [warning["code"] for warning in result["warnings"]])

    def test_explicit_zero_activity(self):
        self.request["inputs"]["transactions"] = []
        self.assertEqual(evaluate(self.request)["summary"]["closing_balance"], "100000.00")

    def test_request_is_not_mutated_and_order_is_irrelevant(self):
        original = deepcopy(self.request)
        first = evaluate(self.request)
        self.assertEqual(self.request, original)
        self.request["inputs"]["transactions"].reverse()
        self.assertEqual(evaluate(self.request), first)

    def test_variance_boundary_is_explicit(self):
        request = {"run_id": "variance", "intent": "explain_variance", "selection": {}}
        self.assertEqual(evaluate(request)["status"], "needs_selection")
        request["selection"] = {"baseline_run_id": "a", "comparison_run_id": "b"}
        self.assertEqual(evaluate(request)["status"], "invalid_request")

    def test_malformed_structures_do_not_escape_as_exceptions(self):
        for request in (
            None,
            [],
            {},
            {"run_id": "bad", "intent": "generate_cash_forecast", "selection": []},
        ):
            with self.subTest(request=request):
                self.assertEqual(evaluate(request)["status"], "invalid_request")
        for field, value in (
            ("sources", None),
            ("sources", [{}]),
            ("transactions", [None]),
            ("coverage_dates", {}),
        ):
            with self.subTest(field=field, value=value):
                self.request = deepcopy(BASE)
                self.request["inputs"][field] = value
                self.assert_blocked("invalid_contract", status="invalid_request")

    def test_recorded_runs_match_scenarios(self):
        for path in sorted((ROOT / "demos/scenarios").glob("*.json")):
            with self.subTest(path=path.name):
                request = json.loads(path.read_text(encoding="utf-8"))
                expected = json.loads(
                    (ROOT / "demos/runs" / f"{request['run_id']}.json").read_text(encoding="utf-8")
                )
                self.assertEqual(evaluate(request), expected)

    def test_cli_outputs_json(self):
        run = subprocess.run(
            [sys.executable, "-m", "finance_demo", "demos/scenarios/scenario_01_forecast_ok.json"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(json.loads(run.stdout)["summary"]["closing_balance"], "110000.00")

    def test_cli_rejects_duplicate_keys_broken_json_and_nonstandard_constants(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bad.json"
            for content in (
                '{"run_id":"a","run_id":"b"}',
                "{",
                '{"extra":NaN}',
                '{"extra":Infinity}',
            ):
                with self.subTest(content=content):
                    path.write_text(content, encoding="utf-8")
                    run = subprocess.run(
                        [sys.executable, "-m", "finance_demo", str(path)],
                        cwd=ROOT,
                        capture_output=True,
                        text=True,
                        check=False,
                    )
                    self.assertEqual(run.returncode, 2)
                    self.assertIn("Cannot read scenario", run.stderr)


if __name__ == "__main__":
    unittest.main()
