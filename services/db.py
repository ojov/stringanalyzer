import os
import sqlite3

DB_FILE = os.getenv("DATABASE_URL", "data.db")


def init_db() -> None:
    """Initialize the SQLite database with required tables."""
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute(
        '''
        CREATE TABLE IF NOT EXISTS strings (
            id TEXT PRIMARY KEY,
            value TEXT NOT NULL,
            properties TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        '''
    )
    conn.commit()
    conn.close()


essential_pragmas = (
    # Improve reliability and performance; safe defaults for most apps.
    "PRAGMA journal_mode=WAL;",
    "PRAGMA synchronous=NORMAL;",
)


def get_conn() -> sqlite3.Connection:
    """Return a new SQLite connection configured with essential pragmas."""
    conn = sqlite3.connect(DB_FILE)
    try:
        cur = conn.cursor()
        for stmt in essential_pragmas:
            cur.execute(stmt)
        cur.close()
    except Exception:
        # Pragmas are best-effort; ignore if not applicable
        pass
    return conn
