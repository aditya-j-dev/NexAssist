# Escalation handoff protocol

D12-13-T3 · Brief §D1, p. 60 · [Team selection](team-selection.md)

The brief specifies eight context elements. The following fields define the proposed package for the synthetic prototype.

| Element | Contents |
| --- | --- |
| 1. Case reference | Stable handoff reference and conversation or issue reference. |
| 2. Customer context | Scoped synthetic customer reference and verified authentication level when available. |
| 3. Issue summary | Customer goal, current issue status, and relevant intent. |
| 4. Conversation context | Redacted summary and references to relevant turns accessible to the receiving team. |
| 5. Relevant evidence | Masked record references, verified facts, and any unresolved details. |
| 6. Actions and outcomes | Steps attempted, their verified outcomes, and references for actions still pending. |
| 7. Routing details | Matched triggers, priority, receiving team, trigger time, and applicable SLA deadlines. |
| 8. Continuation needs | Outstanding questions and the next permitted step for the receiving team. |

1. Create the case and persist a dispatch record using the stable handoff reference. Retries reuse the case and its original trigger timestamps.
2. Deliver the context package to the authorised receiving team. Mark unavailable details explicitly. Proceed with partial context when escalation is mandatory.
3. Keep the case pending until the receiving team acknowledges ownership and the acknowledgement is persisted. Broker delivery alone does not establish acceptance. Record the acceptance timestamp and measure it against the applicable trigger deadlines.
4. Report the verified status to the customer. If acknowledgement fails or the deadline passes, retain pending status and surface it for follow-up. Apply the queue policy when available.

Restrict each referral to the fields its receiving team needs. Exclude credentials and full protected identifiers from the package and audit logs.

## Acceptance checks

- A mandatory handoff with missing details reaches the authorised queue with explicit unknowns.
- A duplicate dispatch produces one case and preserves the original SLA clock.
- A broker receipt leaves the handoff pending until team acknowledgement is recorded.
- A referral exposes only authorised, redacted context.
