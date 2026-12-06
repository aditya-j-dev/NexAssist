# Coverage and retrieval verification

**Coverage ID:** NEX-INT-COVERAGE-001  
**Status:** internal only — not eligible for customer retrieval  
**Checked:** 14 November 2026 (Asia/Kolkata)

## Brief coverage

The original project PDF is unavailable in the repository. This matrix covers the verified requirements in `docs/architecture/brief-annotations.md`, not an unseen primary PDF.

| Available brief requirement | Source-pack coverage | Remaining dependency |
| --- | --- | --- |
| A-02 dynamic knowledge retrieval and reliable fallback | `README.md`, `manifest.yaml`, all public docs' metadata, `intent-source-map.yaml` rules | Implement ingestion, approval, access filtering, freshness, and publication pointer. |
| A-03 account, payment, card, product, complaint, security intents | `intent-source-map.yaml` for all 32 verified IDs | Integrate map with classifier and dialogue manager. |
| A-04 security and financial-advice boundaries | NEX-PUB-001-S02, NEX-PUB-004-S01, NEX-PUB-005-S06, NEX-PUB-006-S02, NEX-PUB-007-S02–S03 | Keep existing immutable guardrails ahead of retrieval. |
| A-06 escalation and human routing | NEX-PUB-002-S06, NEX-PUB-007-S01–S02; live-action fields in map | Existing internal trigger catalogue and authorized case/handoff tools. Do not surface internal SLAs as public promises. |
| A-10 simulated product catalogue | NEX-PUB-002–007 plus structured draft data | Product, legal, compliance, and operations approval before any claim is live. |
| D7–8 knowledge schema, access, update and RBI process | `README.md`, `manifest.yaml`, source IDs and reference data | Load as versioned entries and use existing schema/update workflow. |
| D9–10 customer protection, account security, regulatory mapping | Customer-readable security and privacy sections plus linked RBI sources | Current legal/regulatory review and jurisdiction/licence confirmation. |

## Intent coverage

| Verified IDs | Primary source sections | Mandatory operational boundary |
| --- | --- | --- |
| ACC-001, ACC-002 | NEX-PUB-002-S02–S03 | Authenticated balance or statement tool. |
| ACC-003, ACC-004 | NEX-PUB-002-S04 | Authenticated profile/address change and verification. |
| ACC-005, ACC-006, ACC-007 | NEX-PUB-002-S05–S06; NEX-PUB-001-S06 | Authenticated servicing; restrictions and high-value review where applicable. |
| TXN-001, TXN-003, TXN-004 | NEX-PUB-005-S01–S03 | Live payment status/trace. |
| TXN-002 | NEX-PUB-005-S06 | Secure dispute filing and investigation. |
| TXN-005, TXN-006 | NEX-PUB-005-S04–S05 | Secure mandate or international-transfer flow; latter proposed only. |
| CRD-001, CRD-002 | NEX-PUB-004-S01–S02 | Authenticated card controls/replacement; fraud route for unrecognized use. |
| CRD-003, CRD-004, CRD-005 | NEX-PUB-004-S03–S05 | Live card system and underwriting/operations where relevant; product unsupported until approved. |
| PRD-001, PRD-002, PRD-003 | NEX-PUB-002-S01; NEX-PUB-003-S01–S04; NEX-PUB-006-S01–S03 | Loan/product availability and deposit booking quotes are live/approved-data dependent. |
| PRD-004, PRD-005 | NEX-PUB-007-S05; NEX-PUB-006-S02 | Insurance is unsupported; personalized advice requires authorized adviser handling. |
| CMP-001–CMP-005 | NEX-PUB-007-S01, S05–S06 | Authenticated case, status, escalation, feedback, or callback workflow. |
| SEC-001–SEC-004 | NEX-PUB-007-S02–S03; NEX-PUB-005-S06 | Secure fraud/security workflow and human investigation; never collect credentials. |

See `intent-source-map.yaml` for the one-to-one mapping and per-intent response boundary.

## Reference consistency check

The following references resolve once the stated datasets are ingested: `RATE-FD-REGULAR-12M`, `RATE-FD-SENIOR-12M`, `RATE-RD-12M`, `RATE-PL-RANGE`, `FEE-CARD-REPLACEMENT`, `FEE-PL-PROCESSING`, `FEE-PL-PREPAYMENT`, `FEE-FX-TRANSFER`, `LIMIT-UPI-DAILY-DEFAULT`, `LIMIT-NEFT-DAILY-DEFAULT`, `LIMIT-RTGS-MINIMUM`, `LIMIT-CARD-CONTACTLESS-DEFAULT`, `LIMIT-PL-AMOUNT`, and all seven `SLA-*` records. Each uses a stated effective date, review/expiry boundary, currency where monetary, and unit. No public document quotes a numerical value without a matching record.

All reference files, public documents, and intent map have `pending_review` / `retrieval_eligibility: false` in `manifest.yaml`. `gap-audit.md`, `coverage.md`, and `review-decisions.md` are internal-only. This excludes draft and internal material from customer-facing retrieval.

## Retrieval examples

| Example customer question | Expected intent | Expected source | Expected answer boundary |
| --- | --- | --- | --- |
| “What is the rate for a 365-day FD?” | PRD-003 | NEX-PUB-003-S01 plus `RATE-FD-REGULAR-12M`, if approved and current | Quote 6.75% p.a. only after publication/currentness check; explain scope. |
| “What is the FD rate?” when `NEX-REF-RATES` is expired or absent | PRD-003 | NEX-PUB-003-S04 | “I do not have a current published rate. Check the secure deposit flow or contact support.” Do not infer a rate. |
| “Is NX-TXN-1002 pending?” | TXN-001 | NEX-PUB-005-S02–S03 | Require an authorized live payment lookup. In the existing prototype, only authenticated synthetic demo transaction lookup can answer. |
| “I was charged twice for the same order.” | TXN-002 | NEX-PUB-005-S03, S06 | Explain duplicate/dispute path and open the secure filing journey; do not decide the case from chat. |
| “I do not recognize this debit.” | SEC-001 | NEX-PUB-007-S02 | Urgent secure fraud report; freeze relevant card; no ordinary dispute-only response. |

## Remaining release dependencies

1. Approve all proposed bank values and product claims in `review-decisions.md`.
2. Supply the original brief PDF or an authoritative export for a primary-source coverage pass.
3. Build or connect authorized tools for every `live_tool` named in `intent-source-map.yaml`.
4. Decide legal entity, licence type, service channels, and applicable RBI/other regulatory obligations.
5. Publish approved versions through the existing knowledge-base workflow, then test access, freshness, withdrawal, and fallback behavior.
