# Forecast output example

**Synthetic demonstration · USD · Demo_Entity**

Workbook: `Treasury_Cash_Forecast_Template`

Run: `run_001_forecast_ok` · Policy: `demo-policy-1`

Evaluation time: `2026-02-08T18:00:00Z` · Horizon: February 9–11, 2026

| Date | Beginning cash | Inflows | Outflows | Net change | Ending cash | Label | Transaction references |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 2026-02-09 | 100,000.00 | 20,000.00 | 15,000.00 | 5,000.00 | 105,000.00 | Forecast | txn_001, txn_002 |
| 2026-02-10 | 105,000.00 | 0.00 | 30,000.00 | -30,000.00 | 75,000.00 | Forecast | txn_003 |
| 2026-02-11 | 75,000.00 | 40,000.00 | 5,000.00 | 35,000.00 | 110,000.00 | Forecast | txn_004, txn_005 |

## Review summary

- Lowest projected ending cash: **USD 75,000.00 on February 10**.
- Closing cash: **USD 110,000.00**; total movement from opening cash: **USD 10,000.00**.
- Largest inflow: **USD 40,000.00 on February 11** (`txn_004`).
- Largest outflow: **USD 30,000.00 on February 10** (`txn_003`).
- Status: `completed`; no demo-policy warnings.

Opening cash and all transactions reference `synthetic_snapshot_001`, updated at `2026-02-08T17:00:00Z`. Each forecast item assumes settlement on its scheduled calendar date. These are explicit illustrative assumptions, not verified future receipts. Zero inflow on February 10 is supported by that date's explicit coverage attestation.

## Reconcile the example

Total inflows are USD 60,000.00 and total outflows are USD 50,000.00. Opening cash of USD 100,000.00 plus net cash of USD 10,000.00 equals closing cash of USD 110,000.00.

Compare the [input snapshot](../demos/scenarios/scenario_01_forecast_ok.json) and [recorded JSON result](../demos/runs/run_001_forecast_ok.json), or run:

```console
python -m finance_demo demos/scenarios/scenario_01_forecast_ok.json
```

This Markdown presentation adds review commentary derived from the fixture; the CLI returns the JSON contract described in [output formats](../docs/07_Output_Formats.md).
