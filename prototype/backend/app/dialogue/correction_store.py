from .dispute_store import connect


def save_correction(reference: str, expected_intent: str, reason: str) -> int | None:
    with connect() as db:
        row = db.execute(
            """
            INSERT INTO nexassist_supervisor_corrections (reference, expected_intent, reason)
            SELECT %s, %s, %s
            WHERE EXISTS (SELECT 1 FROM nexassist_audit_events WHERE reference = %s)
            RETURNING id
            """,
            (reference, expected_intent, reason, reference),
        ).fetchone()
    return row[0] if row else None


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv(".env")
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS nexassist_supervisor_corrections (
                id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                reference text NOT NULL,
                expected_intent text NOT NULL,
                reason text NOT NULL,
                created_at timestamptz NOT NULL DEFAULT now()
            )
        """)
