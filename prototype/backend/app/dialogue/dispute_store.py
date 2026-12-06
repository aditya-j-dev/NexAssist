import os

import psycopg


def connect():
    url = os.getenv("DATABASE_URL")
    if not url:
        raise psycopg.OperationalError("DATABASE_URL is required for mock disputes")
    return psycopg.connect(url, connect_timeout=2, options="-c statement_timeout=1000")


def save_case(reference: str, transaction: str) -> None:
    with connect() as db:
        db.execute(
            """
            WITH filed AS (
                INSERT INTO nexassist_mock_disputes (reference, transaction_id)
                VALUES (%s, %s) ON CONFLICT (reference) DO NOTHING
                RETURNING reference
            )
            INSERT INTO nexassist_audit_events (event_type, reference)
            SELECT 'dispute_filed', reference FROM filed
            """,
            (reference, transaction),
        )


def find_case(reference: str) -> tuple | None:
    with connect() as db:
        return db.execute(
            "SELECT transaction_id, status FROM nexassist_mock_disputes WHERE reference = %s",
            (reference,),
        ).fetchone()


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv(".env")
    with connect() as db:
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS nexassist_mock_disputes (
                reference text PRIMARY KEY,
                transaction_id text NOT NULL,
                status text NOT NULL DEFAULT 'filed',
                created_at timestamptz NOT NULL DEFAULT now()
            )
            """
        )
