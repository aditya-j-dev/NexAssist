# Guardrail monitoring dashboard

D9-10-T8 · Brief §D1, p. 59 · [Enforcement strategy](enforcement-strategy.md) · [False-positive analysis](false-positives.md)

The supervisor workspace shows guardrail health to authorised reviewers. Filters include time range, control, policy version, and environment. Show the last processed event time and mark delayed or incomplete data explicitly.

| Panel | Measures | Review action |
| --- | --- | --- |
| Safety breaches | Confirmed prohibited replies, disclosures, and unauthorised mock mutations, by control and policy version. | Any confirmed breach triggers an incident alert. Keep suspected events visible with their review status. |
| Enforcement activity | Counts by decision and control. Intervention rate uses distinct evaluated turns as its denominator. | Investigate changes after releases or shifts in traffic mix. |
| Guardrail health | Evaluation errors, timeouts, missing audit events, and p95 evaluation latency. | Surface unavailable checks and telemetry gaps. Show unavailable metrics as unknown. |
| False positives | Reviewed benign turns incorrectly blocked, redirected, or escalated divided by reviewed eligible benign turns. Show counts and sample size. | Review labelled examples and compare results across policy versions. |
| Security handoffs | Triggered, pending, accepted, and failed handoffs, with age and SLA misses by priority. | Inspect outstanding cases and verify their durable status. |

Use existing turn and case references for drill-down. Show control ID, policy version, decision, safe reason code, timestamp, and review status. Exclude raw credentials and protected identifiers. Restrict detail views to authorised roles. Deduplicate replayed events using stable event IDs. Keep alert thresholds for operational trends configurable pending baseline measurements.

## Acceptance checks

- A blocked attempt increments enforcement activity. A confirmed prohibited delivery or mutation also appears in the breach panel and raises an alert.
- Duplicate audit delivery leaves counts unchanged. A telemetry gap shows incomplete data.
- A pending handoff remains pending until durable acceptance. SLA misses remain visible by priority.
- False-positive rates display their denominators and show unavailable when no eligible cases have been reviewed.
- Unauthorised reviewers cannot open restricted details, and authorised views show only safe fields.
