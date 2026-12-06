from .dispute_store import connect


def save_rating(reference: str, rating: int) -> bool:
    with connect() as db:
        return (
            db.execute(
                """
            INSERT INTO nexassist_feedback (reference, rating)
            SELECT %s, %s
            WHERE EXISTS (
                SELECT 1 FROM nexassist_audit_events WHERE reference = %s
            )
            ON CONFLICT (reference) DO UPDATE
                SET rating = EXCLUDED.rating, updated_at = now()
            RETURNING reference
            """,
                (reference, rating, reference),
            ).fetchone()
            is not None
        )


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv(".env")
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS nexassist_feedback (
                reference text PRIMARY KEY,
                rating integer NOT NULL CHECK (rating BETWEEN 1 AND 5),
                updated_at timestamptz NOT NULL DEFAULT now()
            )
        """)
