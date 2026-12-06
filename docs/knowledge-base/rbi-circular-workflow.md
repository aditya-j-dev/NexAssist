# RBI circular knowledge management

D7-8-T8 · Brief §A2.3, p. 7, §D1, p. 58, and §E3 · [KB schema](schema.md) · [Update workflow](update-workflow.md)

This workflow describes how the fictional bank maintains regulatory knowledge. The approval roles follow the existing update workflow. The official RBI publication is the source for interpreting an instrument. [Reserve Bank of India](https://www.rbi.org.in/)

| Stage | Owner | Required record and action |
| --- | --- | --- |
| Register | Knowledge editor | Capture the official URL, issuing authority, circular number, title, issue date, source snapshot reference, and cited clauses. Deduplicate by instrument and revision. |
| Assess | Risk and Compliance | Record which clauses apply to NexBank, their effective dates, exceptions, and any correction, amendment, or supersession. Identify affected knowledge entries, products, customer groups, and response templates. Mark unresolved interpretation for review. |
| Draft and validate | Knowledge editor and publication service | Draft clause-linked summaries and tag jurisdiction, authority, applicability, and affected policy areas. Set effective windows and review expiry. Validate provenance, eligibility, retrieval, and the permitted response wording. |
| Approve and publish | Knowledge reviewer, Risk and Compliance reviewer, and authorised publisher | Review the exact revision. Activate it at the approved effective time. End eligibility of superseded clauses at the applicable boundary and keep unaffected clauses available. Record the publication and approvals. |
| Monitor and reconcile | Knowledge owner and Risk and Compliance | Review expiry and monitor official corrections. Reassess affected versions on a source change. Withdraw inaccurate guidance and use the approved fallback while applicability is unresolved. |

Keep issue date, effective date, review expiry, and publication timestamp distinct. A future-effective revision can be prepared in advance. It becomes eligible only at its effective time. Expired or withdrawn guidance is excluded from retrieval. Restore an earlier version only if its source remains applicable and it passes the existing rollback checks.

Track instrument and clause references through the source and regulatory metadata entities. Preserve the review decision, prior version, and change rationale for audit. The sample regulatory entries are synthetic drafts and require source verification before approval.

## Acceptance scenarios

- An instrument with a future effective date leaves applicable current guidance available until the effective boundary.
- An amendment to one clause replaces the affected guidance and preserves unaffected guidance.
- An unresolved conflict or withdrawn source removes affected guidance from use and triggers the approved fallback.
- A rollback candidate citing superseded guidance is rejected.
