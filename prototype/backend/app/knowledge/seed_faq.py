import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

from .public_faq import ENTRIES


def main() -> None:
    load_dotenv()
    schema = Path(__file__).with_name("schema.sql").read_text(encoding="utf-8")
    with psycopg.connect(os.environ["DATABASE_URL"]) as connection:
        connection.execute(schema)
        with connection.cursor() as cursor:
            cursor.executemany(
                """
                INSERT INTO nexassist_public_faq (id, status, audience, topics, answer)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (id) DO NOTHING
                """,
                [
                    (
                        entry["id"],
                        entry["status"],
                        entry["audience"],
                        " ".join(entry["topics"]),
                        entry["answer"],
                    )
                    for entry in ENTRIES
                ],
            )


if __name__ == "__main__":
    main()
