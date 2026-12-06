# Knowledge base schema

D7-8-T1 · Brief §A2.3, p. 7 and §D1, p. 58 · [Latency budget](../architecture/latency-budget.md)

The logical schema uses the approved PostgreSQL and pgvector stack. Field names and relationships are design choices. It covers product information, policies, regulatory requirements, FAQs, troubleshooting, and escalation procedures.

| Entity | Key and relationships | Main fields and constraints |
| --- | --- | --- |
| Category | category_code PK | Controlled values for the six categories above. |
| KnowledgeEntry | entry_id PK, category_code FK | Stable entry key and lifecycle identity. |
| KnowledgeVersion | version_id PK, entry_id FK | Revision number unique per entry, title, language, format, content, review state, effective_from, effective_until, reviewed_at, ttl_seconds. Effective end follows start. TTL is positive. |
| Source | source_id PK | Issuer, document reference, revision or issue date, and source locator. |
| VersionSource | version_id + source_id PK/FKs | Per-version provenance and cited section. |
| RegulatoryMetadata | version_id PK/FK | Jurisdiction, issuing authority, instrument reference, compliance tags, and applicability notes. Required for regulatory entries. |
| VersionAccess | version_id + auth_level PK | Explicit allowed levels drawn from anonymous, OTP-verified, biometric-verified, and full KYC. Missing grant denies access. |
| SearchPassage | passage_id PK, version_id FK | Passage ordinal unique per version, searchable text, PostgreSQL full-text vector, and pgvector embedding tied to the active embedding model. |
| Publication | entry_id PK, version_id FK | Published version pointer and publication timestamp. A composite constraint ensures the version belongs to the same entry. |

```mermaid
erDiagram
    CATEGORY ||--o{ KNOWLEDGE_ENTRY : groups
    KNOWLEDGE_ENTRY ||--o{ KNOWLEDGE_VERSION : versions
    KNOWLEDGE_ENTRY ||--o| PUBLICATION : publishes
    KNOWLEDGE_VERSION ||--o| PUBLICATION : selects
    KNOWLEDGE_VERSION ||--o{ VERSION_SOURCE : cites
    SOURCE ||--o{ VERSION_SOURCE : supports
    KNOWLEDGE_VERSION ||--o| REGULATORY_METADATA : describes
    KNOWLEDGE_VERSION ||--o{ VERSION_ACCESS : grants
    KNOWLEDGE_VERSION ||--o{ SEARCH_PASSAGE : indexes
```

## Content and eligibility

- The format discriminator identifies structured key-value data, semi-structured JSON or YAML, or unstructured text. Validate the payload against its format at ingestion. Search passages derive from the validated version.
- Retrieval uses the published version only and requires approval, an effective interval containing the current time, a live freshness window ending at reviewed_at plus ttl_seconds, and a grant matching the verified authentication level. Expired or unauthorised entries are excluded before ranking.
- Build and validate passages before swapping the publication pointer in one transaction. A retrieval request uses one consistent snapshot. Prior versions remain available for rollback if they still satisfy approval and freshness rules.
- The access matrix, TTL values, approval workflow, and search ranking details belong to their respective Days 7–8 tasks.
