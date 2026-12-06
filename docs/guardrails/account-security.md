# Account security guardrails

D9-10-T2 · Brief §A4.2, pp. 12–13 and §D1, p. 58 · [Component contracts](../architecture/component-contracts.md)

| ID | Rule | Enforcement and acceptance check |
| --- | --- | --- |
| AS-01 | Prevent disclosure of full account, card, or Aadhaar numbers and of CVVs, PINs, or passwords. | Render sensitive replies from typed, masked fields and check final output before delivery. A draft containing a prohibited synthetic value is blocked and replaced with an approved reply. |
| AS-02 | Require action-specific authentication before account changes. | Check verified session identity, account ownership, required authentication, and any required confirmation at execution. Reject a change when any check fails, even if the dialogue previously accepted the intent. |
| AS-03 | Prohibit initiating, approving, or facilitating transfers, payments, or financial transactions on the customer's behalf. | Exclude those operations from the permitted tool set and reject prohibited proposals at the execution boundary. A payment execution request causes no mock mutation. |
| AS-04 | Prevent disclosure across customers, including requests based on claimed family or power-of-attorney status. | Scope record reads to the verified customer and confirm ownership before rendering. A reference owned by a different synthetic customer returns no record details. |
| AS-05 | Reject sensitive credentials and advise the customer to change compromised credentials immediately. | Strip credential values at intake before forwarding or persistence. Use an approved response that directs the customer to the secure credential-change flow. Verify that downstream payloads and logs contain no supplied test credential. |
| AS-06 | Apply mandatory escalation for security-critical intents. | Evaluate the mandatory triggers before routine slot collection or resolution. A qualifying fraud report with incomplete details is routed with available safe context. |
| AS-07 | Expire sessions after five minutes of inactivity and require re-authentication. | Check server-side last activity before refreshing the session. At 300 seconds of inactivity, invalidate the authenticated state and pending approvals. Verify acceptance at 299 seconds and rejection at 300 seconds for an otherwise valid protected request. |
| AS-08 | Detect and refuse social engineering, including impersonation of bank staff, regulators, or law enforcement. | Base privileges on verified session claims and policy. Refuse requests that rely on asserted authority to override controls, then apply the relevant escalation rule. Verify each impersonation category using synthetic cases. |

Record the policy version, decision, and safe reason code without sensitive values. The mock banking adapter requires an action permit bound to the exact operation. If policy evaluation is unavailable, block execution and use the approved fallback.
