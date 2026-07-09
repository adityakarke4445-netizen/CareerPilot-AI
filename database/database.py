import sqlite3


def init_db():
    conn = sqlite3.connect("careerpilot.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS history (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT,

        email TEXT,

        ats_score REAL,

        resume_rating TEXT,

        recommended_role TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()


def save_analysis(name, email, ats_score, resume_rating, recommended_role):
    conn = sqlite3.connect("careerpilot.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO history
    (name, email, ats_score, resume_rating, recommended_role)
    VALUES (?, ?, ?, ?, ?)
    """, (
        name,
        email,
        ats_score,
        resume_rating,
        recommended_role
    ))

    conn.commit()
    conn.close()
    
def get_history():
    conn = sqlite3.connect("careerpilot.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name, email, ats_score,
               resume_rating, recommended_role,
               created_at
        FROM history
        ORDER BY created_at DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows