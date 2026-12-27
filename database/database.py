import sqlite3
from datetime import datetime


DATABASE_NAME = "data/candidates.db"


def create_database():

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS candidates (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            candidate_name TEXT,

            email TEXT,

            phone TEXT,

            domain TEXT,

            score INTEGER,

            matched_skills TEXT,

            missing_skills TEXT,

            recommendation TEXT,

            created_at TEXT

        )
    """)

    conn.commit()
    conn.close()


def save_candidate(
    candidate_name,
    email,
    phone,
    domain,
    score,
    matched_skills,
    missing_skills,
    recommendation
):

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO candidates
        (
            candidate_name,
            email,
            phone,
            domain,
            score,
            matched_skills,
            missing_skills,
            recommendation,
            created_at
        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (

        candidate_name,
        email,
        phone,
        domain,
        score,
        ", ".join(matched_skills),
        ", ".join(missing_skills),
        recommendation,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    ))

    conn.commit()
    conn.close()


def get_candidates():

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            candidate_name,
            domain,
            score,
            recommendation,
            created_at

        FROM candidates

        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows