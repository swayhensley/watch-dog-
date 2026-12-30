-- The page where Watchdog writes every check.
-- IF NOT EXISTS: do nothing if the page is already there.
CREATE TABLE IF NOT EXISTS checks (
    id          BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, -- line number
    url         TEXT NOT NULL,                                   -- which site
    ok          BOOLEAN NOT NULL,                                -- is it up?
    status      INTEGER,                                         -- 200, 404... blank if no answer
    error       TEXT,                                            -- what went wrong, blank if nothing
    checked_at  TIMESTAMPTZ NOT NULL DEFAULT now()               -- when we checked
);

