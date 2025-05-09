-- superset/init/create_access_log_table.sql

CREATE TABLE IF NOT EXISTS access_log (
  id SERIAL PRIMARY KEY,
  timestamp TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  user_id TEXT,
  action TEXT,
  resource TEXT,
  trust_score INT,
  decision BOOLEAN
);
