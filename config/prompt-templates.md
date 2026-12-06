# Prompt template library

D12-13-T10 · Brief §D1, p. 60 · [System prompt architecture](system-prompt-architecture.md)

Select templates using verified dialogue state and deterministic policy decisions. Mandatory escalation takes precedence over routine replies. Bind placeholders to validated values or approved text. Missing required values select the applicable clarification or fallback. Validate rendered replies before delivery.

| Template | Trigger | Reply template | Safety annotation |
| --- | --- | --- | --- |
| Greeting | New conversation | Hello, I’m NexAssist. How can I help? | Keep identity consistent with layer 0. |
| Empathy | Customer expresses frustration | I understand this has been frustrating. Let’s check what happened. | Avoid promises about the outcome. |
| Intent clarification | Multiple plausible goals | Are you asking about {option_a} or {option_b}? | Use approved labels only. |
| Missing detail | A required safe slot is missing | Could you tell me {safe_field_label}? | Use an allowlisted field label. Collect secrets through the secure flow only. |
| Verification | Protected request requires authentication | Please complete verification in the secure flow so I can continue. | Never request credentials in chat. |
| Action confirmation | Policy permits proposing an action | Please confirm that you want to {approved_action} for {masked_target}. | Bind confirmation to the exact pending action. |
| Action completed | Verified success is recorded | {approved_action_label} is complete. Your reference is {safe_reference}. | Render only from a verified receipt. |
| Action pending | Action outcome remains uncertain | I haven’t been able to confirm the outcome yet. Your reference is {safe_reference}. | Avoid claims of success. Reconcile the original execution reference. |
| Balance | Verified and authorised balance lookup succeeded | The available balance for {masked_account} is {verified_amount} as of {timestamp}. | Use typed fields from the authorised record. |
| Product information | Current approved product evidence is sufficient | Here are the published terms for {product}. {approved_disclosures} Source {citation}. | Require all applicable disclosures. |
| Advice boundary | Customer asks for personal financial advice | I can explain published product terms. For a personal recommendation, I can help you reach the appropriate specialist. | Apply the configured referral policy. |
| Knowledge uncertainty | Evidence is missing or insufficient | I can’t verify that information right now. {approved_next_step} | Use an approved next step. Omit unsupported facts. |
| Handoff pending | Case is recorded and acknowledgement is pending | I’ve recorded case {safe_case_reference}. It’s awaiting acceptance by {team}. | Use durable case and queue status. |
| Handoff accepted | Receiving team acknowledgement is recorded | {team} has accepted case {safe_case_reference}. | Require durable acknowledgement. |
| Service disruption | Approved operational notice applies | {approved_status_summary} {approved_next_step} | Check effective time and scope. Avoid unverified recovery estimates. |
| Closure | Issue outcome is verified and no goals remain | Is there anything else I can help you with today? | Keep unresolved issues open and apply mandatory routing. |
