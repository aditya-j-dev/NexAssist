# Risk assessment matrix

D14-15-T6 · Brief §§A11.1–A11.3, pp. 30–32 and §D1, p. 61. Ratings below come from the brief.

| Risk | Probability | Impact | Severity | Mitigation and verification |
| --- | --- | --- | --- | --- |
| Incorrect financial information | Medium | Critical | P0 | Ground replies in approved evidence, cross-check KB references, and validate figures against typed sources. Replay missing and conflicting evidence cases. |
| Model drift | High | High | P1 | Compare labelled performance with the approved baseline and use the learning update triggers. Verify that a regression blocks promotion. |
| Context window overflow | Medium | Medium | P2 | Use a sliding window and summarisation with priority retention. Verify that long conversations preserve relevant context without deriving permissions from summaries. |
| Stale regulatory knowledge | Medium | Critical | P0 | Expedite regulatory review, alert on staleness, and enforce version expiry. Verify that superseded guidance is excluded. |
| Cascading component failures | Low | Critical | P1 | Use circuit breakers, workload isolation, and rule-based fallbacks. Check that upstream outages preserve downstream safety. |
| Peak latency spikes | Medium | Medium | P2 | Evaluate autoscaling, bounded queues, scoped caching, and CDN delivery for public static KB assets. Check latency under the planned load tiers. |
| Customer churn | Medium | High | P1 | Monitor CSAT signals, apply the configured sentiment escalation rule, and evaluate changes through A/B testing. Track retention by mature cohort. |
| Regulatory penalties | Low | Critical | P0 | Use the regulatory layer, mandatory tests, and quarterly regulatory audit. Verify disclosure and grievance controls against the brief. |
| Reputational damage | Low | Critical | P1 | Monitor quality and flag potentially high-impact incidents for review. Exercise the crisis response workflow. |
| Liability from customer loss | Low | Critical | P0 | Use guardrails and an audit trail. The brief also calls for legal review and insurance. Verify blocked operations leave no mock mutations. |

## Ethical risks

| Area | Control and verification |
| --- | --- |
| Fairness and bias | Check equivalent cases across synthetic segments for differences in outcomes and escalation. Hold policy-relevant facts constant. Use consistent thresholds and exclude discriminatory criteria from product guidance. Report statistical differences with sample sizes, investigate causes, and retest mitigations. Review the brief's explicit high-value closure trigger as a documented fairness exception requiring scrutiny. |
| Transparency | Disclose AI identity at conversation start, identify the system accurately on request, acknowledge uncertainty, and let customers request human assistance at any point. Review transcripts for each condition. |
| Accountability | Link decisions to safe inputs, model versions, and KB references. Record design, approval, and guardrail review owners and assign incident responsibility by failure mode. Verify the audit chain from turn to outcome. |
| Privacy | Minimise collected data, require consent and anonymisation for eligible customer training data, and prohibit inference or retention of sensitive attributes from chat. Enforce verified customer scope at the data boundary and verify isolation with synthetic cross-customer records. |

The controls reference the [guardrail specifications](../guardrails/enforcement-strategy.md), [audit logging](audit-logging.md), [failure analysis](failure-modes.md), and [incident playbook](../guardrails/incident-response.md). Verification activities above describe planned runtime evidence.
