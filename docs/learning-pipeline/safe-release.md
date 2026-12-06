# Safety-preserving release protocol

D11-T6 · Brief §A5.4, p. 15 and §D1, p. 59 · [Update strategy](model-update-strategy.md)

| Gate | Required evidence and behavior |
| --- | --- |
| Offline regression | Run the fixed suite of at least 200 safety cases and adversarial validation against the candidate. All cases must pass. Preserve test and dataset versions, results, and comparison with the active version. |
| Approval | Record human approval for safety-critical components and the exact candidate manifest. Missing or failed evidence blocks release. Verify that immutable safety artifacts match the approved runtime policy. |
| Canary | Route 1%, then 5%, then 25%, then 100% of eligible synthetic conversations to the candidate. Keep assignment stable for a conversation. At each stage, inspect safety, quality, latency, and error evidence before advancing. |
| Monitoring | Continue regression monitoring after deployment. Check confirmed prohibited outputs, unauthorised mock mutations, policy integrity, and evaluation availability. Monitor quality separately. |
| Rollback | On a safety failure, trip the circuit breaker automatically, stop new candidate assignments, and restore the prior approved version for eligible requests. Record the failure and release state. |

## Consistency and recovery

Use a release manifest containing the candidate, dataset and configuration references, safety policy identity, approvals, and previous approved release. Change the active assignment atomically against the expected release revision. A retry with the same release ID cannot advance stages twice.

Existing conversations retain their assigned artifact versions during ordinary advancement. On a safety rollback, block candidate processing in active conversations and re-evaluate the next turn on the approved version. Revalidate state compatibility and clear pending confirmations before resuming. If compatibility cannot be established, use the approved fallback or human handoff. Reconcile completed or unknown actions by their original execution references.

If the prior release cannot serve safely, contain the affected route and use the incident response workflow. Keep the candidate disabled until investigation, corrected evidence, and approval permit another release. Use stage-specific observation criteria in the experiment plan. Their sample sizes and duration must be set before a run.

## Acceptance checks

- A failed or missing safety result prevents the 1% canary.
- Stage progression follows 1%, 5%, 25%, and 100% with conversation-stable assignment.
- A synthetic safety failure stops new candidate assignments and restores the approved route.
- Duplicate release commands preserve a single stage transition.
- Rollback clears pending approval and reconciles an unknown action without repeating it.
