import yaml
import hashlib
from etl.loader import load_csv
from etl.pipeline import process_rows
from ai.enrich import enrich
from db.repository import connect, now

def make_member_key(name, bio):
    raw = f"{name}|{bio}".lower()
    return hashlib.sha256(raw.encode()).hexdigest()


with open("config/settings.yaml") as f:
    settings = yaml.safe_load(f)

df = load_csv("data/members_raw.csv")
clean = process_rows(df, settings["etl"]["required_fields"])

conn = connect()
cur = conn.cursor()

with open("db/schema.sql") as f:
    cur.executescript(f.read())

for r in clean:
    member_key = make_member_key(r["name"], r["bio"])

    cur.execute(
        """
        INSERT OR IGNORE INTO members(member_key, name, last_active_date)
        VALUES (?,?,?)
        """,
        (member_key, r["name"], r["last_active"])
    )

    cur.execute(
        "SELECT id FROM members WHERE member_key = ?",
        (member_key,)
    )
    member_id = cur.fetchone()[0]



    ai = enrich(r["bio"])


    cur.execute(
        """
        UPDATE persona_versions
        SET is_current = 0
        WHERE member_id = ?
        """,
        (member_id,)
    )


    cur.execute(
        """
        INSERT INTO persona_versions
        (member_id, persona, confidence, model, created_at, is_current)
        VALUES (?,?,?,?,?,1)
        """,
        (
        member_id,
        ai["persona"],
        ai["confidence"],
        settings["llm"]["model"],
        now()
        )
    )


    for s in ai["skills"]:
        cur.execute("INSERT OR IGNORE INTO skills(name) VALUES (?)", (s,))
        cur.execute("SELECT id FROM skills WHERE name=?", (s,))
        sid = cur.fetchone()[0]
        cur.execute(
         "INSERT OR IGNORE INTO member_skills(member_id, skill_id) VALUES (?,?)",(member_id, sid)
        )

conn.commit()
conn.close()
