# 05 · Forecast method and assumptions

## Cash waterfall

For each inclusive calendar date:

```text
net_change[d] = sum(inflows[d]) - sum(outflows[d])
ending_balance[d] = beginning_balance[d] + net_change[d]
beginning_balance[d + 1] = ending_balance[d]
```

The opening record supplies the first beginning balance. Each transaction contributes once on its scheduled date. A date with no transactions contributes zero only when that date is explicitly covered by the input snapshot. All days appear in output, including weekends; no holiday or business-day adjustment is inferred.

Monetary strings are parsed with Python `Decimal`. Inputs require two places, so no rounding, currency conversion, probability weighting, or floating-point arithmetic is needed. The worked example yields `105000.00`, `75000.00`, and `110000.00` as successive closing balances.

## Policy version `demo-policy-1`

| Assumption or policy | Demo behavior | Production owner |
| --- | --- | --- |
| Scope | One synthetic entity, USD, one selected workbook | Treasury and data owner |
| Horizon | 1–31 calendar days, inclusive | Finance owner |
| Opening cash | Balance immediately before first day's activity | Treasury controller |
| Source freshness | Between zero and 24 hours old at supplied `as_of`, inclusive | Data owner |
| Actual cutoff | UTC date of `as_of`, inclusive | Finance owner |
| Classification | Transactions on/before cutoff are actual; later transactions are forecast | Finance owner |
| Forecast timing | Explicit transaction-level assumption required | Finance owner |
| Large transaction | Amount strictly greater than USD 50,000.00 emits a warning | Illustrative threshold; must be calibrated |
| Cash deficit | Ending balance below zero emits a warning | Treasury reviewer |

The date-based actual cutoff is deliberately simple and does not model intraday settlement. Snapshot freshness and the cutoff are different checks: a source can be fresh while containing an incorrectly labeled transaction.

## Stop and warning semantics

Missing opening cash always blocks a balance forecast. There is no partial-run override. A warning retains a valid calculation while calling attention to review conditions; it is not a statement that the result is approved for use.

The output's confidence note describes limitations in scheduled timing. It is not a statistical confidence score. No forecast accuracy metric can be inferred from this fixture.

## Variance design boundary

A future variance adapter should require explicit baseline and comparison run IDs, match entity, currency, horizon, and policy versions, then reconcile changes into new/removed items, amount changes, timing changes, and actualization. Drivers must reconcile to the aggregate difference. This is a design requirement, not an implemented numerical feature.

Next: [validation and gap reports](06_Validation_Rules_And_Gap_Report.md).
