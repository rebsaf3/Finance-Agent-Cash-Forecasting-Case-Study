# 10 · Operations and change control

## Local execution runbook

1. Use an intact repository checkout and Python 3.12 or newer.
2. Run documentation checks and behavioral tests from the root.
3. Select a synthetic scenario and execute the CLI.
4. Inspect `status`, gaps, warnings, selected scope, and policy version.
5. For completed runs, reconcile the lowest balance and closing cash against inputs before relying on a presentation.

No services, secrets, or source-system access are required. The CLI does not send results anywhere, persist an audit database, or update source data.

## Recovery actions

| Symptom | Action |
| --- | --- |
| `needs_selection` | Supply the listed workbook/horizon/entity/currency or run IDs; do not guess |
| `invalid_request` | Read the contract error and supported implementation boundary |
| `blocked_validation` | Resolve upstream data gaps, refresh the snapshot, then submit a new run |
| `completed_with_warnings` | Obtain finance review of the identified transaction or deficit |
| Recorded-run test fails | Inspect the code/fixture difference; update evidence only for an intentional reviewed change |
| Sensitive content discovered | Stop publication and follow [SECURITY.md](../SECURITY.md) |

## Production operating design

These are proposed responsibilities, not a record of a live service:

| Responsibility | Accountable role | Suggested cadence |
| --- | --- | --- |
| Validate inputs and reconcile daily run | Treasury analyst | Each run |
| Review assumptions, deficits, and warnings | Finance owner | Each run; assumptions reviewed monthly |
| Investigate stale sources and repeated gaps | Data owner | Each failure; weekly trend review |
| Maintain connector scope and access | Platform owner | On change and periodic access review |
| Review policy/code releases and rollback plan | Maintainer plus finance reviewer | Each behavior change |

A live workflow should use bounded retries for transient reads, a stable request/run identity to prevent duplicate publication, explicit snapshot completeness checks, and restricted audit retention. Permission failures and validation gaps should surface to an owner instead of being retried indefinitely.

## Change and rollback

Follow [Change Control](../governance/Change_Control.md). Changes to formulas, thresholds, source contracts, selection, or labels require updated tests and evidence. A finance reviewer approves business policy in a live adaptation; the public repository does not invent an approval record.

For this offline demo, rollback means restoring the prior reviewed source/fixture set and rerunning checks. For a live integration, pin the prior deployment and policy versions, preserve run evidence, and verify compatibility before replaying any request. This repo has no deployment workflow or production rollback automation.

Continue: [architecture and integration](11_Architecture_And_Integration.md).
