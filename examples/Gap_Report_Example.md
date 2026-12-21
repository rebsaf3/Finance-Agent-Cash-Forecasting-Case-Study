# Gap report example

**Synthetic demonstration · run_004_missing_opening · demo-policy-1**

| Item | Result |
| --- | --- |
| Status | `blocked_validation` |
| Selected scope | Demo_Entity / USD / Treasury_Cash_Forecast_Template |
| Horizon | 2026-02-09 through 2026-02-11 |
| Gap code | `missing_opening_balance` |
| Finding | No opening balance record was supplied |
| Impact | Beginning and ending cash cannot be calculated reliably |
| Calculation performed | No; forecast output is empty |
| Minimum recovery | Supply an approved opening balance dated 2026-02-09 with a cataloged source reference |
| Owner in a live workflow | Treasury source owner |

The source snapshot and schedules do not substitute for opening cash. No partial balance forecast, invented zero, or stale prior balance is used. Correct the source snapshot and submit a new run; no source update is performed by this demo.

Reproduce with:

```console
python -m finance_demo demos/scenarios/scenario_04_missing_opening.json
```

See the [input](../demos/scenarios/scenario_04_missing_opening.json) and [recorded gap result](../demos/runs/run_004_missing_opening.json). The separate [stale-source scenario](../demos/scenarios/scenario_05_stale_source.json) demonstrates `source_freshness`; the [large-transaction scenario](../demos/scenarios/scenario_06_outlier.json) demonstrates a review warning that permits calculation.
