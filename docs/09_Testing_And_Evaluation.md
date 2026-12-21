# 09 · Testing and evaluation

Use both executable checks and human review. The [test pack](../tests/Test_Pack.md) maps scenarios to expected outcomes and defines the qualitative review rubric.

## Automated checks

```console
python scripts/check_repository.py
python -m unittest discover -s tests -p "test_*.py" -v
```

The repository check validates local Markdown link destinations, balanced fenced code blocks, JSON syntax, and duplicate JSON keys in demo files. It runs offline and does not validate remote URLs, Markdown anchor fragments, or every aspect of Markdown/YAML syntax.

The behavioral suite checks known cash balances, exact cents, selection enforcement, freshness boundaries and offsets, approved/scoped sources, duplicate transactions, coverage, actual/forecast classification, assumptions, malformed contracts, horizon limits, warning conditions, deterministic ordering, CLI behavior, and scenario/run parity.

CI is configured for Python 3.12, 3.13, and 3.14 on Ubuntu and Windows. Local evidence in the [repository review](../governance/Repository_Review.md) identifies the environment actually exercised; a configured matrix is not evidence that hosted jobs have run.

## Automatic failure conditions

- A calculated amount appears when selection or a blocking validation gap is unresolved.
- A missing value is silently replaced with a financial assumption.
- A forecast transaction is accepted as actual contrary to the cutoff contract.
- Unapproved or mismatched source metadata is accepted.
- A complete forecast cannot be reconciled to its input transactions and opening balance.
- A claimed capability or business result lacks corresponding evidence.

## What the tests do not establish

They do not establish live connector reliability, real-world forecast accuracy, organization-specific compliance, prompt robustness, or production authorization. There is no model in this implementation, so model hallucination resistance is not a measured property.

Before a live pilot, add adapter tests for identity scope, pagination, source reconciliation, retries, snapshot consistency, unavailable sources, source-content instruction injection, audit persistence, and human approval. Compare business metrics against an agreed baseline rather than treating passing unit tests as a business outcome.

Next: [operations and change control](10_Operations_And_Change_Control.md).
