# 12 · Design decisions and limitations

| Decision | Reason | Tradeoff |
| --- | --- | --- |
| Offline standard-library Python | Makes the evidence easy to reproduce without credentials or dependencies | No live workflow or interactive agent |
| Deterministic arithmetic outside any model | Separates explainable calculations from conversational interpretation | A future model needs a governed adapter |
| Decimal strings with two places | Preserves cents and rejects ambiguous numeric forms | USD-only demo; no multi-currency precision policy |
| Explicit anchored horizon and UTC cutoff | Makes dates reproducible | No intraday or local business calendar semantics |
| Missing opening balance always blocks | Prevents unsupported ending balances | No partial balance output |
| Coverage attested for every date | Distinguishes no activity from missing schedule data | Cannot independently prove attestation is truthful |
| Large transaction and deficit are warnings | Makes review conditions visible without changing valid arithmetic | Threshold is illustrative, not a calibrated risk model |
| Source IDs plus full snapshot/run retention design | Supports transaction-to-result review | Local references do not create a tamper-evident audit system |
| Numerical variance deferred | Keeps implemented scope reviewable | Selected variance requests are explicitly unsupported |

## Remaining integration work

Before using this design with real financial information, establish authenticated identity, least-privilege connectors, independent approval metadata, snapshot reconciliation, model/source-content boundaries, secret handling, audit access/retention, monitored retries, and deployment ownership. Validate finance policy with the organization rather than adopting the demo's thresholds by default.

The evaluator accepts JSON-like Python input and ignores unknown extra fields. It is not a general-purpose JSON Schema validator or a hardened untrusted multi-tenant service. Input/file size limits, rate limits, exhaustive error collection, concurrency controls, and durable run identity belong in a production wrapper.

Source snapshot freshness does not validate economic timing. A transaction can have an approved source ID and still be wrong. Human reconciliation and source controls remain necessary. Duplicate detection is by exact transaction ID, and a date-based actual cutoff cannot represent pending intraday activity.

## Claims discipline

This repository supports claims about documented control design and tested behavior on synthetic data. It does not establish deployment scale, customer adoption, accuracy uplift, productivity gains, security certification, or regulatory compliance. New portfolio claims should link to reproducible public evidence or clearly labeled, permissioned external evidence.

## Focused future work

A useful next increment would be a governed source adapter with completeness/reconciliation tests. Subsequent increments could implement reconciled variance analysis and a human-reviewed conversational presentation. Each should enter through [change control](../governance/Change_Control.md) with acceptance tests before its capability is claimed.
