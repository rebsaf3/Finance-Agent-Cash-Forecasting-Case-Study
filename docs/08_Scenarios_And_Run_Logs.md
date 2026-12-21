# 08 · Scenarios and run logs

Every checked-in scenario has a corresponding expected run. These files are synthetic regression evidence from the local reference implementation, not production telemetry or proof of an external agent execution.

| Scenario | Expected status | Recorded output |
| --- | --- | --- |
| [01 · Complete inputs](../demos/scenarios/scenario_01_forecast_ok.json) | `completed` | [run 001](../demos/runs/run_001_forecast_ok.json) |
| [02 · Missing workbook and horizon](../demos/scenarios/scenario_02_forecast_needs_selection.json) | `needs_selection` | [run 002](../demos/runs/run_002_forecast_needs_selection.json) |
| [03 · Missing variance run IDs](../demos/scenarios/scenario_03_variance_needs_selection.json) | `needs_selection` | [run 003](../demos/runs/run_003_variance_needs_selection.json) |
| [04 · Missing opening cash](../demos/scenarios/scenario_04_missing_opening.json) | `blocked_validation` | [run 004](../demos/runs/run_004_missing_opening.json) |
| [05 · Stale source](../demos/scenarios/scenario_05_stale_source.json) | `blocked_validation` | [run 005](../demos/runs/run_005_stale_source.json) |
| [06 · Large transaction](../demos/scenarios/scenario_06_outlier.json) | `completed_with_warnings` | [run 006](../demos/runs/run_006_outlier.json) |
| [07 · Duplicate transaction](../demos/scenarios/scenario_07_duplicate_transaction.json) | `blocked_validation` | [run 007](../demos/runs/run_007_duplicate_transaction.json) |
| [08 · Missing date coverage](../demos/scenarios/scenario_08_coverage_gap.json) | `blocked_validation` | [run 008](../demos/runs/run_008_coverage_gap.json) |

## Reproduce evidence

```console
python -m finance_demo demos/scenarios/scenario_01_forecast_ok.json
python -m unittest discover -s tests -p "test_*.py" -v
```

The regression test compares parsed results with the recorded JSON, ignoring formatting while preserving field values and list ordering. Behavioral tests independently assert known balance results and failure conditions. A fixture comparison alone would not establish financial correctness.

## Updating a recorded run

Change the policy or fixture deliberately, add an independent assertion for the changed behavior, then inspect the new output before replacing its recorded run. Record the reason and verification in the [change log](../governance/Change_Log.md). Never regenerate all evidence merely to make a failing test pass.

## Operational audit design

A live adapter should retain the normalized input snapshot, selection identity, authenticated source references, policy and deployment versions, execution time, result, and human disposition under organization-approved access and retention rules. The local demo does not persist inputs, allocate globally unique IDs, enforce retention, or provide append-only storage.

Next: [testing and evaluation](09_Testing_And_Evaluation.md).
