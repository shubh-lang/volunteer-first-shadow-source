import streamlit as st
import sqlite3
import pandas as pd

DB_PATH = "data/volunteer_data.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

st.set_page_config(page_title="Volunteer Classifier", layout="centered")

st.title("Volunteer Classification & Ranking")
st.write(
    "Query volunteers based on AI-derived persona, skills, confidence, and activity recency."
)

#filters
persona = st.selectbox(
    "Persona Classification",
    ["Mentor", "Needs_Guidance", "Passive"]
)

skill = st.text_input(
    "Required Skill (optional)",
    placeholder="e.g. Python, Trading"
)

min_confidence = st.slider(
    "Minimum Confidence Score",
    min_value=0.0,
    max_value=1.0,
    value=0.6,
    step=0.05
)

st.divider()

# query execution

if st.button("Run Query"):
    conn = get_connection()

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
        params.append(skill.strip())


    query += """
    ORDER BY p.confidence DESC, m.last_active_date DESC
    """

    df = pd.read_sql_query(query, conn, params=params)
    conn.close()

    if df.empty:
        st.warning("No matching volunteers found for the selected criteria.")
    else:
        st.success(f"Found {len(df)} matching volunteers")
        df.index = df.index + 1
        st.dataframe(df, use_container_width=True)
