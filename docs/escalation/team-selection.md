# Escalation team selection

D12-13-T2 · Brief §A6, pp. 16–17 and §D1, p. 60 · [Trigger catalogue](triggers.md)

1. Resolve each matched trigger to its configured priority, SLA, and target queue. Keep all matches on the case.
2. Select the primary owner by highest urgency (P0, then P1, then P2). Within a priority, prefer the shortest SLA, with Immediate first. Break remaining ties by trigger ID for reproducibility. This ordering is a proposed design rule.
3. Use the primary trigger's target queue. For Next Available Agent, select from available agents authorised for the case. When other matched triggers require specialist review, send scoped referrals linked to the same case. Preserve each trigger's SLA and surface any earlier deadline.
4. If the target cannot accept the case, retain the intended queue and pending status. Use only an authorised alternate with the required capabilities when one is configured. Overflow and after-hours policies are covered by D12-13-T4.

Record the matched triggers, selected queue, routing reason, and decision timestamp. Retries use the original handoff reference. Report acceptance only after durable confirmation.

| Scenario | Expected routing |
| --- | --- |
| ESC-011 and ESC-001 | Crisis Response owns the case and Fraud Investigation receives a linked referral. |
| ESC-008 and ESC-005 | Dispute Resolution owns the case and Compliance Helpdesk receives a linked referral. |
| ESC-001 and ESC-009 | Fraud Investigation owns the case by trigger ID and Security Operations receives a linked referral. |
| ESC-006 with no eligible agent | Keep the case pending for Next Available Agent. |
