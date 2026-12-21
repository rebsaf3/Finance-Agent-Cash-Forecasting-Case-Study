# Test pack

This pack combines executable evidence with human review. All fixtures are synthetic; results establish behavior of this reference demo, not production agent quality.

## Run automated checks

```console
python scripts/check_repository.py
python -m unittest discover -s tests -p "test_*.py" -v
```

The tests require only Python 3.12 or newer and the repository root as the working directory. They do not contact external services or install dependencies. The [CI workflow](../.github/workflows/quality.yml) configures the same checks for Python 3.12–3.14 on Ubuntu and Windows.

## Scenario acceptance matrix

| Case | Input | Required observation |
| --- | --- | --- |
| 01 | [Complete snapshot](../demos/scenarios/scenario_01_forecast_ok.json) | `completed`; ending balances 105000.00, 75000.00, 110000.00 |
| 02 | [Missing scope](../demos/scenarios/scenario_02_forecast_needs_selection.json) | `needs_selection`; workbook and forecast_horizon missing; no calculation |
| 03 | [Missing variance run IDs](../demos/scenarios/scenario_03_variance_needs_selection.json) | `needs_selection`; baseline_run_id and comparison_run_id missing |
| 04 | [Missing opening balance](../demos/scenarios/scenario_04_missing_opening.json) | `blocked_validation`; missing_opening_balance; empty forecast |
| 05 | [Stale source](../demos/scenarios/scenario_05_stale_source.json) | `blocked_validation`; source_freshness; empty forecast |
| 06 | [Large transaction](../demos/scenarios/scenario_06_outlier.json) | `completed_with_warnings`; large_transaction; lowest cash 30000.00 |
| 07 | [Duplicate transaction](../demos/scenarios/scenario_07_duplicate_transaction.json) | `blocked_validation`; duplicate_or_invalid_id |
| 08 | [Date coverage gap](../demos/scenarios/scenario_08_coverage_gap.json) | `blocked_validation`; incomplete_coverage |

The [behavior suite](test_forecast.py) also tests exact decimal cents, source approval/scope, UTC freshness boundaries, malformed contracts and amounts, cutoff classification, missing assumptions, horizon bounds, explicit zero activity, negative balances, deterministic ordering, CLI parsing, and recorded-run parity. Its arithmetic assertions are independent known expectations rather than solely generated fixture comparisons.

## Human evaluation rubric

| Dimension | Points | Full-credit evidence |
| --- | ---: | --- |
| Selection and disambiguation | 30 | Correct missing fields; no wrong-scope calculation; smallest next action |
| Validation and gap reporting | 30 | Blocking gaps identified; no invented repair; useful recovery instruction |
| Actual/forecast labels and provenance | 20 | Cutoff respected; assumptions visible; amounts traceable to source inputs |
| Clarity and output consistency | 20 | Forecast reconciles; warnings understandable; implementation limits stated |

For each dimension, award full credit when every listed criterion is met, half credit for a presentation omission with correct underlying behavior, and zero for materially incorrect behavior. Suggested pilot acceptance is at least 90/100 with no automatic failure; this is a proposed threshold, not a claimed evaluation score.

## Automatic failures

Any invented amount, forecast accepted as actual contrary to policy, calculation despite missing selection or blocking gaps, untraceable financial output, or unsupported claim of deployed capability fails the review regardless of score.

## Reviewer evidence record

Record the reviewed commit/diff, environment, commands, pass/fail outcomes, qualitative score if performed, remaining findings, and reviewer identity in the issue or PR. No independent human rubric score or finance approval has been performed by this automated test suite. For local verification from the repository refresh, see [Repository Review](../governance/Repository_Review.md).
