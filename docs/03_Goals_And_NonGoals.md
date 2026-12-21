# 03 · Goals and non-goals

## Goals and acceptance evidence

| Goal | Acceptance condition | Evidence |
| --- | --- | --- |
| Repeatable forecast | Same validated snapshot produces the same output | Recorded-run equality tests |
| Explicit scope | Missing selections stop before input validation and calculation | Scenario 02 and selection-gate tests |
| Complete balance arithmetic | Opening balance and every calendar date are present | Missing-opening and coverage tests |
| Clear provenance | Output retains run ID, policy version, source IDs, and transaction IDs | Scenario 01 recorded run |
| Visible uncertainty | Forecast items carry timing assumptions; outputs distinguish actual and forecast | Classification and assumption tests |
| Recoverable failure | Blocked output contains gaps and no numerical forecast | Scenarios 04, 05, 07, and 08 |
| Useful human handoff | Warnings explain large transactions or negative cash | Scenario 06 and negative-balance test |

## Non-goals

- Executing payments, accessing banking services, or writing to finance source systems.
- Replacing finance ownership of timing assumptions or approval of decisions.
- Consolidating entities, translating currencies, netting accounts, or calculating interest.
- Predicting future receipts with a statistical or machine-learning model.
- Providing tax, legal, investment, or liquidity-management advice.
- Claiming live connector behavior or production authorization from local fixture fields.

## Implementation boundary

The executable demo implements forecast generation and the selection boundary for variance requests. A variance request with missing run IDs returns `needs_selection`; one with both IDs returns `invalid_request` explaining that numerical variance calculation is not implemented.

The [architecture document](11_Architecture_And_Integration.md) describes live-source and conversational integration as future adapter work. Additions should preserve the deterministic calculation boundary and establish evidence before broadening claims.

Next: [data sources and field map](04_Data_Sources_And_Field_Map.md).
