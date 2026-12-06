# Experiment governance

D11-T8 · Brief §D1, p. 59 · [Experiment design](ab-testing.md) · [Safe release](safe-release.md)

| Decision | Proposed owner | Evidence and action |
| --- | --- | --- |
| Register | Experiment owner | Record the hypothesis, candidate manifest, traffic allocation, metrics, sample plan, and stopping rules. |
| Authorise exposure | Release reviewer and Risk and Compliance for safety-critical components | Verify the exact manifest, passing safety results, and monitoring coverage before approving the first stage. Record the reviewer, decision, timestamp, and rationale. |
| Advance or hold | Release reviewer | Review the current stage against the registered criteria. Hold when required evidence is missing. Approval applies to the reviewed stage and manifest. |
| Stop or roll back | Incident owner and automated circuit breaker | Apply the safe release protocol on a safety failure. Record the trigger and restored release. |
| Close | Experiment owner and release reviewer | Record promote, reject, or inconclusive with supporting results. Promotion requires passing all applicable gates. |

Link decisions to the experiment ID, manifest revision, stage, and MLflow run. A material change to the candidate or registered plan requires review of the revised record before further exposure. Keep earlier decisions for audit.

## Acceptance checks

- An approval for a different manifest cannot start exposure.
- Missing evidence holds the current stage.
- A safety failure triggers rollback regardless of prior approval.
- The closeout record links the outcome to its evidence and reviewer.
