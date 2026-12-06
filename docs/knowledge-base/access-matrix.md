# Knowledge base access matrix

D7-8-T9 · Brief §A2.3, p. 7 and §D1, p. 58 · [Schema](schema.md)

The matrix proposes grants for approved knowledge versions. A checkmark means the publisher can grant that exact level. Grants are explicit and apply only to the published version. Customer-specific balances, statements, and payment records are fetched separately through the authorised mock banking adapter.

| Content classification | Anonymous | OTP-verified | Biometric-verified | Full KYC |
| --- | --- | --- | --- | --- |
| Public product information, FAQs, and published policies | ✓ | ✓ | ✓ | ✓ |
| Guidance reserved for verified customers, such as protected payment troubleshooting procedures | — | ✓ | ✓ | ✓ |
| Protected guidance for biometric verification workflows, such as contact update procedures | — | — | ✓ | — |
| Protected guidance for full KYC workflows, such as nominee update procedures | — | — | — | ✓ |
| Internal escalation runbooks and reviewer-only regulatory notes | — | — | — | — |

Public excerpts of troubleshooting, escalation, and regulatory guidance may be published as separate public versions or entries where appropriate. Internal knowledge requires separate staff authorisation. A full KYC grant does not imply a biometric grant. Action-level authentication and consent are checked by the action policy.

## Enforcement

Use the server-verified authentication level. Filter by exact version grant, approval, effective dates, freshness, and publication status before either search branch ranks passages. Unknown scope or unavailable grant data fails closed. A verified anonymous session can use public grants. Recheck scope before using evidence if the session changes. Any retrieval cache must key results by authorisation scope and publication version and exclude revoked or expired entries.

## Acceptance checks

- Public content is eligible at all four levels when explicitly granted and current.
- Anonymous access excludes protected guidance even when it would rank first.
- Full KYC alone cannot retrieve biometric-only content.
- Internal content and versions with missing grants are excluded from customer retrieval.
- An expired session, revoked grant, or withdrawn revision cannot return previously cached protected evidence.
