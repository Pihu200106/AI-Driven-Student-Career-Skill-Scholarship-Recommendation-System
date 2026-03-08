import sqlite3

def init_db():
    conn = sqlite3.connect("cgs.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS assessment (
        username TEXT,
        logic INTEGER,
        creative INTEGER,
        tech INTEGER,
        communication INTEGER
    )
    """)

    conn.commit()
    conn.close()

init_db()
