# Change control

Changes should be visible, reviewable, and supported by evidence. Apply review effort in proportion to the change; spelling corrections do not require a finance-policy approval process.

## Change categories

| Category | Required evidence |
| --- | --- |
| Presentation or wording | Correct links/formatting; accurate capability claims |
| Input/output contract | Updated contract documentation, compatibility note, and affected fixtures/tests |
| Formula, label, threshold, or validation policy | Independent expected-result assertions, reviewed scenario/run changes, policy-version decision, and rollback plan |
| Live source or integration | Auth scope, completeness/reconciliation, failure/retry, privacy, and operational ownership evidence |

## Change request and review

A behavior-changing issue or pull request should state the problem, intended behavior, affected files, assumptions, acceptance criteria, verification, and rollback. Use the repository issue and PR templates. The maintainer reviews the public reference implementation; a live adaptation also needs its own finance/data-owner approvals. Do not record an approval that has not occurred.

Run both repository checks before review:

```console
python scripts/check_repository.py
python -m unittest discover -s tests -p "test_*.py" -v
```

Update the [change log](Change_Log.md) for behavior changes. Inspect recorded-run changes rather than replacing them blindly. Keep old run evidence interpretable by retaining schema and policy versions.

## Versioning and publication

The current public package has no tagged supported release. Record unreleased changes honestly; use a reviewed tag if publishing a versioned release later. Change `schema_version` when output compatibility changes, and `policy_version` when business calculation or validation semantics change. Add an explicit migration note if existing callers or recorded runs are affected.

## Rollback

Restore the prior reviewed source and matching evidence set, rerun checks, and document the reason. Do not reset shared branches or rewrite history as a routine rollback. A future live integration requires a separately reviewed deployment/rollback procedure and must preserve prior run evidence.
