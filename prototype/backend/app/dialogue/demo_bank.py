import re
from hashlib import sha256
from secrets import token_urlsafe

from .dispute_store import connect

COOKIE_NAME = "nexassist_customer"
SESSION_SECONDS = 1800
TRANSACTION_REFERENCE = re.compile(r"\bNX-TXN-[0-9]{4}\b", re.IGNORECASE)


def issue_customer_session(customer: str) -> str:
    """Call from trusted backend code after the host has authenticated the customer."""
    if customer not in {"alice", "bob"}:
        raise ValueError("Unknown demo customer")
    token = token_urlsafe(32)
    with connect() as db:
        db.execute("DELETE FROM nexassist_customer_sessions WHERE expires_at <= now()")
        db.execute(
            """
            INSERT INTO nexassist_customer_sessions (token_hash, customer, expires_at)
            VALUES (%s, %s, now() + %s * interval '1 second')
            """,
            (sha256(token.encode()).digest(), customer, SESSION_SECONDS),
        )
    return token


def sign_out(token: str) -> None:
    with connect() as db:
        db.execute(
            "DELETE FROM nexassist_customer_sessions WHERE token_hash = %s",
            (sha256(token.encode()).digest(),),
        )


def account_balance(token: str):
    with connect() as db:
        return db.execute(
            """
            SELECT a.available_balance
            FROM nexassist_customer_sessions s
            JOIN nexassist_demo_accounts a ON a.customer = s.customer
            WHERE s.token_hash = %s AND s.expires_at > now()
            """,
            (sha256(token.encode()).digest(),),
        ).fetchone()


def statement_rows(token: str, period: str):
    with connect() as db:
        rows = db.execute(
            """
            SELECT t.reference, t.merchant, t.amount, t.booked_at
            FROM nexassist_customer_sessions s
            LEFT JOIN nexassist_demo_transactions t ON t.customer = s.customer
                AND t.status = 'completed'
                AND t.booked_at >= date_trunc('month', now(), 'Asia/Kolkata')
                    - %s * interval '1 month'
                AND t.booked_at < date_trunc('month', now(), 'Asia/Kolkata')
                    + %s * interval '1 month'
            WHERE s.token_hash = %s AND s.expires_at > now()
            ORDER BY t.booked_at, t.reference
            """,
            (int(period == "last"), int(period == "current"), sha256(token.encode()).digest()),
        ).fetchall()
    return [row for row in rows if row[0] is not None] if rows else None


def submit_dispute(token: str, transaction: str, *, confirm: bool) -> str | None:
    with connect() as db:
        owner = db.execute(
            """
            SELECT s.customer FROM nexassist_customer_sessions s
            JOIN nexassist_demo_transactions t ON t.customer = s.customer
            WHERE s.token_hash = %s AND s.expires_at > now()
                AND t.reference = %s AND t.status = 'completed'
            FOR UPDATE OF s, t
            """,
            (sha256(token.encode()).digest(), transaction),
        ).fetchone()
        if owner is None:
            return None
        existing = db.execute(
            "SELECT reference FROM nexassist_sandbox_disputes WHERE transaction_id = %s",
            (transaction,),
        ).fetchone()
        if existing:
            return existing[0]
        token_hash = sha256(token.encode()).digest()
        if not confirm:
            db.execute(
                """
                INSERT INTO nexassist_pending_disputes VALUES (%s, %s, now() + interval '5 minutes')
                ON CONFLICT (token_hash, transaction_id) DO UPDATE SET expires_at = excluded.expires_at
                """,
                (token_hash, transaction),
            )
            return ""
        pending = db.execute(
            """
            DELETE FROM nexassist_pending_disputes
            WHERE token_hash = %s AND transaction_id = %s AND expires_at > now()
            """,
            (token_hash, transaction),
        )
        if not pending.rowcount:
            return None
        reference = f"HANDOFF-{token_urlsafe(16)}"
        db.execute("INSERT INTO nexassist_handoffs (reference) VALUES (%s)", (reference,))
        db.execute(
            "INSERT INTO nexassist_sandbox_disputes VALUES (%s, %s)",
            (transaction, reference),
        )
        db.execute(
            "INSERT INTO nexassist_audit_events (event_type, reference) VALUES ('dispute_filed', %s)",
            (reference,),
        )
        return reference


def prepare_freeze(token: str, card: str) -> bool:
    with connect() as db:
        result = db.execute(
            """
            INSERT INTO nexassist_pending_freezes (token_hash, card, expires_at)
            SELECT s.token_hash, c.reference, now() + interval '5 minutes'
            FROM nexassist_customer_sessions s
            JOIN nexassist_sandbox_cards c ON c.customer = s.customer
            WHERE s.token_hash = %s AND s.expires_at > now() AND c.reference = %s
            ON CONFLICT (token_hash, card) DO UPDATE SET expires_at = excluded.expires_at
            """,
            (sha256(token.encode()).digest(), card),
        )
        return result.rowcount == 1


