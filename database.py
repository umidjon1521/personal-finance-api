import sqlite3

DB_NAME = "expenses.db"


def get_conn():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY,
            title TEXT,
            amount REAL,
            category TEXT,
            month TEXT
        )
    """)

    conn.commit()
    conn.close()