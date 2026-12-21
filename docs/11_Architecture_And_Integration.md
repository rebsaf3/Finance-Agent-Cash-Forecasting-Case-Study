# 11 · Architecture and integration design

## Implemented reference

```mermaid
flowchart TD
    A[Synthetic JSON request] --> B[Python CLI]
    B --> C[Enforced selection gate]
    C --> D[Contract and snapshot validation]
    D --> E[Decimal cash waterfall]
    E --> F[Structured JSON result]
    T[Behavioral tests] --> C
    T --> D
    T --> E
    T --> R[Recorded-run comparisons]
```

`finance_demo/forecast.py` owns selection, policy checks, and arithmetic. `finance_demo/__main__.py` owns file parsing and JSON output. Scenarios provide synthetic inputs; recorded runs are expected results. There is no LLM, web server, database, credential loader, or network call.

## Proposed Microsoft integration

The following mapping is a design for a future implementation. Connector availability, licensing, permissions, authentication, and environment-specific configuration must be verified against the deployment environment before implementation.

| Layer | Proposed responsibility | Trust boundary |
| --- | --- | --- |
| Copilot Studio conversation | Collect purpose, resolve missing selection, present results and recovery actions | User language cannot select arbitrary privileged targets or change policy |
| Power Automate orchestration | Resolve approved source configuration, retrieve snapshots, check completeness, call deterministic service, store run evidence | Service identity and connector permissions enforce actual access |
| SharePoint / Dataverse / approved workbook adapters | Normalize balances and schedules into the input contract | Source data is treated as data, including notes that resemble instructions |
| Deterministic calculation service | Apply versioned validation and cash waterfall; return structured status | Models do not calculate or repair missing cash values |
| Governed run store | Retain request identity, normalized snapshot references, policy version, result, and review decision | Access, retention, and immutability are deployment controls |
| Human finance review | Approve assumptions and decide how to use forecasts or warnings | No payment authority is delegated to the assistant |

The existing Python module is local reference code. Hosting it as a service requires authentication, request limits, transport security, structured operational logging, and a service contract. None of those are supplied by this demo.

## End-to-end adapter sequence

1. Authenticate the user and determine their permitted finance scope outside conversational content.
2. Ask for missing selections; resolve display names to approved configuration IDs without guessing.
3. Retrieve one consistent snapshot, including all pages; verify balance and schedule coverage against source control totals where available.
4. Apply organization-owned assumptions, authorization-derived provenance, and explicit UTC timestamps.
5. Call the versioned deterministic service. Preserve its status, gaps, and warnings.
6. Persist governed run evidence before publishing a result; make retries idempotent.
7. Present output for human review. Any future source write needs separate, explicit authorization and a narrowly scoped action contract.

## Variance extension acceptance criteria

Selected baseline/comparison IDs must resolve to accessible completed runs with matching scope and comparable policy. An adapter must reconcile aggregate change to transaction-level drivers, disclose timing changes and actualization, and refuse missing or incompatible runs. The current executable only demonstrates selection requirements for this intent.

See [design decisions](12_Design_Decisions_And_Limitations.md) for tradeoffs.
