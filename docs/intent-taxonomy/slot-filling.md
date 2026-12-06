# Slot filling and confirmation

D4-6-T3 · Brief §A2.1, §§A3.1–A3.3, §A4, §A9, and §D1 pp. 57–58 · [Entity validation](entity-validation.md)

Required slots apply to the named operation or response in each row. A mandatory escalation can proceed with partial context. Proposed handling for the §A3.3 intents is a dialogue design choice. Authentication and permission checks still apply after all slots are present.

1. Extract candidates from the current turn and eligible active context. Validate ownership, format, and scope using the entity specification.
2. Ask a targeted question for a missing or conflicting required slot. Optional values default to absent unless the table says otherwise. Use verified record values when applicable. Never infer consent, identity, authentication, or action arguments from defaults.
3. For an eligible action requiring confirmation, show the action and its masked target. Bind explicit approval to the exact pending action, verified identity, and state revision. A rejection, topic switch, or material change clears approval. Recheck authorisation before execution.
4. Process mandatory escalation before routine slot completion. Report the actual handoff or action outcome. Clarification establishes meaning and cannot authorise execution.

| Intent | Required slots | Optional slots | Default and confirmation strategy |
| --- | --- | --- | --- |
| ACC-001 | account_id or account_type resolving one account | None | No default. Read after verification. |
| ACC-002 | account_id, date_range, format | None | Ask for missing range or format. Read after verification. |
| ACC-003 | field_to_update, new_value | None | Confirm exact field and masked replacement before a permitted change. |
| ACC-004 | new_address, proof_document | None | Confirm the validated address change after proof verification. |
| ACC-005 | account_id, reason, confirmation | None | Explicit confirmation for the closure request. Preserve branch handoff. |
| ACC-006 | nominee_name, relationship, id_proof | None | Confirm the verified update before a permitted change. |
| ACC-007 | current_type, desired_type | None | Verify current type from the account and confirm the requested change. |
| TXN-001 | transaction_id or description resolving one transaction | None | Ask for a discriminator if several match. Read after verification. |
| TXN-002 | transaction_id, dispute_reason, amount | None | Confirm the transaction and dispute details before filing. |
| TXN-003 | upi_ref, beneficiary, amount, timestamp | None | Clarify conflicting details before checking the payment record. |
| TXN-004 | ref_number, beneficiary_bank | None | Read after verifying the matched record. |
| TXN-005 | operation, beneficiary, amount, frequency | None | Clarify setup versus cancellation. Provide approved guidance or handoff within §A4.2 boundaries. |
| TXN-006 | amount, currency, destination_country | None | Confirm ambiguous values through clarification. Information only. |
| CRD-001 | card_ref, operation | None | Confirm the exact masked card and requested operation where permitted. Apply mandatory escalation first. |
| CRD-002 | card_ref, replacement_reason | None | Confirm the replacement request and masked card. |
| CRD-003 | card_ref, requested_limit | None | Confirm request details before permitted routing. Apply approval policy. |
| CRD-004 | card_ref, transaction_id, tenure | None | Summarise requested terms and use approved information or human routing. |
| CRD-005 | card_ref | None | Read after verification. |
| PRD-001 | product_ref | None | Clarify ambiguous catalogue matches. |
| PRD-002 | loan_product, requested_amount | None | Clarify product and amount. Use approved eligibility information. |
| PRD-003 | deposit_type, tenure | None | Ask for an unspecified tenure before quoting a specific rate. |
| PRD-004 | insurance_product | None | Use approved product information. |
| PRD-005 | None for safe boundary response | advisory_topic | Omit unknown topic. Apply advice restrictions. |
| CMP-001 | complaint_summary | None | Confirm the captured issue before filing. |
| CMP-002 | case_ref | None | Read after verifying case ownership. |
| CMP-003 | case_ref, escalation_reason for routine escalation | None | Confirm the case where applicable. Mandatory handoff takes precedence. |
| CMP-004 | feedback_text for free-text feedback or rating for a rating-only submission | The other feedback field | Omit absent field. Keep the submitted value as provided. |
| CMP-005 | Verified callback route from trusted context | case_ref, callback_window | Omit absent preferences. Confirm the callback request before scheduling. |
| SEC-001 | None to trigger mandatory handoff | incident_summary, transaction_id | Carry available details into the handoff. Never delay mandatory routing for missing slots. |
| SEC-002 | None to trigger mandatory handoff | incident_summary, channel | Omit unknown details and route as required. |
| SEC-003 | credential_type for targeted guidance | None | Use approved verification flow. Never request the credential itself. |
| SEC-004 | activity_ref, recognition_response for recording a verified outcome | None | Allow uncertain as an explicit answer. Route mandatory triggers even when details are incomplete. |
