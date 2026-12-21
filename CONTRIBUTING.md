# Contributing

Contributions should make the case study clearer, more reproducible, or more useful to business automation builders. The project is an offline reference, so keep additions focused and distinguish implemented behavior from proposed integrations.

## Before changing anything

Read the [README](README.md), [design decisions](docs/12_Design_Decisions_And_Limitations.md), and [public redaction checklist](redaction/Public_Redaction_Checklist.md). Use only synthetic data. Never submit customer information, real financials, tenant or account identifiers, credentials, or internal URLs.

For a small correction, a pull request is sufficient. For behavior changes, open an improvement or defect issue using the repository templates and state the acceptance criteria. Report sensitive problems through [SECURITY.md](SECURITY.md), not a public defect report.

## Development workflow

1. Create a branch in your own checkout and use Python 3.12 or newer.
2. Make a focused change. Preserve the standard-library-only runtime unless a dependency has a clear justification.
3. For behavior changes, update the relevant contract documentation, add an independent behavioral assertion, and inspect any updated scenario/run evidence.
4. Run the checks below from the repository root.
5. Add a [change-log entry](governance/Change_Log.md) for behavior or policy changes and explain limitations in the pull request.

```console
python scripts/check_repository.py
python -m unittest discover -s tests -p "test_*.py" -v
```

Use four-space Python indentation, UTF-8, and LF endings. Keep financial values as explicit decimal strings. Do not weaken checks or regenerate expected outputs solely to eliminate a test failure.

## Review expectations

A reviewer should be able to trace every numerical result to a synthetic opening balance and transactions, understand every new gap/warning state, and reproduce the checks. New claims about integrations, business value, or deployment require evidence and accurate labeling. Finance policy changes in a real adaptation also need approval by that adaptation's finance owner.

Participation follows the [code of conduct](CODE_OF_CONDUCT.md). Contributions are provided under this repository's [MIT license](LICENSE).
