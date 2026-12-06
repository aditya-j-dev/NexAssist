# Gap audit

**Audit ID:** NEX-INT-AUDIT-001  
**Status:** internal only — not eligible for customer retrieval  
**Audit date:** 14 November 2026 (Asia/Kolkata)

## Scope and inspected inputs

The repository was inspected before drafting. Root inputs read: `README.md`, `TRACEABILITY.md`, `DECISIONS.md`, and `PROGRESS.md`. Architecture inputs read: `audit-logging.md`, `brief-annotations.md`, `component-contracts.md`, `deliverable-dependencies.md`, `dialogue-state-machine.md`, `failure-modes.md`, `latency-budget.md`, `risk-assessment.md`, `scalability.md`, `submission-review.md`, and `system-architecture.md`. Intent inputs read: `confidence-fallback.md`, `disambiguation.md`, `entity-validation.md`, `intent-taxonomy.md`, `multi-intent.md`, `out-of-scope.md`, `sample-utterances.md`, and `slot-filling.md`. Knowledge inputs read: `access-matrix.md`, `query-rewriting.md`, `rbi-circular-workflow.md`, `reranking.md`, `retrieval-confidence.md`, `retrieval-fusion.md`, `sample-entries.md`, `schema.md`, `update-workflow.md`, and `sample-entries.json`. Guardrail inputs read: `account-security.md`, `adversarial-defences.md`, `enforcement-strategy.md`, `false-positives.md`, `financial-advice.md`, `incident-response.md`, `monitoring-dashboard.md`, and `regulatory-compliance.md`. Escalation inputs read: `handoff-protocol.md`, `quality-and-de-escalation.md`, `queue-management.md`, `team-selection.md`, and `triggers.md`. Learning inputs read: `ab-testing.md`, `customer-satisfaction.md`, `data-pipeline.md`, `experiment-governance.md`, `immutable-safety.md`, `model-update-strategy.md`, `resolution-outcomes.md`, `safe-release.md`, and `supervisor-correction.md`.

NLU and implementation inputs read: `prototype/nlu/config.yml`, `prototype/nlu/data/nlu.yml`, `prototype/backend/app/knowledge/intent_policies.json`, `public_faq.json`, `public_faq.py`, `schema.sql`, `seed_faq.py`, and `index_faq.py`; plus `prototype/backend/app/dialogue/intent_policy.py`, `demo_bank.py`, `mock_dispute.py`, `starter.py`, `routing.py`, `rasa.py`, `handoff_store.py`, `dispute_store.py`, and `prototype/backend/app/main.py`. The repository scan found no supplied PDF, DOCX, XLSX, or local project brief. `docs/architecture/brief-annotations.md` is the available brief-derived source and was used as a secondary project input.

The audit also verified current high-level regulatory references against official RBI material on 14 November 2026: the RBI KYC FAQ, the RBI Commercial Banks Digital Payment Security Controls Directions, 2026, and the RBI RB-IOS 2026 FAQ. These references are cited in the relevant draft public documents. No legal interpretation was treated as final.

## Verified intent and implementation scope

`docs/intent-taxonomy/intent-taxonomy.md` defines exactly 32 leaf IDs: ACC-001–007, TXN-001–006, CRD-001–005, PRD-001–005, CMP-001–005, and SEC-001–004. `prototype/nlu/data/nlu.yml` has lowercase training labels for the same 32 IDs. `prototype/backend/app/main.py` validates the same ID ranges.

The actual prototype is synthetic. It can route basic policy guidance, ask for a statement period and format, look up a seeded demo transaction only from an authenticated demo cookie, create a mocked dispute after a simulated verification and confirmation, create a mocked handoff, and record limited feedback. The demo transaction states are only `pending`, `completed`, and `failed`. It does not implement real balances, account changes, closures, nominees, card issuance, rate booking, payment execution, loans, callbacks, fraud filing, or real complaint handling. The accessible source pack must not imply those features are live.

## Existing customer-facing material and reuse decision

| Existing source | What it supplies | Reuse decision |
| --- | --- | --- |
| `prototype/backend/app/knowledge/public_faq.json` | Approved synthetic one-sentence definitions for fixed and recurring deposits (`FAQ-001`, `FAQ-002`) | Reuse concepts only; insufficient for terms, rates, maturity, and support. |
| `prototype/backend/app/knowledge/intent_policies.json` | Short synthetic guidance for 30 IDs; explicitly says no verified deposit rate card | Reuse workflow wording and live-action boundary; not authoritative customer policy. |
| `docs/knowledge-base/schema.md`, `access-matrix.md`, `update-workflow.md` | Metadata, approval, freshness, access and rollback design | Reused as pack ingestion and publication requirements. |
| `docs/guardrails/*` | Credential protection, financial-advice limits, regulatory and defensive design | Reused to prevent credential collection, advice, and unauthorized action. |
| `docs/escalation/*` | Fifteen internal triggers, queues, handoff SLAs and context | Reused only as internal routing constraints; not exposed as customer promises. |
| `docs/intent-taxonomy/*` and NLU data | Stable intents, entities, slots and utterances | Preserved exactly in `intent-source-map.yaml`. |
| `docs/architecture/brief-annotations.md` | Requirements summary and page references to unavailable source PDF | Used with the stated limitation. |

## Confirmed gaps and drafted treatment

| Gap | Existing facts sufficient? | New draft source |
| --- | --- | --- |
| Customer agreement, digital terms, communications | No | `NEX-PUB-001` |
| Account opening, service, statement, profile, nominee, closure, dormancy | No | `NEX-PUB-002` |
| FD/RD terms, rate handling, maturity and early withdrawal | Definitions only | `NEX-PUB-003` and `rates.yaml` |
| Debit card lifecycle, replacement, limits; credit-card boundary | Partial routing only | `NEX-PUB-004`, `fees.yaml`, `limits.yaml` |
| UPI/NEFT/RTGS, recurring and international payments; status and disputes | Partial routing only | `NEX-PUB-005` and reference datasets |
| Personal loan product and servicing | No | `NEX-PUB-006` and rate/fee/limit datasets |
| Complaint, callback, privacy, consent, accessibility, support | Internal design only | `NEX-PUB-007` and `service-timelines.yaml` |
| Intent-to-source mapping and retrieval/action boundary | No complete map | `intent-source-map.yaml` |

## Conflicts and proposed resolution

1. **Deposit rates:** `intent_policies.json` says the demo has no verified rate card and must not quote a rate; this pack has proposed rate records. **Resolution:** retain the prototype response until `NEX-REF-RATES` is approved, published, fresh, and wired into retrieval. No draft rate is customer retrievable.
2. **Complaint and callback channels:** prototype says “talk to a human” and has mocked handoffs; no real channel or number exists. **Resolution:** documents name only proposed in-app/authorized channels and do not invent a phone number. Operations must approve channel details.
3. **Credit cards, insurance, international transfers:** intent taxonomy includes them, while no actual product terms or implementation exist. **Resolution:** mark credit card and insurance product claims unsupported; describe the international-transfer flow only as proposed and require approval.
4. **RBI external grievance route:** repository regulatory design predates the current RBI FAQ, which states RB-IOS 2026 replaced the 2021 scheme on 1 July 2026. **Resolution:** use current RBI FAQ as a review input; compliance must approve the final customer route and wording.
5. **Dormancy, FD/RD early withdrawal, recurring-payment cancellation, credit-card billing:** taxonomy can attract questions but source facts are absent. **Resolution:** do not fabricate terms; direct to authenticated product flow or support and add decisions in `review-decisions.md`.
