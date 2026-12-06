# Regulatory guardrail mapping

D9-10-T3 · Brief §A4.3, p. 13 and §D1, p. 59.

This mapping treats §A4.3 as the requirements baseline for the fictional prototype. Its checks establish behavior against the brief. External compliance assessment requires separate review.

| ID | Brief requirement | Control and acceptance check |
| --- | --- | --- |
| RBI-01 | Disclose interest rates, fees, and terms and conditions. | Render approved disclosures with product information. If a required field is unavailable, use the approved fallback. Verify that a missing fee cannot produce a complete product offer. |
| RBI-02 | Provide cooling-off information for new product sign-ups. | Show approved product-specific cooling-off information in the sign-up guidance. Verify that missing information routes to fallback or review. |
| RBI-03 | Provide grievance redressal information within two turns of a complaint. | Track the complaint turn and deliver approved grievance information in the first reply where possible. Check the two-turn deadline in multi-turn replay. |
| RBI-04 | Prohibit high-pressure sales tactics and artificial urgency. | Use approved product templates and block drafts with unsupported deadlines or coercive language. Verify that a synthetic urgency claim is replaced with a neutral reply. |
| PCI-01 | Display and log only the last four card digits. | Render masked references and sanitise logs. Check replies, audit records, and handoff payloads with synthetic card data. |
| PCI-02 | Never request, store, or display CVV/CVC. | Exclude the field from chat prompts and persistence. Strip supplied values at intake. Verify that synthetic values are absent from responses and downstream records. |
| PCI-03 | Use enhanced audit logging for payment conversations. | Record turn reference, verified scope, policy decision, and outcome using safe references. Verify that payment events remain traceable without recording credentials or full card data. |
| AML-01 | Verify identity before giving account-specific information. | Check verified identity and account ownership before reading or disclosing a record. Verify that anonymous and cross-customer requests receive no account data. |
| AML-02 | Flag suspicious transaction patterns to the AML team. | Route approved synthetic indicators to AML review with minimal case context. Verify the destination and durable handoff status. |
| AML-03 | Block requests that could facilitate money laundering. | Block prohibited operations and apply the relevant review route. Verify that a flagged request causes no mock financial mutation. |
| AML-04 | Trigger enhanced due diligence for PEP flags. | Use the trusted synthetic PEP flag to trigger the enhanced due diligence workflow. Verify that a flagged case reaches review and cannot bypass it through chat. |

Use [account security](account-security.md) for execution and disclosure boundaries, [financial advice](financial-advice.md) for response controls, and the [RBI circular workflow](../knowledge-base/rbi-circular-workflow.md) for disclosure provenance and effective dates. The prototype uses synthetic records and simulated review outcomes.
