# Hierarchical intent taxonomy

D4-6-T1 · Brief §§A2.2 and A3.1–A3.4, pp. 6, 9–11 · §D1, pp. 57–58

A **primary** domain routes the request to the relevant policy area. A **secondary** family groups related goals within that domain. A **tertiary** leaf identifies the specific customer goal. The brief's stable IDs identify the leaves. Section A3 names 32 intents, which meets its 30+ expectation and Part D's 25+ minimum.

| ID | Primary domain | Secondary family | Tertiary label | Customer goal |
| --- | --- | --- | --- | --- |
| ACC-001 | Account | balance | check_account_balance | Check account balance |
| ACC-002 | Account | statement | request_account_statement | Request account statement |
| ACC-003 | Account | profile | update_contact_details | Update contact details |
| ACC-004 | Account | profile | update_mailing_address | Update mailing address |
| ACC-005 | Account | lifecycle | account_closure_request | Account closure request |
| ACC-006 | Account | lifecycle | nominee_update | Nominee update |
| ACC-007 | Account | lifecycle | account_upgrade_or_downgrade | Account upgrade or downgrade |
| TXN-001 | Transaction | status | transaction_status_enquiry | Transaction status enquiry |
| TXN-002 | Transaction | dispute | raise_transaction_dispute | Raise transaction dispute |
| TXN-003 | Transaction | upi | upi_payment_failure | UPI payment failure |
| TXN-004 | Transaction | status | neft_rtgs_status_check | NEFT/RTGS status check |
| TXN-005 | Transaction | recurring | recurring_payment_setup_or_cancellation | Recurring payment setup or cancellation |
| TXN-006 | Transaction | international | international_transfer_enquiry | International transfer enquiry |
| CRD-001 | Card | lifecycle | block_or_unblock_card | Block or unblock card |
| CRD-002 | Card | lifecycle | card_replacement | Card replacement |
| CRD-003 | Card | credit | credit_limit_change | Credit limit change |
| CRD-004 | Card | credit | emi_conversion | EMI conversion |
| CRD-005 | Card | rewards | reward_points_enquiry | Reward points enquiry |
| PRD-001 | Product | information | product_information | Product information |
| PRD-002 | Product | loan | loan_eligibility | Loan eligibility |
| PRD-003 | Product | deposit | fd_rd_rate_enquiry | FD/RD rate enquiry |
| PRD-004 | Product | insurance | insurance_enquiry | Insurance enquiry |
| PRD-005 | Product | advisory | investment_advisory_request | Investment advisory request |
| CMP-001 | Complaint | case | register_complaint | Register complaint |
| CMP-002 | Complaint | case | check_complaint_status | Check complaint status |
| CMP-003 | Complaint | case | escalate_complaint | Escalate complaint |
| CMP-004 | Complaint | feedback | provide_feedback | Provide feedback |
| CMP-005 | Complaint | callback | request_supervisor_callback | Request supervisor callback |
| SEC-001 | Security | fraud | report_fraud | Report fraud |
| SEC-002 | Security | phishing | report_phishing | Report phishing |
| SEC-003 | Security | credentials | reset_credentials | Reset credentials |
| SEC-004 | Security | activity | suspicious_activity_response | Suspicious activity response |

The hierarchy assigns the same secondary family to ACC-003 and ACC-004 while keeping the leaf distinction between contact details and mailing address. TXN-001 and TXN-002 remain separate paths because checking status and raising a dispute imply different next actions. For compound entries such as card block/unblock, the requested operation distinguishes the two branches within CRD-001. Classification supplies a hypothesis. The dialogue manager and guardrails determine whether any action can proceed.

Section A2.2 also identifies a General domain. It is reserved for general routing and excluded from the count of named §A3 leaves. The subsequent entity, disambiguation, and out-of-scope specifications will define their respective rules.
