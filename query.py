import argparse
import sqlite3

DB_PATH = "data/volunteer_data.db"

def run_query(persona, skill, min_confidence):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    query = """
    SELECT DISTINCT
        m.name,
        p.persona,
        p.confidence,
        m.last_active_date
    FROM members m
    JOIN persona_versions p ON m.id = p.member_id
    LEFT JOIN member_skills ms ON m.id = ms.member_id
    LEFT JOIN skills s ON ms.skill_id = s.id
    WHERE p.persona = ?
      AND p.confidence >= ?
    """

    params = [persona, min_confidence]

    if skill:
        query += " AND LOWER(s.name) = LOWER(?)"
        params.append(skill)

    query += """
    ORDER BY p.confidence DESC, m.last_active_date DESC
    """

    rows = cur.execute(query, params).fetchall()
    conn.close()

    if not rows:
        print("No matching volunteers found.")
        return

    for idx, row in enumerate(rows, start=1):
        name, persona, confidence, last_active = row
        print(
            f"{idx}. {name} | {persona} | "
            f"Confidence: {confidence} | Last Active: {last_active}"
        )

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Query volunteers by persona, skill, and confidence"
    )

    parser.add_argument("--persona", required=True, help="Persona (Mentor, Needs_Guidance, Passive)")
    parser.add_argument("--skill", help="Required skill (optional)")
    parser.add_argument("--min-confidence", type=float, default=0.0, help="Minimum confidence score")

    args = parser.parse_args()

    run_query(args.persona, args.skill, args.min_confidence)
