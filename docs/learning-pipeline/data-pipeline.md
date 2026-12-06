# Learning data pipeline

D11-T4 · Brief §A5, p. 15 and §D1, p. 59

| Input | Eligibility for reuse |
| --- | --- |
| [Supervisor corrections](supervisor-correction.md) | Use validated corrections with their original event references and reviewer provenance. Hold disputed labels until adjudication. |
| [Customer satisfaction](customer-satisfaction.md) | Preserve explicit ratings, missing responses, and implicit signals as distinct fields. Keep action attribution only when supported. |
| [Resolution outcomes](resolution-outcomes.md) | Retain verification evidence and label revisions. Mark provisional and immature outcomes so they cannot become confirmed training labels. |

1. **Collect.** Record source event ID, interaction and issue references, event and ingestion times, schema version, and policy and model versions. Deduplicate retries by source event ID. Append corrections and reconcile by effective time.
2. **Preprocess.** Validate schemas and references, minimise fields, and redact synthetic credentials and protected identifiers before export. Quarantine malformed or conflicting records and log safe rejection reasons. Restrict access to raw review records.
3. **Build features and labels.** Derive versioned features from information available at prediction time, such as intent, language, and prior turn context. Use later ratings, adjudicated corrections, and verified outcomes as labels or evaluation signals only. Preserve missing values explicitly.
4. **Split and version.** Group related conversations by synthetic customer, issue, and scenario family so related examples stay in one split. Keep held-out evaluation and the fixed safety suite out of training. Capture source cutoff, schema and transform versions, split rules, counts, and artifact hashes in a dataset manifest. Link the manifest to the corresponding MLflow run.
5. **Gate publication.** Check provenance, deduplication, redaction, label eligibility, and split isolation before publishing an immutable dataset snapshot. A failed gate preserves the previous approved snapshot. Release approval and safety regression remain separate from dataset approval.

## Acceptance checks

- Retried events produce one dataset record and adjudicated revisions retain lineage.
- A skipped rating stays missing and an immature outcome stays provisional.
- Synthetic credentials and protected identifiers are absent from exported features.
- Related records cannot span splits and later outcomes cannot enter prediction features.
- A failed quality gate leaves the approved snapshot unchanged. Rebuilding from the same versioned inputs reproduces the manifest and artifact hashes.
