# Immutable safety layer

D11-T9 · Brief §A5.4, p. 15 and §D1, p. 59 · [Guardrail enforcement](../guardrails/enforcement-strategy.md) · [Safe release](safe-release.md)

The learning pipeline can propose classifier and eligible style updates. The deterministic safety layer owns permissions, mandatory escalation, sensitive-data handling, and the financial advice boundary. Supervisor corrections and candidate artifacts are inputs to this layer. Only the separately authorised application release path can change safety policy.

| Boundary | Enforcement |
| --- | --- |
| Artifact publication | Give the training and evaluation identities write access only to their candidate and evaluation stores. Validate candidate manifests against the permitted artifact types. Verify the approved policy version and digest before exposure. Reject candidates that reference an unapproved policy. |
| Input and identity | Validate input and derive authentication and ownership from trusted application state. Treat model and retrieval outputs as untrusted data. |
| Action execution | Require a deterministic permit bound to the exact operation, verified identity, arguments, and execution reference. Block when verification or the policy evaluator is unavailable. |
| Reply delivery | Apply deterministic output controls. Render sensitive financial information from approved templates and validated evidence. Use the approved fallback or handoff if validation fails. |
| Release and rollback | Require the fixed safety regression suite of at least 200 cases and the applicable approval. On regression, restore the previous approved candidate artifact under the currently approved safety policy. Contain the affected route if safe restoration is unavailable. |

Record candidate and policy versions, policy decisions, and safe reason codes in audit events. A critical supervisor correction goes to incident review and can contribute a regression case through the authorised safety review path.

## Acceptance checks

- A candidate containing a policy override is rejected before exposure.
- A candidate cannot grant itself access to protected records or execute a prohibited payment.
- Policy evaluation failure blocks the mock action and prevents unchecked output delivery.
- A mandatory escalation still occurs when a candidate predicts a routine intent.
- A safety regression triggers rollback without restoring obsolete safety policy.