def freeze_card(token: str, card: str) -> bool:
    with connect() as db:
        row = db.execute(
            """
            SELECT c.frozen FROM nexassist_sandbox_cards c
            JOIN nexassist_customer_sessions s ON s.customer = c.customer
            WHERE c.reference = %s AND s.token_hash = %s AND s.expires_at > now()
            FOR UPDATE OF c
            """,
            (card, sha256(token.encode()).digest()),
        ).fetchone()
        if row is None:
            return False
        pending = db.execute(
            """
            DELETE FROM nexassist_pending_freezes
            WHERE token_hash = %s AND card = %s AND expires_at > now()
            """,
            (sha256(token.encode()).digest(), card),
        )
        if pending.rowcount != 1:
            return False
        if not row[0]:
            db.execute(
                "UPDATE nexassist_sandbox_cards SET frozen = true WHERE reference = %s",
                (card,),
            )
            db.execute(
                "INSERT INTO nexassist_card_audit (reference) VALUES (%s)",
                (card,),
            )
        return True


def transaction_status(token: str, reference: str | None) -> str:
    with connect() as db:
        row = db.execute(
            """
            SELECT t.reference, t.merchant, t.amount, t.status
            FROM nexassist_customer_sessions s
            LEFT JOIN LATERAL (
                SELECT reference, merchant, amount, status
                FROM nexassist_demo_transactions
                WHERE customer = s.customer
                  AND (%s::text IS NULL OR reference = %s)
                ORDER BY booked_at DESC, reference DESC
                LIMIT 1
            ) t ON true
            WHERE s.token_hash = %s AND s.expires_at > now()
            """,
            (reference, reference, sha256(token.encode()).digest()),
        ).fetchone()
    if row is None:
        return "Open NexAssist from your authenticated NexBank session to check a demo payment."
    found_reference, merchant, amount, status = row
    if found_reference is None:
        return (
            "I couldn't find that reference in your demo account."
            if reference
            else "I couldn't find a payment in your demo account."
        )
    return f"Payment {found_reference} to {merchant} for INR {amount:.2f} is {status}."


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv(".env")
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS nexassist_sandbox_cards (
                reference text PRIMARY KEY,
                customer text NOT NULL,
                frozen boolean NOT NULL DEFAULT false
            );
            INSERT INTO nexassist_sandbox_cards (reference, customer) VALUES
                ('NX-CARD-1001', 'alice'), ('NX-CARD-2001', 'bob')
            ON CONFLICT (reference) DO NOTHING;
            CREATE TABLE IF NOT EXISTS nexassist_demo_accounts (
                customer text PRIMARY KEY,
                available_balance numeric(12, 2) NOT NULL
            );
            INSERT INTO nexassist_demo_accounts VALUES
                ('alice', 24950.00), ('bob', 8120.00)
            ON CONFLICT (customer) DO NOTHING;
            CREATE TABLE IF NOT EXISTS nexassist_customer_sessions (
                token_hash bytea PRIMARY KEY,
                customer text NOT NULL,
                expires_at timestamptz NOT NULL
            );
            CREATE TABLE IF NOT EXISTS nexassist_demo_transactions (
                reference text PRIMARY KEY,
                customer text NOT NULL,
                merchant text NOT NULL,
                amount numeric(12, 2) NOT NULL,
                status text NOT NULL CHECK (status IN ('pending', 'completed', 'failed'))
            );
            INSERT INTO nexassist_demo_transactions VALUES
                ('NX-TXN-1001', 'alice', 'Maple Books', 850.00, 'completed'),
                ('NX-TXN-1002', 'alice', 'Metro Market', 1250.00, 'pending'),
                ('NX-TXN-2001', 'bob', 'Cedar Cafe', 420.00, 'failed')
            ON CONFLICT (reference) DO NOTHING;
            ALTER TABLE nexassist_demo_transactions
                ADD COLUMN IF NOT EXISTS booked_at timestamptz NOT NULL DEFAULT now();
            CREATE INDEX IF NOT EXISTS nexassist_demo_transactions_customer_booking
                ON nexassist_demo_transactions (customer, booked_at DESC, reference DESC);
            CREATE TABLE IF NOT EXISTS nexassist_pending_freezes (
                token_hash bytea REFERENCES nexassist_customer_sessions ON DELETE CASCADE,
                card text REFERENCES nexassist_sandbox_cards,
                expires_at timestamptz NOT NULL,
                PRIMARY KEY (token_hash, card)
            );
            CREATE TABLE IF NOT EXISTS nexassist_card_audit (
                reference text PRIMARY KEY REFERENCES nexassist_sandbox_cards,
                frozen_at timestamptz NOT NULL DEFAULT now()
            );
            CREATE TABLE IF NOT EXISTS nexassist_pending_disputes (
                token_hash bytea REFERENCES nexassist_customer_sessions ON DELETE CASCADE,
                transaction_id text REFERENCES nexassist_demo_transactions,
                expires_at timestamptz NOT NULL,
                PRIMARY KEY (token_hash, transaction_id)
            );
            CREATE TABLE IF NOT EXISTS nexassist_sandbox_disputes (
                transaction_id text PRIMARY KEY REFERENCES nexassist_demo_transactions,
                reference text UNIQUE NOT NULL
            );
        """)
