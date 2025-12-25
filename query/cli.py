import sqlite3

conn = sqlite3.connect("data/volunteer_data.db")
cur = conn.cursor()

query = """
SELECT m.name, p.persona, p.confidence, m.last_active_date
FROM members m
JOIN persona_versions p ON m.id = p.member_id
ORDER BY p.confidence DESC, m.last_active_date DESC
"""

for row in cur.execute(query):
    print(row)

conn.close()
