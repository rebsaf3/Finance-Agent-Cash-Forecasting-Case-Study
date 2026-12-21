# 06 · Validation rules and gap report

Selection happens before snapshot validation; snapshot validation happens before arithmetic. A request cannot weaken these controls by supplying a different `required_selection` list or setting a constraint to false.

## Outcome contract

| Status | Meaning | Calculation performed? | Next action |
| --- | --- | --- | --- |
| `needs_selection` | Scope fields or variance run IDs are absent | No | Select the listed fields and resubmit |
| `invalid_request` | Contract malformed, unsupported scope/intent, or unimplemented selected variance request | No | Correct request or use the documented implementation boundary |
| `blocked_validation` | Well-formed inputs fail a finance validation rule | No | Resolve gaps in the source snapshot and rerun |
| `completed` | Snapshot passes and no review warnings arise | Yes | Review forecast and assumptions |
| `completed_with_warnings` | Snapshot passes with review conditions | Yes | Review warnings before using output |

## Blocking checks

| Gap code | Trigger | Recovery |
| --- | --- | --- |
| `missing_opening_balance` | Opening balance absent | Supply an approved balance for the first date |
| `opening_date_mismatch` | Opening date differs from horizon start | Select or correct the opening record |
| `unapproved_source` | A catalog entry is not explicitly approved | Resolve approval through the source owner |
| `source_scope_mismatch` | Catalog scope differs from selection | Rebuild the snapshot for the selected scope |
| `source_freshness` | Snapshot older than 24 hours or future-dated at `as_of` | Refresh snapshot or correct timestamps |
| `unknown_source` | Financial record references an uncataloged source | Supply approved provenance |
| `duplicate_or_invalid_id` | Transaction ID blank, non-string, or repeated | Resolve identity and deduplicate upstream |
| `incomplete_coverage` | Missing, duplicate, or extra coverage dates | Attest exact horizon coverage |
| `date_outside_horizon` | Transaction lies outside the chosen dates | Re-extract the selected period |
| `classification_mismatch` | Actual/forecast label disagrees with cutoff | Resolve classification in source normalization |
| `missing_assumption` | Forecast item lacks its timing assumption | Obtain finance-owned assumption |
| `invalid_contract` | Missing fields, invalid dates, malformed amounts, or unsupported shapes | Correct the contract; no values are substituted |

Checks can accumulate multiple finance gaps. Malformed structures may stop parsing at the first contract error, so a gap list is not a promise of exhaustive diagnosis. Regardless of error count, `forecast` stays empty and `audit.calculation_performed` stays false on blocked or invalid outcomes.

## Review warnings

`large_transaction` marks a magnitude above the illustrative USD 50,000.00 threshold. `negative_balance` identifies a date with cash below zero. These warnings do not modify the source or imply fraud detection. Historical outlier modeling and cross-system total reconciliation are not implemented.

See the completed [gap report](../examples/Gap_Report_Example.md) and [scenario 04](../demos/scenarios/scenario_04_missing_opening.json).

Next: [output formats](07_Output_Formats.md).
