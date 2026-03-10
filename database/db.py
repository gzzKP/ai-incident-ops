import sqlite3

def init_db():

    conn = sqlite3.connect("incidents.db")

    conn.execute("""
    CREATE TABLE IF NOT EXISTS results(

        incident_id INTEGER,
        classification TEXT,
        root_cause TEXT,
        summary TEXT,
        hallucination INTEGER,
        json_error INTEGER
    )
    """)

    conn.commit()

    return conn