import os

import psycopg
from dotenv import load_dotenv

from .embeddings import embed


def main() -> None:
    load_dotenv()
    with psycopg.connect(os.environ["DATABASE_URL"]) as connection:
        connection.execute(
            "ALTER TABLE nexassist_public_faq "
            "ADD COLUMN IF NOT EXISTS embedding vector(384)"
        )
        entries = connection.execute(
            "SELECT id, topics, answer FROM nexassist_public_faq "
            "WHERE status = 'approved' AND audience = 'public'"
        ).fetchall()
        with connection.cursor() as cursor:
            cursor.executemany(
                "UPDATE nexassist_public_faq SET embedding = %s::vector "
                "WHERE id = %s AND topics = %s AND answer = %s "
                "AND status = 'approved' AND audience = 'public'",
                [
                    (
                        embed(f"{topics}. {answer}", local_files_only=False),
                        entry_id,
                        topics,
                        answer,
                    )
                    for entry_id, topics, answer in entries
                ],
            )
    print(f"Processed {len(entries)} public FAQ entries.")


if __name__ == "__main__":
    main()
