from psycopg.rows import dict_row

from .dispute_store import connect


def recent_evaluation_cases() -> list[dict]:
    with connect() as db, db.cursor(row_factory=dict_row) as cursor:
        cursor.execute("""
            SELECT a.reference, a.event_type, a.occurred_at, f.rating,
                   c.expected_intent, o.outcome
            FROM nexassist_audit_events a
            LEFT JOIN nexassist_feedback f USING (reference)
            LEFT JOIN nexassist_resolution_outcomes o USING (reference)
            LEFT JOIN LATERAL (
                SELECT expected_intent
                FROM nexassist_supervisor_corrections
                WHERE reference = a.reference
                ORDER BY id DESC LIMIT 1
            ) c ON true
            ORDER BY a.occurred_at DESC, a.reference, a.event_type
            LIMIT 50
        """)
        return cursor.fetchall()


def correction_review_candidates() -> list[dict]:
    with connect() as db, db.cursor(row_factory=dict_row) as cursor:
        cursor.execute("""
            SELECT c.id, c.reference, c.expected_intent, c.created_at,
                   f.rating, o.outcome
            FROM nexassist_supervisor_corrections c
            LEFT JOIN nexassist_feedback f USING (reference)
            LEFT JOIN nexassist_resolution_outcomes o USING (reference)
            ORDER BY c.id DESC LIMIT 100
        """)
        return cursor.fetchall()
