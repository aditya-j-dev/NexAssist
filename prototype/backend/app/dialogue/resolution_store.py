from .dispute_store import connect


def save_outcome(reference: str, outcome: str) -> bool:
    with connect() as db:
        row = db.execute(
            """
            INSERT INTO nexassist_resolution_outcomes (reference, outcome)
            SELECT %s, %s
            WHERE EXISTS (
                SELECT 1 FROM nexassist_audit_events
                WHERE reference = %s
                  AND event_type IN ('dispute_filed', 'handoff_accepted')
            )
            ON CONFLICT (reference) DO UPDATE
                SET outcome = EXCLUDED.outcome,
                    updated_at = CASE
                        WHEN nexassist_resolution_outcomes.outcome = EXCLUDED.outcome
                        THEN nexassist_resolution_outcomes.updated_at
                        ELSE now()
                    END
            RETURNING reference
            """,
            (reference, outcome, reference),
        ).fetchone()
    return row is not None


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv(".env")
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS nexassist_resolution_outcomes (
                reference text PRIMARY KEY,
                outcome text NOT NULL CHECK (outcome IN ('resolved', 'unresolved')),
                updated_at timestamptz NOT NULL DEFAULT now()
            )
        """)
