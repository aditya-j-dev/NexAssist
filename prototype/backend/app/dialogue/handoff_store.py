from secrets import token_urlsafe
from hashlib import sha256
from psycopg.rows import dict_row

from .dispute_store import connect


def pending_handoffs() -> list[dict]:
    with connect() as db, db.cursor(row_factory=dict_row) as cursor:
        cursor.execute("""
            SELECT h.reference, h.queue, h.priority, h.trigger, h.created_at, r.kind
            FROM nexassist_handoffs h
            LEFT JOIN nexassist_support_requests r USING (reference)
            WHERE h.status = 'pending'
            ORDER BY h.priority, h.created_at, h.reference
            LIMIT 100
        """)
        return cursor.fetchall()


def enqueue(*, trigger: str | None = None, queue: str = "general_support", priority: str = "P2") -> str:
    reference = f"HANDOFF-{token_urlsafe(16)}"
    with connect() as db:
        db.execute(
            "INSERT INTO nexassist_handoffs (reference, trigger, queue, priority) "
            "VALUES (%s, %s, %s, %s)",
            (reference, trigger, queue, priority),
        )
    return reference


def enqueue_customer_request(token: str, kind: str) -> str | None:
    reference = f"HANDOFF-{token_urlsafe(16)}"
    with connect() as db:
        owner = db.execute(
            "SELECT customer FROM nexassist_customer_sessions "
            "WHERE token_hash = %s AND expires_at > now() FOR UPDATE",
            (sha256(token.encode()).digest(),),
        ).fetchone()
        if owner is None:
            return None
        existing = db.execute(
            """
            SELECT h.reference FROM nexassist_handoffs h
            JOIN nexassist_support_requests r USING (reference)
            WHERE r.customer = %s AND r.kind = %s AND h.status = 'pending'
            ORDER BY h.created_at DESC LIMIT 1
            """,
            (owner[0], kind),
        ).fetchone()
        if existing:
            return existing[0]
        db.execute("INSERT INTO nexassist_handoffs (reference) VALUES (%s)", (reference,))
        db.execute(
            "INSERT INTO nexassist_support_requests (reference, customer, kind) VALUES (%s, %s, %s)",
            (reference, owner[0], kind),
        )
    return reference


def handoff_status(reference: str, token: str = "") -> str | None:
    with connect() as db:
        row = db.execute(
            """
            SELECT h.status FROM nexassist_handoffs h
            LEFT JOIN nexassist_support_requests r USING (reference)
            LEFT JOIN nexassist_sandbox_disputes d USING (reference)
            LEFT JOIN nexassist_demo_transactions t ON t.reference = d.transaction_id
            WHERE h.reference = %s AND (
                (r.reference IS NULL AND d.reference IS NULL)
                OR EXISTS (
                    SELECT 1 FROM nexassist_customer_sessions s
                    WHERE s.token_hash = %s AND s.expires_at > now()
                    AND s.customer = coalesce(r.customer, t.customer)
                )
            )
            """,
            (reference, sha256(token.encode()).digest()),
        ).fetchone()
    return row[0] if row else None


def accept(reference: str) -> bool:
    with connect() as db:
        row = db.execute(
            """
            WITH accepted AS (
                UPDATE nexassist_handoffs
                SET status = 'accepted', accepted_at = now()
                WHERE reference = %s AND status = 'pending'
                RETURNING reference
            )
            INSERT INTO nexassist_audit_events (event_type, reference)
            SELECT 'handoff_accepted', reference FROM accepted
            RETURNING reference
            """,
            (reference,),
        ).fetchone()
        if row:
            return True
        existing = db.execute(
            "SELECT 1 FROM nexassist_handoffs WHERE reference = %s AND status = 'accepted'",
            (reference,),
        ).fetchone()
        return existing is not None


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv(".env")
    with connect() as db:
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS nexassist_handoffs (
                reference text PRIMARY KEY,
                status text NOT NULL DEFAULT 'pending',
                created_at timestamptz NOT NULL DEFAULT now(),
                accepted_at timestamptz
            );
            ALTER TABLE nexassist_handoffs
                ADD COLUMN IF NOT EXISTS trigger text,
                ADD COLUMN IF NOT EXISTS queue text NOT NULL DEFAULT 'general_support',
                ADD COLUMN IF NOT EXISTS priority text NOT NULL DEFAULT 'P2';
            CREATE TABLE IF NOT EXISTS nexassist_support_requests (
                reference text PRIMARY KEY REFERENCES nexassist_handoffs,
                customer text NOT NULL,
                kind text NOT NULL CHECK (kind IN ('complaint', 'callback')),
                created_at timestamptz NOT NULL DEFAULT now()
            );
            """
        )
