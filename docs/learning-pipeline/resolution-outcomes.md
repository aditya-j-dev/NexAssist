# Resolution outcome tracking

D11-T3 · Brief §A5.3, p. 15 and §D1, p. 59 · [Customer satisfaction](customer-satisfaction.md)

Track each issue separately within an interaction. Record its stable reference, related turns and cases, responsible channel, timestamps, policy and model versions, and verification evidence. Keep an open issue pending until evidence supports a terminal label. Verify resolution through a confirmed mock operation, a documented supervisor outcome, or a customer follow-up that confirms the issue was addressed. Closing chat or accepting a handoff does not establish resolution.

| Outcome | Evidence |
| --- | --- |
| Resolved-first-contact | Verified resolution during the initial contact without escalation. |
| Resolved-with-escalation | Verified resolution after a human handoff. |
| Unresolved-dropped | Contact ended without verified resolution or an active handoff. |
| Unresolved-escalated | The issue was escalated but remains unverified at the reporting cutoff. Mark the label provisional while the case stays open. |
| False-resolution | Subsequent evidence shows an issue recorded as resolved was not actually addressed. Retain the original label and append a correction. |

Record verified resolution after repeat contact without escalation as a resolution event. Keep it out of the first-contact numerator and report it separately from the five brief labels.

Link repeat contacts by verified synthetic customer and issue or case reference. Send ambiguous links for review. Report cumulative same-issue repeat contact within 7, 14, and 30 days from the initial contact. Deduplicate by interaction ID and report each window only for cohorts with enough follow-up. Reopening prompts review. A new issue or recurrence after a genuine resolution does not by itself establish false resolution.

Join outcome cohorts to synthetic retention and product adoption events where available. Report cohort denominators, missing observations, and associations without inferring causation. Pass versioned outcomes and evidence references into evaluation. Keep CSAT separate from resolution status.

## Acceptance checks

- Closing a conversation alone cannot produce a resolved label.
- An accepted handoff remains unresolved until verified evidence arrives.
- Duplicate repeat contacts count once and immature cohorts stay outside the corresponding denominator.
- A verified false resolution preserves the original record and appends a correction.
- Separate issues in one interaction can have different outcomes.
