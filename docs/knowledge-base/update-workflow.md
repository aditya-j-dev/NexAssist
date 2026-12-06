# Knowledge update and rollback

D7-8-T7 · Brief §A2.3, p. 7 and §D1, p. 58 · [Schema](schema.md)

The approval chain below is the proposed workflow for the prototype. Use versioned content and a publication pointer to keep retrieval available during routine updates.

| Stage | Responsible role | Gate and outcome |
| --- | --- | --- |
| Draft | Knowledge editor | Create a new revision with its source, effective window, freshness, access grants, and change rationale. Keep the live revision available. |
| Validate | Publication service | Check schema, provenance, dates, access grants, and search artifacts. Verify candidate passages are indexed and test retrieval against representative queries. Failed validation returns the draft for correction. |
| Approve | Knowledge reviewer, plus Risk and Compliance reviewer for regulatory or safety-sensitive content | Review the exact revision and evidence. Record decision and reviewer identity. Any material edit requires revalidation and new approval. |
| Publish | Authorised publisher | Recheck approval and eligibility at publication time. Atomically swap the pointer and record the old and new revisions. If the live pointer changed since review, reconcile against the current revision before retrying. |
| Monitor | Knowledge owner | Check retrieval quality, freshness, and access after publication. Start rollback or withdrawal when evidence shows the revision is unsafe, incorrect, or stale. |

## Rollback and withdrawal

The authorised publisher selects a prior approved revision and checks that it still applies, remains fresh, has valid access grants and search artifacts, and has not been superseded by a binding source. Restore it with an atomic pointer update and an audit event. If no safe revision qualifies, withdraw the current pointer and return the retrieval fallback for that entry. Record the reason, actor, timestamp, and affected revisions. Retain the withdrawn revision and its audit history for review.

Search requests use a consistent published snapshot. Any derived cache must preserve version and access scope and stop serving a replaced or withdrawn revision after publication changes. Recheck eligibility before using retrieved evidence if its publication or access status changed during the turn.

## Acceptance scenarios

- Failed validation or missing required approval leaves the existing pointer unchanged.
- A concurrent publication detects a stale expected pointer and preserves the newer revision until reconciliation.
- Rollback restores an eligible revision. If every prior revision is stale or revoked, withdrawal makes the entry unavailable.
- A reader sees one complete revision during a swap. The next request excludes withdrawn or expired content.

The next tasks define the RBI circular process and authentication-level access matrix.
