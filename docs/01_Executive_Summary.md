# 01 · Executive summary

Treasury teams need to understand available cash, upcoming obligations, and the assumptions behind a forecast. A conversational interface is useful only when its output can be traced and reviewed. This case study makes that control problem concrete using a small, reproducible cash waterfall.

## Business workflow

A finance user selects a workbook, entity, currency, and forecast period. Approved source snapshots supply opening cash and dated transactions. Validation checks the snapshot before arithmetic runs. The assistant returns either a forecast with evidence, a request for missing scope, or a gap report explaining why calculation stopped.

The synthetic worked example projects three calendar days from opening cash of USD 100,000.00. Its lowest balance is USD 75,000.00 on February 10, and its closing balance is USD 110,000.00. These are demonstration results, not customer outcomes.

## Contribution and skills demonstrated

The work illustrates business requirements analysis, finance data modeling, explicit agent boundaries, workflow failure handling, deterministic Python calculation, regression testing, and change governance. The integration design maps these controls to Copilot Studio and Power Automate without claiming a deployed Microsoft solution.

## Evidence and scope

The repository includes an offline reference implementation, eight synthetic scenarios, corresponding recorded outputs, and automated behavioral tests. The examples demonstrate both successful execution and refusal to calculate when required inputs are unavailable. [Run the demo](../README.md) or inspect the [worked output](../examples/Forecast_Output_Example.md).

Live retrieval, identity and access controls, organization-specific finance policies, persistent audit storage, numerical variance analysis, and production deployment remain integration work. No claimed time savings, forecasting accuracy improvement, or compliance approval is supported by this public package.

## How success would be measured in a pilot

A finance owner would establish a baseline for preparation time, missing-input frequency, review effort, and forecast error by horizon. A controlled pilot would compare those measurements under the same scope and input-quality rules. Blocking behavior, evidence completeness, and the rate of mislabeled actuals would be release criteria alongside any productivity measure. No pilot measurements are asserted here.

Next: [problem and risks](02_Problem_And_Risks.md).
