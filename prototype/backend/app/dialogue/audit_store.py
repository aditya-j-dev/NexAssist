def main() -> None:
    from dotenv import load_dotenv

    from .dispute_store import connect

    load_dotenv(".env")
    with connect() as db:
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS nexassist_audit_events (
                event_type text NOT NULL
                    CHECK (event_type IN ('dispute_filed', 'handoff_accepted')),
                reference text NOT NULL,
                occurred_at timestamptz NOT NULL DEFAULT now(),
                PRIMARY KEY (event_type, reference)
            )
            """
        )


if __name__ == "__main__":
    main()
