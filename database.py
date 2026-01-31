import sqlite3
from src.config import DB_PATH

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            event_type TEXT,
            src_path TEXT,
            dest_path TEXT,
            is_sensitive INTEGER,
            hash_before TEXT,
            hash_after TEXT,
            alert TEXT
        )
    """)
    conn.commit()
    conn.close()

def log_event(event):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        INSERT INTO events
        (timestamp, event_type, src_path, dest_path,
         is_sensitive, hash_before, hash_after, alert)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, event)
    conn.commit()
    conn.close()
