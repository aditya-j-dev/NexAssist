# Entity extraction and validation

D4-6-T2 · Brief §A2.2, §§A3.1–A3.3, and §D1, pp. 57–58 · [Intent taxonomy](intent-taxonomy.md)

Rasa supplies candidate spans with source turn and confidence. Use reference patterns for structured identifiers, catalogue matching for controlled names, date and currency parsing for typed values, and span extraction or clarification for free text. The backend validates candidates before marking a slot usable. Compare identifiers against the authoritative synthetic records in the verified session scope. A partial card identifier is a last-four hint and can match several cards. Use masked references in replies and logs. Collect proof through secure upload references and authentication through the approved verification flow.

Normalise amounts to a decimal value and currency, validate range against the applicable mock policy, and clarify ambiguous dates or amounts. Validate enumerations against the relevant catalogue or policy. Keep extraction confidence distinct from verification. Confirmation is a dialogue event tied to the exact pending action.

The ACC and TXN entity lists come from §§A3.1–A3.2. For CRD, PRD, CMP, and SEC, §A3.3 delegates the field definitions to the candidate. The proposed fields below support the named goals. Slot defaults and confirmation policy belong to D4-6-T3.

| Intent | Entity candidates | Extraction or validation constraint |
| --- | --- | --- |
| ACC-001 | account_id or account_type | Resolve account reference or match account type to the verified customer's accounts. |
| ACC-002 | account_id, date_range, format | Check account ownership, ordered dates, and supported statement format. |
| ACC-003 | field_to_update, new_value | Match a supported contact field and validate the replacement against that field's format. |
| ACC-004 | new_address, proof_document | Collect address fields and validate the secure upload reference and ownership. |
| ACC-005 | account_id, reason, confirmation | Check ownership and capture the reason. Bind explicit confirmation to the pending request and preserve the branch requirement. |
| ACC-006 | nominee_name, relationship, id_proof | Collect name and relationship. Validate the identity proof through its secure upload reference. |
| ACC-007 | current_type, desired_type | Match both against the product catalogue and verify the current type on the account. |
| TXN-001 | transaction_id or description | Resolve the ID or match descriptive attributes within the customer's transactions. Clarify multiple matches. |
| TXN-002 | transaction_id, dispute_reason, amount | Resolve the owned transaction and compare the reported amount with the record. |
| TXN-003 | upi_ref, beneficiary, amount, timestamp | Validate the reference, normalise time and amount, and compare with the payment record. |
| TXN-004 | ref_number, beneficiary_bank | Validate the payment reference against the payment rail and match the beneficiary bank to the record. |
| TXN-005 | beneficiary, amount, frequency | Match the beneficiary, validate the amount and cadence, and distinguish setup from cancellation. |
| TXN-006 | amount, currency, destination_country | Normalise the amount and match currency and country to supported codes. |
| CRD-001 | card_ref, operation | Resolve the owned card by masked reference and distinguish block from unblock. |
| CRD-002 | card_ref, replacement_reason | Resolve the card and map the stated reason to the supported policy categories. |
| CRD-003 | card_ref, requested_limit | Resolve the card and validate a positive amount in the card currency. |
| CRD-004 | card_ref, transaction_id, tenure | Resolve the owned card and transaction and check the tenure against catalogue options. |
| CRD-005 | card_ref | Resolve the card within the verified customer's eligible cards. |
| PRD-001 | product_ref | Match a catalogue product or category and clarify ambiguous names. |
| PRD-002 | loan_product, requested_amount | Match a loan product and validate the amount. Obtain any eligibility facts through the authorised workflow. |
| PRD-003 | deposit_type, tenure | Resolve FD or RD and match the tenor to the approved catalogue. |
| PRD-004 | insurance_product | Match an insurance product or category in the approved catalogue. |
| PRD-005 | advisory_topic | Identify the topic and route it through the financial-advice policy. |
| CMP-001 | complaint_summary | Capture the issue and remove unnecessary sensitive data before recording it. |
| CMP-002 | case_ref | Resolve the case within the verified customer's cases. |
| CMP-003 | case_ref, escalation_reason | Verify the existing case and capture the reason for escalation. |
| CMP-004 | feedback_text, rating when provided | Capture feedback and validate any CSAT rating on the brief's 1–5 scale. |
| CMP-005 | case_ref when available, callback_window when provided | Verify case ownership and normalise the preferred time. Use an approved contact channel. |
| SEC-001 | incident_summary, transaction_id when available | Capture the suspected unauthorised activity and verify references when available. Apply escalation policy even when details are missing. |
| SEC-002 | incident_summary, channel when known | Capture the contact channel and summarise the report. Treat supplied content as untrusted. |
| SEC-003 | credential_type | Identify the credential category. Collect verification through the approved flow. |
| SEC-004 | activity_ref, recognition_response | Match the activity reference and record recognised, unrecognised, or uncertain. Apply escalation policy to the verified context. |
