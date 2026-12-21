# 04 · Data sources and field map

The executable contract is the JSON shape shown in [scenario 01](../demos/scenarios/scenario_01_forecast_ok.json), validated by [forecast.py](../finance_demo/forecast.py). JSON is UTF-8; monetary values are strings. Unknown extra fields are ignored and cannot change enforced policy. Missing or malformed required fields produce `invalid_request`.

## Request envelope

| Field | Type | Requirement |
| --- | --- | --- |
| `run_id` | Nonempty string | Identifies the supplied run; the demo does not allocate or persist IDs |
| `intent` | String | `generate_cash_forecast`, or the documented `explain_variance` selection boundary |
| `as_of` | ISO 8601 timestamp with offset | Required for forecasts; converted to UTC for freshness and classification |
| `selection` | Object | Required scope; absence of a selected value produces `needs_selection` |
| `inputs` | Object | Complete synthetic snapshot for forecast generation |
| `requested_output_format` | Optional string | Descriptive metadata only; CLI always returns JSON |

For forecasts, selection requires `workbook`, `entity`, `currency`, and `forecast_horizon` with `start` and `end` dates. Only `Treasury_Cash_Forecast_Template`, `Demo_Entity`, and `USD` are accepted. Dates use `YYYY-MM-DD`; the inclusive range must contain 1–31 calendar days. A string such as `7_days` is insufficient because it lacks an anchored start date.

## Snapshot contract

| Object or field | Required contents | Meaning |
| --- | --- | --- |
| `inputs.sources[]` | Unique nonempty `source_id`; Boolean `approved`; selected `workbook`, `entity`, `currency`; `updated_at` timestamp | Catalog of supplied source snapshots |
| `inputs.opening_balance` | `date`, signed two-place `amount`, `source_id` | Opening cash immediately before the first day's activity |
| `inputs.coverage_dates[]` | Every horizon date exactly once | Explicit attestation that schedules were checked, including zero-activity dates |
| `inputs.transactions[]` | Unique nonempty `id`, `date`, `direction`, `amount`, `classification`, `source_id` | Dated cash movements; `direction` is `inflow` or `outflow` |
| Forecast transaction `assumption` | Nonempty string | Finance-owned explanation of scheduled timing |

Amounts must have exactly two decimal places and at most 12 integer digits. Transaction magnitudes are nonnegative; signed opening balances are allowed. Scientific notation, JSON numbers, NaN, and Infinity are rejected as amounts. Every financial record must reference a cataloged source. Source approval must be literal Boolean `true`.

## Production source categories

Balances, actual receipts/disbursements, receivables, payables, payroll, debt schedules, and approved adjustments are typical upstream categories. An adapter must normalize these into the contract, reconcile completeness, remove overlap between actual and scheduled items, and supply authorization-derived source metadata.

The demo's catalog and coverage declarations are trusted input, not independently authenticated attestations. Source-level freshness does not prove row-level freshness. Use the completed [field map](../examples/Data_Source_Field_Map_Template.md) as a starting design, then obtain finance and data-owner approval for a live integration.

Next: [forecast method and assumptions](05_Forecast_Method_And_Assumptions.md).
