# Escalation queue management

D12-13-T4 · Brief §D1, p. 60 · [Triggers](triggers.md) · [Handoff](handoff-protocol.md)

The following rules define the prototype's queue behavior. Staffing schedules, capacity, and authorised alternates come from synthetic queue configuration.

| Situation | Routing rule |
| --- | --- |
| Overflow | If the intended team cannot accept within its available capacity, offer the case to a configured alternate with the required authorisation and capabilities. Without one, keep the case pending and notify the queue supervisor. |
| After hours | Check the receiving team's configured hours and use an authorised on-call route when available. Notify the duty supervisor immediately for P0 cases with no available route. Preserve the case and record the missed deadline if acceptance does not arrive on time. |
| Priority rebalancing | Reevaluate pending cases when new triggers match or acceptance deadlines change. Dispatch P0 before P1 before P2. Within a priority, sort by earliest applicable deadline, with Immediate first, then by oldest trigger time and stable case reference. Flag approaching or missed deadlines for review. |

Preserve the original trigger time and each applicable deadline across retries and transfers. A newly matched trigger starts its own clock. Persist routing changes against the expected case revision so concurrent workers cannot create conflicting primary assignments. Reuse the case and dispatch reference when retrying the same transfer. Record the intended team, alternate, routing reason, and acknowledgement. Pending cases remain pending until durable team acceptance.

## Acceptance checks

- A saturated queue routes to an eligible alternate with the original SLA clock.
- An after-hours P0 case without an eligible team alerts the duty supervisor and remains pending.
- A new P0 trigger moves a pending P2 case ahead of routine work and preserves both trigger clocks.
- Concurrent retries produce one primary assignment for the same case revision.
