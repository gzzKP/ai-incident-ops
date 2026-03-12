import sqlite3
from pathlib import Path
from typing import Union


def init_db(path: Union[str, Path] = "incidents.db"):
    """Return a connection to the SQLite database, creating the results table.

    Args:
        path: filename or :class:`pathlib.Path` pointing to the database file.

    Returns:
        sqlite3.Connection object with the results table ready to use.
    """

    conn = sqlite3.connect(str(path))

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