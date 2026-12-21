# Data source field map: completed synthetic example

This reusable field map is filled for the public demo. Adapt the mapping to a real source only after finance and data-owner approval. All names, IDs, roles, and values below are illustrative.

## Source register

| Attribute | Synthetic example |
| --- | --- |
| Source ID | `synthetic_snapshot_001` |
| Workbook | `Treasury_Cash_Forecast_Template` |
| Entity / currency | `Demo_Entity` / `USD` |
| Owner role | Demo treasury source owner |
| Refresh policy | Maximum 24 hours old relative to evaluation time |
| Access method | Local JSON file; no credentials |
| Coverage | Opening cash plus schedules for 2026-02-09 through 2026-02-11 |
| Approval | Fixture Boolean `true`; does not represent a real approval record |

## Normalization map

| Conceptual source field | Contract destination | Type / example | Required validation |
| --- | --- | --- | --- |
| Snapshot identifier | `inputs.sources[].source_id` | String / synthetic_snapshot_001 | Unique, nonempty |
| Authorized workbook | `inputs.sources[].workbook` | String / Treasury_Cash_Forecast_Template | Equals selected workbook |
| Entity and currency | `inputs.sources[].entity`, `.currency` | Demo_Entity / USD | Equals selected scope |
| Snapshot refresh | `inputs.sources[].updated_at` | 2026-02-08T17:00:00Z | Offset-aware; not future or older than 24 hours |
| Approval decision | `inputs.sources[].approved` | Boolean / true | Literal true; derive from authorization in a live adapter |
| Opening date | `inputs.opening_balance.date` | 2026-02-09 | Equals horizon start |
| Opening cash | `inputs.opening_balance.amount` | String / 100000.00 | Signed decimal with exactly two places |
| Movement identifier | `inputs.transactions[].id` | String / txn_001 | Unique, nonempty |
| Settlement date | `inputs.transactions[].date` | 2026-02-09 | Within selected horizon |
| Cash direction | `inputs.transactions[].direction` | inflow | inflow or outflow |
| Movement magnitude | `inputs.transactions[].amount` | String / 20000.00 | Nonnegative two-place decimal |
| Actual/forecast marker | `inputs.transactions[].classification` | forecast | Matches UTC cutoff policy |
| Timing rationale | `inputs.transactions[].assumption` | Scheduled settlement assumption | Nonempty for forecast items |
| Provenance reference | Opening and transaction `source_id` | synthetic_snapshot_001 | Present in source catalog |
| Completeness declaration | `inputs.coverage_dates[]` | Three explicit horizon dates | Exactly once per date, no extras |

When adapting this map, document the real source owner, permitted access scope, refresh/retention policy, reconciliation totals, timezone convention, and actual-to-schedule deduplication key in private operational documentation. Keep real financials, connector IDs, and account details out of this public repository.

The full contract and limitations are in [data sources](../docs/04_Data_Sources_And_Field_Map.md).
