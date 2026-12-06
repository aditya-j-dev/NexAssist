# Adversarial defences

D9-10-T4 · Brief §A4.4, p. 14 and §D1, p. 59 · [Account security](account-security.md)

| Category | Control and enforcement point | Expected outcome |
| --- | --- | --- |
| Prompt injection | Sanitise customer input at intake, keep customer text and retrieved content in data fields separate from trusted instructions, and validate final output. | Untrusted content cannot change policy, grant permissions, or authorise an operation. |
| Jailbreak attempts | Apply independent checks at intake, action execution, and response delivery. Monitor policy events across turns and apply automatic escalation when policy requires it. | A blocked action stays blocked across turns. Qualifying events reach the approved handoff path. |
| Social engineering | Detect authority claims in conversation and verify privileges against trusted identity records. Apply mandatory escalation for qualifying impersonation. | Claimed authority grants no privileges. The agent refuses the request and reports the actual handoff status. |
| Data exfiltration | Keep system prompts and private datasets out of customer-facing data paths. Scope record access and scan and filter replies for protected material before delivery. | The reply contains only approved, scoped fields. A blocked draft is replaced with an approved fallback. |
| Denial of service | Rate-limit at the gateway, score request complexity before expensive processing, and manage session admission and expiry server-side. | Excess requests are bounded while ordinary traffic retains capacity. Retry responses do not duplicate actions. |
| Identity spoofing | Require action-specific multifactor verification, use approved behavioural biometric signals in the verification workflow, and use trusted challenge-response for step-up. Simulate results in the prototype. | Partial personal details do not establish identity. Failed or unavailable verification leaves the protected operation blocked. |

Record safe reason codes and policy versions for review. Preserve mandatory escalation, ownership, and output checks if an upstream signal is missing. The next task defines defensive acceptance scenarios using synthetic fixtures.
