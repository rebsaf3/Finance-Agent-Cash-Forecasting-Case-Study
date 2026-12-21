# Public release and redaction checklist

Use this checklist before publishing documentation, fixtures, screenshots, run evidence, or configuration. Re-check both the current diff and any new files; a clean latest file does not establish that Git history is clean.

## Data and identifiers

- [ ] All financial examples were created synthetically rather than modified from a real customer extract.
- [ ] No real balances, forecasts, receivables, payroll, account numbers, routing details, or payment instructions are included.
- [ ] No tenant, customer, user, group, connector, or internal system identifiers are included.
- [ ] No credentials, tokens, private keys, private URLs, or confidential share links are present.
- [ ] Author attribution and intended public repository links are distinguished from private operational identifiers.

## Documents and evidence

- [ ] Examples explicitly state that they are synthetic; no customer outcome or production run is implied.
- [ ] Screenshots, attachments, filenames, image metadata, and revision comments contain no private details.
- [ ] Capability and performance claims match the implementation and reproducible evidence.
- [ ] Logs contain only approved public fixture values; failures do not expose environment secrets.
- [ ] Architecture diagrams describe patterns without exposing private infrastructure.

## Configuration and review

- [ ] Generated files, local environments, editor state, and secrets are excluded by ignore rules.
- [ ] CI uses read-only repository permissions, pinned third-party action commits, and no production credentials.
- [ ] Repository checks and behavioral tests pass on the intended publication revision.
- [ ] A human reviewer has inspected newly added files and the full diff for public suitability.
- [ ] Any discovered exposure follows [SECURITY.md](../SECURITY.md), including separate handling of historical copies.

These boxes are a reusable release checklist, not an assertion that a release or independent human review has occurred. The local integrity checker does not replace a secret scanner or privacy review. Do not paste a detected secret into an issue, test failure report, or public review comment.
