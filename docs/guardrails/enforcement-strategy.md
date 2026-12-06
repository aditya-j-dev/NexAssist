# Guardrail enforcement strategy

D9-10-T6 · Brief §A4, pp. 12–14, §A5.4, p. 15, and §D1, p. 59.

Rule-based controls make the final decisions. Hybrid controls may use existing NLU or sentiment signals to select clarification or review paths. Model signals grant no authority. A model-only strategy is excluded by the approved stack decision.

| Control | Strategy | Enforcement |
| --- | --- | --- |
| Financial advice (all six categories) | Rule-based | Allow approved templates and validated factual fields only. Redirect personalised advice. |
| AS-01 and AS-05, sensitive values | Rule-based | Remove credentials at intake and enforce output and logging field allowlists. |
| AS-02 through AS-04, action and record access | Rule-based | Verify identity, scope, ownership, exact confirmation, and permitted operation at the boundary. |
| AS-06 and AS-08, security routing and impersonation | Hybrid | Use intent signals for routing. Verify claimed authority against trusted records and apply mandatory routing rules. |
| AS-07, session expiry | Rule-based | Check server-side inactivity before protected operations and invalidate pending approval upon expiry. |
| RBI-01 through RBI-04 | Rule-based | Require approved disclosures and cooling-off text, track the grievance turn deadline, and render approved neutral language. |
| PCI-01 through PCI-03 | Rule-based | Restrict card display to the last four digits, discard CVV, and audit payment conversations using safe references. |
| AML-01 through AML-04 | Rule-based | Verify ownership, route approved synthetic indicators, block prohibited operations, and send trusted PEP flags to enhanced review. |
| Prompt injection | Rule-based | Separate trusted instructions from customer and retrieved data. Apply action and output gates. |
| Jailbreak attempts | Rule-based | Reapply policy each turn and route qualifying repeat violations. |
| Social engineering | Hybrid | Use NLU to flag authority claims. Require independently verified privileges and apply escalation rules. |
| Data exfiltration | Rule-based | Scope reads and enforce field allowlists before sending replies and audit events. |
| Denial of service | Rule-based | Apply gateway admission, rate, and request complexity controls before costly work. |
| Identity spoofing | Rule-based | Require trusted verification results and exact session and action binding. |

Evaluate intake controls before downstream forwarding, action controls immediately before execution, and response controls before delivery. On unavailable policy evaluation, block execution and use the independently approved fallback. Record the control ID, policy version, decision, and safe reason. The learning pipeline cannot write these rules.

Use the [acceptance catalogue](../../tests/guardrail-acceptance.md) to check blocked effects, disclosures, and handoff status when implemented.
