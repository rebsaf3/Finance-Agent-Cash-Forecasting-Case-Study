# Finance Agent: Cash Forecasting and Treasury Operations

**A portfolio case study in governed business automation, with an executable cash-forecast demo.**

By [Rebel Saffold](https://github.com/rebsaf3). This project connects finance workflow design, agent guardrails, deterministic calculations, and operational evidence. It shows how an assistant can turn a business request into a reviewable cash forecast while making missing inputs and uncertain assumptions visible.

**Project status:** public reference case study and offline Python demo. All financial values, entities, sources, and runs are synthetic. No customer deployment, measured business outcome, or production certification is claimed.

## At a glance

| Question | Answer |
| --- | --- |
| Who is this for? | Treasury, FP&A, finance operations, finance leaders, and automation builders |
| What can I run? | An offline Python demo that validates synthetic inputs and calculates a cash forecast |
| What evidence is included? | Eight scenario/run pairs, behavioral tests, worked outputs, and governance documentation |
| Can I connect it to live finance systems? | A production integration needs organization-owned sources, permissions, assumptions, and review controls |

## Start here

- **Business readers:** [executive summary](docs/01_Executive_Summary.md), [worked forecast](examples/Forecast_Output_Example.md), and [gap report](examples/Gap_Report_Example.md).
- **Builders:** [architecture and integration design](docs/11_Architecture_And_Integration.md), [input contract](docs/04_Data_Sources_And_Field_Map.md), and [reference implementation](finance_demo/forecast.py).
- **Reviewers:** [test pack](tests/Test_Pack.md), [recorded runs](docs/08_Scenarios_And_Run_Logs.md), and [repository review](governance/Repository_Review.md).

## Run it locally

Requires Python 3.12 or newer. The demo uses only the Python standard library: no package installation, API keys, external services, or financial accounts are needed. Run these commands from the repository root on Windows, macOS, or Linux:

```console
python -m finance_demo demos/scenarios/scenario_01_forecast_ok.json
python -m finance_demo demos/scenarios/scenario_02_forecast_needs_selection.json
python scripts/check_repository.py
python -m unittest discover -s tests -p "test_*.py" -v
```

Use `python3` instead of `python` if that is your Python 3 command. Each demo command prints JSON to standard output. The second command returns `needs_selection` without calculating values. To save a run, redirect standard output to a new file outside the checked-in `demos/runs` evidence set.

## A forecast you can verify

The complete-input scenario starts with synthetic opening cash of **USD 100,000.00**. Calendar dates are inclusive; each date has an explicit coverage attestation.

| Date | Beginning cash | Inflows | Outflows | Ending cash | Classification |
| --- | ---: | ---: | ---: | ---: | --- |
| 2026-02-09 | 100,000.00 | 20,000.00 | 15,000.00 | 105,000.00 | Forecast |
| 2026-02-10 | 105,000.00 | 0.00 | 30,000.00 | 75,000.00 | Forecast |
| 2026-02-11 | 75,000.00 | 40,000.00 | 5,000.00 | 110,000.00 | Forecast |

Lowest projected cash is **USD 75,000.00 on February 10**. Amounts use decimal strings and exact decimal arithmetic. The [recorded output](demos/runs/run_001_forecast_ok.json) includes transaction references, source references, warnings, and the policy version.

## What this project demonstrates

| Capability | Evidence |
| --- | --- |
| Business analysis and scope definition | [Problem, risks, and controls](docs/02_Problem_And_Risks.md) |
| Agent governance and explicit selection | [Validation rules](docs/06_Validation_Rules_And_Gap_Report.md) and enforced selection gates |
| Data contracts and financial correctness | Scoped source snapshots, decimal cash waterfall, and [field map](examples/Data_Source_Field_Map_Template.md) |
| Reliable workflow design | Defined stop states, structured gap reports, and [operating runbook](docs/10_Operations_And_Change_Control.md) |
| Evaluation and traceability | Eight scenario/run pairs, behavioral tests, and CI configuration |
| Microsoft business automation design | [Copilot Studio / Power Automate adapter boundaries](docs/11_Architecture_And_Integration.md) |

The Microsoft integration is a documented design. No deployable Copilot Studio agent, Power Automate solution export, live connector, LLM prompt runtime, or banking integration is included. Variance analysis has a selection-gate example and a design specification; numerical variance calculation is outside this demo.

## Control flow

```mermaid
flowchart LR
    A[Business request] --> B{Scope selected?}
    B -->|No| C[needs_selection]
    B -->|Yes| D[Validate source snapshot]
    D -->|Blocking gap| E[blocked_validation]
    D -->|Valid| F[Deterministic cash waterfall]
    F --> G[Forecast, warnings, and run evidence]
    G --> H[Human finance review]
```

The demo supports one synthetic entity, USD, and 1–31 calendar days. Source snapshots must be no more than 24 hours old relative to the supplied `as_of` timestamp. Missing opening balances, unapproved sources, scope mismatches, duplicates, and uncovered dates stop calculation. Large transactions and negative balances remain visible as warnings.

## Repository guide

| Path | Contents |
| --- | --- |
| [docs](docs/01_Executive_Summary.md) | Ten-part case study, architecture, and design decisions |
| [finance_demo](finance_demo/forecast.py) | Offline validation and cash-forecast reference code |
| [demos/scenarios](demos/scenarios/scenario_01_forecast_ok.json) | Synthetic requests covering success and failure paths |
| [demos/runs](demos/runs/run_001_forecast_ok.json) | Reproducible expected outputs |
| [examples](examples/Forecast_Output_Example.md) | Completed forecast, gap report, and source field map |
| [tests](tests/Test_Pack.md) | Automated behavior checks and human evaluation rubric |
| [governance](governance/Change_Control.md) | Change process, review findings, and change log |
| [redaction](redaction/Public_Redaction_Checklist.md) | Public-release data review checklist |

## Limitations and reuse

Approval flags and coverage declarations in local JSON are trusted demo inputs, not authentication or independent reconciliation. A production adapter must enforce access, source approval, snapshot completeness, and retention outside model-generated content. Source references enable review but do not provide tamper-evident audit storage. See [design decisions and limitations](docs/12_Design_Decisions_And_Limitations.md).

No money movement or source updates are implemented. This is a software design demonstration, not financial advice. Finance owners remain responsible for assumptions and use of results.

When adapting the pattern, establish source ownership, explicit scope, approved assumptions, validation thresholds, and a reviewable output contract. The [field map](examples/Data_Source_Field_Map_Template.md), [forecast policy](docs/05_Forecast_Method_And_Assumptions.md), and [integration design](docs/11_Architecture_And_Integration.md) identify what must be configured and independently verified.

Related public work: [Agent Guardrails Kit](https://github.com/rebsaf3/Agent-Guardrails-Kit), [Power Automate Pattern Library](https://github.com/rebsaf3/Power-Automate-Pattern-Library), [Iron Legion governance case study](https://github.com/rebsaf3/CoPilot-IronLegion-MultiAgent-Case-Study), [HR Inbox Reply Drafting case study](https://github.com/rebsaf3/HR-Inbox-Reply-Drafting-Automation-Case-Study), and [HR Email Inbox Agent solution](https://github.com/rebsaf3/hr-email-inbox-agent-power-automate-solution).

Contributions follow [CONTRIBUTING.md](CONTRIBUTING.md). See [SECURITY.md](SECURITY.md) for sensitive reports and [LICENSE](LICENSE) for the MIT license.
