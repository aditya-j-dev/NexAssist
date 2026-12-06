# Guardrail incident response

D9-10-T9 · Brief §D1, p. 59 and §A5.4, p. 15 · [Monitoring](monitoring-dashboard.md)

| Stage | Response |
| --- | --- |
| Triage | The operator opens an incident from a monitoring alert or reviewer report. Record the affected control, policy and release versions, time window, and safe turn references. Distinguish a suspected event, a confirmed breach, and an enforcement outage. |
| Contain | Disable the affected route or operation and use approved fallback or human routing. Block protected actions while enforcement is unavailable. If a staged learning update fails a safety invariant, roll it back automatically. |
| Investigate | Review scoped audit records and mock action receipts to determine whether a prohibited reply was delivered, protected data was exposed, or a mock mutation occurred. Preserve evidence in restricted storage. Reconcile uncertain actions using their original references. |
| Correct | Fix the responsible component or restore an approved version that still meets current policy. Review affected cases with Risk and Compliance. Record the cause, scope, and corrective action. |
| Recover | Verify the incident-specific checks and the required safety regression suite before restoring the route. Obtain approval for safety-critical changes. Monitor the affected controls during restoration and recontain if the failure recurs. |
| Close | Record the timeline, impact, approval, verification results, and follow-up owners. Close after case reconciliation and recovery checks are documented. |

Keep credentials and protected identifiers out of incident summaries and customer messages. Report only verified action and handoff outcomes. The workflow applies to the fictional prototype and synthetic records.

## Tabletop checks

- A prohibited reply reaches delivery. Open the incident, contain the affected response path, and preserve safe evidence for review.
- A mock action times out during containment. Reconcile its original execution reference before reporting a result.
- A staged model update fails a safety invariant. Restore the prior approved version and verify that the safety policy stayed intact.
