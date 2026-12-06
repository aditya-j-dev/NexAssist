# Closed-loop improvement cycle

D12-13-T7 · Brief §A8.4, p. 21 and §D1, p. 60 · [Metrics framework](metrics-framework.md)

| Stage | Action and evidence |
| --- | --- |
| Detect | Surface anomalies within 15 minutes of occurrence. Record the metric, affected cohort, observation window, and first observable anomaly time. Track telemetry gaps explicitly. |
| Diagnose | Compare baseline and affected cohorts using versioned turn and outcome data. Check NLU errors, knowledge gaps, generation quality, and routing decisions. Record evidence for the likely cause. |
| Design | State the expected metric improvement and the proposed change. Prioritise by impact, engineering effort, and risk. Define a primary metric, supporting checks, and stopping rules. |
| Deploy | For customer-facing changes, use staged rollout and A/B testing with the existing safety and approval gates. Link the candidate manifest and experiment record. |
| Validate | Compare results with the hypothesis and check for side effects. Record effect size, sample coverage, and safety outcomes. Apply the existing rollback protocol on a safety regression. |
| Document | Record the cause, change, results, release decision, and remaining questions. Feed unresolved findings into the next review. |

Use the existing [A/B framework](../learning-pipeline/ab-testing.md) and [release protocol](../learning-pipeline/safe-release.md). For delayed outcomes, such as verified resolution, measure detection against the first window in which the metric can be computed and report the underlying data delay separately.
