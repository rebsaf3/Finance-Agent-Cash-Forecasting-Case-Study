# Finance Agent Case Study: Cash Forecasting and Treasury Operations

A governed reference pattern for using an AI-assisted Finance Agent to support cash forecasting with approved inputs, explicit validation, and auditable outputs.

This repository is written for treasury teams, FP&A professionals, finance leaders, business partners, and builders who need faster analysis without losing control of assumptions or source data.

> **Project status:** Public reference case study; sanitized and illustrative

## At a glance

| | |
|---|---|
| **Who is this for?** | Treasury, FP&A, finance operations, finance leadership, and automation builders |
| **What does it do?** | Validates approved inputs, produces a cash forecast, explains variance drivers, and records the run evidence |
| **What will I find here?** | Design documentation, scenarios, illustrative outputs, tests, and governance assets |
| **Can I use it directly?** | No; use it as a reference pattern with your own finance-owned sources and assumptions |
| **Main technologies** | Finance data sources, spreadsheets or lists, workflow automation, and agent-assisted analysis |

## Why this project exists

Cash forecasting is only useful when people can understand where the numbers came from, which values are actual versus forecast, and what remains uncertain.

A Finance Agent can reduce manual effort, but it must not invent a missing balance, silently change an assumption, or take targeted action without knowing the exact entity, account, workbook, or date range.

This case study demonstrates a controlled approach: validate inputs first, calculate deterministically, label estimates clearly, explain changes using evidence, and stop with a gap report when the required information is not reliable.

## What this project does

- Retrieves approved finance inputs from designated sources.
- Validates missing, stale, duplicate, inconsistent, or outlier data.
- Produces a consistent forecast with actual-versus-forecast labels.
- Explains variance drivers using source-grounded evidence.
- Requires selection and disambiguation for targeted scopes.
- Produces a structured run log for review and audit.

## What this project does not do

- It does not fabricate numbers or hide missing inputs.
- It does not override finance-owned assumptions without explicit instruction.
- It does not execute payments, move money, or perform bank actions.
- It does not change source data without explicit authorization and a confirmed target.
- It does not provide tax, legal, or investment advice.

## Who should use this

This case study may be useful if you are:

- Reviewing finance-agent opportunities.
- Designing a cash forecasting workflow.
- Establishing controls for AI-assisted financial analysis.
- Building a testable, auditable operating model for finance automation.

It is not a production forecasting system. Your organization must provide the authoritative sources, ownership model, business calendars, assumptions, permissions, and review process.

## Quick start

Use the two-minute proof path:

1. Read the [executive summary](docs/01_Executive_Summary.md).
2. Review the [data sources and field map](docs/04_Data_Sources_And_Field_Map.md).
3. Read the [validation rules and gap-report design](docs/06_Validation_Rules_And_Gap_Report.md).
4. Open the [selection scenario](demos/scenarios/scenario_02_forecast_needs_selection.json).
5. Review the [recorded runs](demos/runs/).
6. Read the [test pack](tests/Test_Pack.md).

## How it works

1. The user requests a forecast, a comparison, or an explanation of a variance.
2. The agent confirms the forecast horizon and any required entity, account, workbook, or calendar selection.
3. It retrieves approved balances, actuals, scheduled inflows, scheduled outflows, and other permitted inputs.
4. It validates completeness, freshness, consistency, and outliers.
5. If validation fails, it returns a gap report instead of silently filling the missing information.
6. It calculates and formats the forecast with clear actual-versus-forecast labels.
7. It explains variance drivers and records the inputs and assumptions used.

## Example

The following values are fictional and demonstrate the output shape only.

| Date | Beginning balance | Inflows | Outflows | Ending balance | Status |
|---|---:|---:|---:|---:|---|
| 2025-01-06 | 1,000,000 | 150,000 | 200,000 | 950,000 | Forecast |
| 2025-01-07 | 950,000 | 75,000 | 120,000 | 905,000 | Forecast |

A user who asks for “the cash forecast” when multiple entities and workbooks are available should be asked to select the required entity, account scope, workbook, or date range before a targeted result is produced.

The workflow preserves the difference between a useful answer and an answer that is merely plausible. Every reported number should be traceable to an approved input or an explicitly identified assumption.

## Repository contents

| Location | Description |
|---|---|
| [docs/](docs/) | Case study narrative, source map, validation rules, and operating guidance |
| [demos/scenarios/](demos/scenarios/) | Sanitized scenarios showing expected behavior |
| [demos/runs/](demos/runs/) | Recorded run evidence for review |
| [examples/](examples/) | Illustrative forecast and variance outputs |
| [tests/](tests/) | Test pack, scoring rubric, and automatic fail conditions |
| [governance/](governance/) | Change-control and change-log documentation |
| [redaction/](redaction/) | Public-repository safety checklist |

## Configuration and customization

| Area | What to configure | Important constraint |
|---|---|---|
| Source ownership | Which systems and people own each input | Do not treat an unowned source as authoritative |
| Forecast scope | Entity, account, workbook, date range, and calendar | Require selection when more than one target matches |
| Assumptions | Permitted estimates and approval rules | Label estimates; never present them as actuals |
| Validation | Freshness, completeness, consistency, and outlier rules | Stop or report gaps when validation fails |
| Output | Forecast table, confidence notes, and run log | Make inputs and assumptions reviewable |

## Safety, privacy, and limitations

- All examples are sanitized and illustrative; they are not real financial data.
- Do not include bank details, account numbers, credentials, private URLs, or proprietary financials.
- Do not use the pattern to execute payments, move money, or perform bank actions.
- Require finance-owner review for assumptions, exceptions, and consequential decisions.
- Validate every forecast against the organization's authoritative sources before use.

## Testing and evaluation

The [test pack](tests/Test_Pack.md) should verify missing and stale input handling, actual-versus-forecast labeling, selection behavior, deterministic calculations, traceability to approved inputs, accurate variance explanations, and automatic failure when numbers are invented or targeted work proceeds without selection.

## Current status and roadmap

### Current status

This is a sanitized reference case study. It demonstrates a governed operating model and evaluation approach; it is not a plug-in forecasting product.

### Planned improvements

- Add more complete end-to-end sample runs.
- Add scenario coverage for late actuals, timing changes, and one-time adjustments.
- Add guidance for measuring forecast completeness and review effort.

## Related projects and resources

- [Agent Guardrails Kit](https://github.com/rebsaf3/Agent-Guardrails-Kit) — Reusable standards for safe and auditable business agents.
- [HR Inbox Reply Drafting Automation Case Study](https://github.com/rebsaf3/HR-Inbox-Reply-Drafting-Automation-Case-Study) — Applies a similar control model to HR operations.
- [HR Email Inbox Agent Power Automate Solution](https://github.com/rebsaf3/hr-email-inbox-agent-power-automate-solution) — Reference implementation structure.

## Support and contribution

For questions or suggestions, open an [issue](https://github.com/rebsaf3/Finance-Agent-Cash-Forecasting-Case-Study/issues) with the scenario, expected behavior, and observed behavior.

## License

Finance Agent Cash Forecasting Case Study is licensed under the [MIT License](LICENSE).
