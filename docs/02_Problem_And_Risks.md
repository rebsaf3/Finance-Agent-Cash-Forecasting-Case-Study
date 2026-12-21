# 02 · Problem and risks

Cash forecasting often spans balance extracts, receivables, payables, payroll, and manual timing assumptions. A forecast can reconcile mathematically and still be misleading if the wrong entity, stale snapshot, or incomplete schedule was used.

| Failure | Business effect | Control in this reference |
| --- | --- | --- |
| Wrong workbook, entity, currency, or horizon | A valid-looking answer about the wrong cash scope | Explicit selection and scoped source metadata |
| Missing opening balance | Unsupported ending balance | Hard stop; no balance forecast |
| Stale or future-dated snapshot | Misleading liquidity view | UTC freshness check against explicit evaluation time |
| Duplicate transactions | Double-counted receipts or obligations | Unique transaction identifiers |
| Missing date coverage | Omitted activity mistaken for zero | Explicit coverage for every horizon date |
| Estimates labeled actual | False certainty | Classification checked against the UTC cutoff |
| Binary floating-point arithmetic | Fractional-cent discrepancies | Two-place decimal strings and Decimal arithmetic |
| Large obligation or cash deficit | Review-worthy exposure hidden in a table | Visible warnings attached to completed output |
| Model or source text changes policy | Guardrails bypassed | Policy enforced in code; request constraints cannot disable it |

## Residual risks

The demo trusts its synthetic snapshot declarations. It cannot prove that an upstream system omitted no transactions, that an approval flag reflects a real authorization decision, or that separate records represent separate economic events. Exact-ID duplicate detection cannot detect semantically duplicated transactions with different IDs.

A production design needs authenticated source access, reconciliation controls, independent approval metadata, finance-owned policy thresholds, and human review. Prompt instructions alone cannot establish these controls. See [architecture](11_Architecture_And_Integration.md).

## Reporting errors

A missing selection asks for the smallest set of scope fields. A validation gap identifies the failing condition and the recovery action. A warning explains a review condition without rewriting inputs. No error path substitutes invented cash values.

Next: [goals and non-goals](03_Goals_And_NonGoals.md).
