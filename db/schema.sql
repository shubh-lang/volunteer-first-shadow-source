CREATE TABLE IF NOT EXISTS members (
  id INTEGER PRIMARY KEY,
  member_key TEXT UNIQUE,
  name TEXT,
  last_active_date TEXT
);

CREATE TABLE IF NOT EXISTS skills (
  id INTEGER PRIMARY KEY,
  name TEXT UNIQUE
);

CREATE TABLE IF NOT EXISTS member_skills (
  member_id INTEGER,
  skill_id INTEGER,
  UNIQUE(member_id, skill_id)
);

CREATE TABLE IF NOT EXISTS persona_versions (
  id INTEGER PRIMARY KEY,
  member_id INTEGER,
  persona TEXT,
  confidence REAL,
  model TEXT,
  created_at TEXT,
  is_current INTEGER DEFAULT 1
);
