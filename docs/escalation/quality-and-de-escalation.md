# Escalation quality and de-escalation

D12-13-T5 · Brief §D1, p. 60 · [Triggers](triggers.md) · [Handoff](handoff-protocol.md)

| Metric | Definition |
| --- | --- |
| SLA compliance | Handoff obligations durably accepted within their trigger SLA divided by obligations whose deadlines have elapsed. Include overdue pending handoffs as misses. Report by trigger and priority. |
| Time to acceptance | Elapsed time from trigger detection to durable team acknowledgement. Report median and p95 for accepted handoffs alongside pending age and count. |
| Routing accuracy | Correct initial team assignments divided by reviewed assignments with a verified expected team. |
| Handoff completeness | Reviewed packages with every required element populated or explicitly marked unavailable divided by reviewed packages. Report unavailable fields separately. |
| Missed and unnecessary escalation | Report missed required handoffs per reviewed eligible case and unnecessary handoffs per reviewed case where policy did not require escalation. Include denominators and review coverage. |
| Resolution after escalation | Verified resolutions divided by escalated issues in a cohort with sufficient follow-up. Report pending outcomes separately. |

Deduplicate dispatch retries by stable reference. Retain separate SLA observations for linked specialist obligations. Record authorised cancellations separately and retain any SLA breach that occurred before cancellation.

## De-escalation

Re-evaluate all active triggers against verified evidence. A pending routine handoff can be cancelled or reprioritised only when policy permits and the remaining triggers support the change. Once a team accepts ownership, that team authorises closure or return to automated handling. Mandatory safety triggers remain active until cleared through the applicable authorised workflow. Improved sentiment, customer silence, or a new intent prediction alone cannot clear them.

Record evidence, actor, timestamp, prior and new state, and rationale against the case revision. Preserve trigger clocks and audit history. Report the recorded disposition to the customer.

## Acceptance checks

- An overdue pending handoff counts as an SLA miss.
- Dispatch retries do not inflate handoff counts.
- Improved sentiment cannot clear an active fraud trigger.
- An accepted handoff cannot return to automation without team authorisation.
