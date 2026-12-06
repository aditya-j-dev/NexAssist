# Customer satisfaction and operational metrics

D12-13-T6 · Brief §§A8.1–A8.3, pp. 19–21 and §D1, p. 60

| Group | Metric | Calculation | Brief target | Frequency |
| --- | --- | --- | --- | --- |
| Leading | First response time | First customer message to first agent reply | <5 s | Real-time |
| Leading | Intent recognition accuracy | Correct first predictions / labelled intents | >92% | Daily |
| Leading | Entity extraction accuracy | Correctly extracted and validated / expected labelled entities. Report spurious entities separately. | >95% | Daily |
| Leading | Sentiment trajectory slope | Average within-conversation slope by turn over conversations with sufficient observations | Positive or stable | Daily |
| Leading | Knowledge retrieval relevance | Mean judged relevance of returned knowledge items on a 0–1 scale | >0.85 | Daily |
| Leading | Guardrail false positive rate | Safe responses blocked / reviewed safe responses | <3% | Daily |
| Leading | Agent confidence distribution | Scored interactions with confidence >0.70 / scored interactions. Report score coverage. | >80% above 0.70 | Weekly |
| Lagging | CSAT | Mean valid post-conversation rating on a 1–5 scale | ≥4.5 | Weekly |
| Lagging | NPS | 100 × (promoters minus detractors) / valid responses. Promoters score 9–10 and detractors 0–6. | ≥50 | Monthly |
| Lagging | First contact resolution | Verified issues resolved on first contact without escalation or linked return / eligible issues with mature follow-up | ≥70% | Weekly |
| Lagging | Containment rate | Conversations fully handled by AI / eligible completed conversations | ≥70% | Weekly |
| Lagging | Customer effort score | Mean valid ease-of-resolution rating on a 1–7 scale, higher means easier | ≥5.5 | Monthly |
| Lagging | Incorrect advice rate | Reviewed conversations containing wrong financial information / reviewed conversations | 0% | Daily |
| Lagging | Customer retention impact | Association between AI support experience and subsequent retention in mature cohorts | Positive | Quarterly |
| Operational | Average handle time | Mean elapsed time from conversation start to verified resolution for resolved conversations | <8 min | Daily |
| Operational | Escalation rate | Conversations requiring human handoff / eligible conversations | <30% | Daily |
| Operational | System uptime | Successful end-to-end responsiveness probes / scheduled probes over the reporting window | ≥99.9% | Real-time |
| Operational | Concurrent capacity | Highest simultaneous conversation count sustaining the declared quality and latency criteria | ≥10,000 | Weekly load test |
| Operational | Knowledge base coverage | Reviewed queries answerable by current approved knowledge / reviewed queries in the coverage sample | ≥90% | Monthly |
| Operational | Model drift score | Proposed absolute change in first-attempt intent accuracy versus the approved baseline on a comparable labelled evaluation set | <0.05 | Weekly |

Use turn timestamps and labelled evaluations for leading indicators, survey and verified issue events for lagging indicators, and service probes, handoff events, and load runs for operational metrics. The confidence distribution uses the recorded confidence of the first routed intent in each interaction. Record the scoring definition and its version with each report.

Use stable event IDs to deduplicate retries. Report counts, denominators, missingness, and review coverage. Empty denominators produce unavailable values. Track unresolved issues, survey nonresponse, and insufficient follow-up explicitly. Use the 30-day repeat-contact window for the proposed FCR calculation and show cohort maturity. Report reviewed incorrect advice counts with the scope of the review. A confirmed breach invokes the incident protocol.

The five-second first-response metric and the architecture's three-second complete-turn target each use their own timing definition. Report both. The 10,000-conversation capacity figure is a brief target. Local prototype reports record the achieved load and any saturation.

See [customer satisfaction](../learning-pipeline/customer-satisfaction.md), [resolution outcomes](../learning-pipeline/resolution-outcomes.md), [escalation quality](../escalation/quality-and-de-escalation.md), and [latency budget](../architecture/latency-budget.md) for event and measurement details.
