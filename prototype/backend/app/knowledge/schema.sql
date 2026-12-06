CREATE TABLE IF NOT EXISTS nexassist_public_faq (
    id text PRIMARY KEY,
    status text NOT NULL,
    audience text NOT NULL,
    topics text NOT NULL,
    answer text NOT NULL,
    search_vector tsvector GENERATED ALWAYS AS (to_tsvector('english', topics)) STORED
);

CREATE INDEX IF NOT EXISTS nexassist_public_faq_search
    ON nexassist_public_faq USING gin (search_vector);
