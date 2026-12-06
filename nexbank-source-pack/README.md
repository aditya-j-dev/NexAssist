# NexBank source pack

**Pack ID:** NEX-SOURCE-PACK-2026-11  
**Status:** published for the fictional NexBank sandbox  
**Effective:** 14 November 2026 (Asia/Kolkata)

The manifest controls customer retrieval. Public documents cover the sandbox terms and identify services that require a secure workflow or are unavailable. The reference data is internal. Loan prepayment and international transfer fees are pending review and cannot be treated as published charges. Internal review records preserve outstanding decisions for a real banking deployment.

## Contents

- `gap-audit.md` — inspected inputs, available content, gaps, conflicts, and proposed treatment.
- `public/` — draft customer-readable policies. Each document and heading has a stable ID.
- `reference-data/` — one authoritative draft record per rate, fee, limit, and service commitment.
- `intent-source-map.yaml` — the verified intent-to-source map and live-action boundary.
- `coverage.md` — coverage against the available brief annotations and all 32 intent IDs.
- `review-decisions.md` — approvals and unresolved questions; this is internal only.
- `manifest.yaml` — ingestion and eligibility metadata.

## Ingestion contract

Map each public Markdown document to `KnowledgeEntry` / `KnowledgeVersion` using its `document_id` as `entry_id`, its version as the revision, and its heading IDs as `SearchPassage` locators. Use `publication_status`, `effective_date`, `review_by`, and `retrieval_eligibility` from `manifest.yaml`. Map reference YAML records as `format: yaml` versions, keeping each `record_id` searchable and retaining its `replaces`/`expires_on` values.

The existing schema requires a source, access grant, approval state, effective window, TTL, and publication pointer. This pack adds the following recommended ingestion metadata because the current schema does not name them explicitly: `document_id`, `section_id`, `applicable_products`, `approval_status`, `retrieval_eligibility`, `record_id`, `record_type`, `unit`, `scope`, `quote_type`, `replaces`, `expires_on`, and `requires_live_tool`. Store those as validated structured content or version metadata; do not infer them from prose.

## Publishing rules

1. Validate every value against the relevant reference-data record.
2. Obtain the approvals named in `review-decisions.md` and update `manifest.yaml` from `pending_review` to `approved` only for the exact revision approved.
3. Grant public documents `anonymous`, `OTP-verified`, `biometric-verified`, and `full-KYC` access only after publication. Do not publish `review-decisions.md`, this audit, or draft-only material to customers.
4. If a rate, fee, limit, or regulatory interpretation expires, is missing, or does not match a live quote, do not answer with a number. Explain that the published information is unavailable and send the customer to the signed-in product flow or support.
5. Content may explain a process; it must never substitute for authentication, customer consent, an authorized banking tool, or a human decision.

## Validation performed

Links and source-section IDs are checked in `coverage.md`. The pack is a draft and intentionally has no live `Publication` pointer. See `gap-audit.md` for the audit scope and the absent original PDF.
