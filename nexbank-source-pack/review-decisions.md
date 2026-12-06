# Review decisions

**Decision log ID:** NEX-INT-DECISIONS-001  
**Audience:** internal product, legal, compliance, operations, data, and engineering reviewers  
**Status:** internal only — never customer-facing retrieval  
**Prepared:** 14 November 2026 (Asia/Kolkata)

## Proposed fictional defaults requiring approval

| Decision ID | Proposed default | Affected files | Required owner |
| --- | --- | --- | --- |
| DEC-001 | Everyday Savings Account is for resident individuals aged 18+; complete application review target two business days. | NEX-PUB-002, `service-timelines.yaml` | Product, Compliance, Operations |
| DEC-002 | FD 365-day rates: 6.75% regular and 7.00% senior; RD 12-month rate: 6.50%; quarterly compounding. | NEX-PUB-003, `rates.yaml` | Treasury, Product, Compliance |
| DEC-003 | Debit-card replacement INR 199, waived for reported loss/theft; delivery target seven business days; contactless default INR 5,000. | NEX-PUB-004, `fees.yaml`, `limits.yaml`, `service-timelines.yaml` | Cards, Operations, Compliance |
| DEC-004 | UPI daily INR 100,000, NEFT app daily INR 500,000, RTGS minimum INR 200,000. | NEX-PUB-005, `limits.yaml` | Payments, Compliance |
| DEC-005 | International-transfer fee INR 500 excluding external charges/taxes, subject to destination, quote, documents, and compliance checks. | NEX-PUB-005, `fees.yaml` | Payments, FX/Compliance |
| DEC-006 | Personal loan INR 50,000–1,000,000, 11.50%–18.50% reducing-balance range, 1.50% processing fee capped INR 5,000, 3% prepayment charge after 12 EMIs. | NEX-PUB-006, all relevant reference datasets | Lending, Legal, Compliance |
| DEC-007 | Complaint final response target 30 calendar days; dispute acknowledgement one day; status update 10 business days; callback one business day. | NEX-PUB-005, NEX-PUB-007, `service-timelines.yaml` | Customer Operations, Legal, Compliance |
| DEC-008 | Support is in-app chat, secure case submission, and authorized callback only; no public number, email, branch, language list, or 24/7 promise. | NEX-PUB-007 | Customer Operations, Accessibility |

## Open questions and proposed resolution

| Decision ID | Question / unresolved point | Proposed resolution before publication |
| --- | --- | --- |
| DEC-009 | What is NexBank's legal entity and licence type? The regulatory scope differs for a commercial bank, payments bank, NBFC, or partner model. | Identify the entity and have legal/compliance map each product and policy to current obligations. |
| DEC-010 | Is a credit card offered? Taxonomy has credit intents but repository has no product terms. | Mark CRD-003–005 as unsupported publicly until card agreement, rates/fees, billing, EMI, rewards, and live systems are approved. |
| DEC-011 | Is insurance offered? | Mark PRD-004 unsupported until insurer, distribution model, product wording, exclusions, claims path, and required disclosures are supplied. |
| DEC-012 | What are dormant-account triggers, charges, notice, reactivation documents, and account types? | Obtain approved account policy; until then require an authenticated lookup/support review and do not state a period. |
| DEC-013 | What are FD/RD terms, tenures, minimums, payout options, tax treatment, missed-instalment rules, early-withdrawal adjustment, and renewal default? | Publish product term sheets and an authoritative schedule; retain the safe no-estimate fallback. |
| DEC-014 | What are card billing, credit-limit, late-payment, EMI, cash-advance, reward, and replacement operational rules? | Produce separate credit-card agreement and rate/fee schedule, then map CRD sections. |
| DEC-015 | What customer-support contacts and accessibility options are actually available? | Add verified channels, hours, languages, accessibility accommodations, complaint nodal contacts, and callback operation rules. |
| DEC-016 | What regulatory language applies to unauthorized transactions, complaint redress, data protection, international transfers, loans, and taxes? | Compliance to verify current official primary sources and approve jurisdiction-specific wording; do not infer statutory timelines from draft commitments. |
| DEC-017 | What reference-data TTL should apply? | Use a short production freshness period (recommended 24 hours for rates/limits) and set an approved `ttl_seconds` at ingestion; current draft only supplies a review/expiry date. |
| DEC-018 | Can an authenticated customer use every proposed service, and which authentication level is sufficient? | Define action policy separately. Follow repository access matrix: content access does not grant action authorization. |

## Proposed approval sequence

1. Product owners approve product existence, terms, values, and channel claims.
2. Treasury/cards/payments/lending data owners approve the exact structured records and change owners.
3. Legal and compliance approve customer terms, privacy, complaints, and all external regulatory references.
4. Operations approves support, callback, case, replacement, and servicing procedures.
5. Knowledge owner creates source records, access grants, TTLs, test passages, and publication candidates under `docs/knowledge-base/update-workflow.md`.
6. Engineering integrates approved sources with `intent-source-map.yaml` and validates authorized live-tool behavior before publication.
