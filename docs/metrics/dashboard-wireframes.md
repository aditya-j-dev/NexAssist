# Dashboard wireframes

D12-13-T8 · Brief §A8.5, p. 22 and §D1, p. 60 · [Metrics framework](metrics-framework.md)

Each table represents a dashboard grid. Read rows from top to bottom and panels from left to right. On narrow screens, stack panels in that order. Display the reporting window, last update, and coverage near the title. Show unavailable values when their denominator or source is missing.

## Real-time operations

| Left panel | Right panel |
| --- | --- |
| Live conversation volume and active escalations by priority | System health, including uptime and response latency |
| Rolling one-hour CSAT with response count | Rolling one-hour containment and escalation rates with denominators |
| Guardrail heat map by control and time bucket | Alerts for fraud-report spikes, unusual escalation volume, and system errors |

Use conversation and handoff events for volume, service probes for health, and guardrail audit events for the heat map. Alert drill-down links to scoped case or event details.

## Daily performance

| Left panel | Right panel |
| --- | --- |
| 24-hour trends for leading indicators | 24-hour trends for lagging indicators with source cadence and cohort maturity |
| Funnel from started to engaged, resolved, and satisfied | Supervisor corrections grouped by correction category |
| Top 10 unresolved intents by issue count | Top 10 low-confidence interactions for review |

Use the metric definitions and reporting frequencies in the framework. Show observations only when data exists at the relevant cadence. For the funnel, use one conversation cohort. Count engagement once the customer makes a substantive request, resolution when the outcome is verified, and satisfaction when a valid rating meets the configured satisfaction definition. Show unrated counts. Rank low-confidence interactions by ascending valid score and link to authorised review details.

## Weekly strategic

| Left panel | Right panel |
| --- | --- |
| Week-over-week trends for all KPIs, with availability by cadence | A/B results and pending experiments |
| Knowledge gaps and proposed updates | Industry benchmarks with source, period, and comparable metric definition |
| Training data volume by dataset version | Model version history and safety test pass rates |

Use versioned metric snapshots, experiment records, retrieval gaps, and dataset and release manifests. Show industry comparisons only when a sourced benchmark uses a comparable definition. Mark unavailable comparisons explicitly.

## Acceptance checks

- Operations shows all three one-hour metrics and links alert details only for authorised viewers.
- Daily performance exposes both top-ten lists and shows missing survey responses in the funnel.
- Weekly strategy shows experiment status and safety results with the corresponding version.
- Missing or stale data is visible across all three views.
