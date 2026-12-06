import json
import logging
import os
import re
from pathlib import Path

from .embeddings import embed

ENTRIES = json.loads(Path(__file__).with_suffix(".json").read_text(encoding="utf-8"))
LOGGER = logging.getLogger(__name__)


def search_postgres(database_url: str, topic: str) -> str | None:
    import psycopg

    try:
        with psycopg.connect(
            database_url, connect_timeout=2, options="-c statement_timeout=1000"
        ) as connection:
            matches = connection.execute(
                """
                SELECT id, answer
                FROM nexassist_public_faq
                WHERE status = 'approved' AND audience = 'public'
                  AND search_vector @@ plainto_tsquery('english', %s)
                LIMIT 2
                """,
                (topic,),
            ).fetchall()
    except psycopg.Error:
        LOGGER.warning("PostgreSQL FAQ lookup unavailable")
        return None

    if len(matches) == 1:
        entry_id, answer = matches[0]
        return f"{answer} Source: NexAssist demo FAQ ({entry_id})."
    return None


def lookup_public_faq(text: str) -> str | None:
    definition_prefix = r"^(what (?:exactly )?(?:is|are)|what's|explain|tell me about)\s+"
    topic = re.sub(definition_prefix, "", text)
    topic = re.sub(r"^(a|an)\s+", "", topic)
    database_url = os.getenv("DATABASE_URL")
    if database_url:
        keyword_reply = search_postgres(database_url, topic)
        if keyword_reply or os.getenv("FAQ_SEMANTIC_SEARCH") != "1":
            return keyword_reply
        # The demo corpus contains definitions only.
        if re.match(definition_prefix, text) and not re.search(
            r"\b(rate|rates|interest|fee|fees|eligibility|recommend|best|should|my)\b",
            topic,
        ):
            return search_semantic(database_url, topic)
        return None
    for entry in ENTRIES:
        if (
            entry["status"] == "approved"
            and entry["audience"] == "public"
            and topic in entry["topics"]
        ):
            return f"{entry['answer']} Source: NexAssist demo FAQ ({entry['id']})."
    return None


def search_semantic(database_url: str, topic: str) -> str | None:
    import psycopg

    try:
        query_vector = embed(topic)
        with psycopg.connect(
            database_url, connect_timeout=2, options="-c statement_timeout=1000"
        ) as connection:
            matches = connection.execute(
                """
                SELECT id, answer, embedding <=> %s::vector AS distance
                FROM nexassist_public_faq
                WHERE status = 'approved' AND audience = 'public'
                  AND embedding IS NOT NULL
                ORDER BY distance, id
                LIMIT 2
                """,
                (query_vector,),
            ).fetchall()
    except (psycopg.Error, ImportError, OSError, RuntimeError):
        LOGGER.warning("Semantic FAQ lookup unavailable")
        return None

    if not matches or matches[0][2] > 0.45:
        return None
    entry_id, answer, distance = matches[0]
    if len(matches) == 2 and matches[1][2] - distance < 0.08:
        return None
    return f"{answer} Source: NexAssist demo FAQ ({entry_id})."
