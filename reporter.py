import sqlite3
from src.config import DB_PATH

def generate_report():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("SELECT COUNT(*) FROM events")
    total = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM events WHERE alert IS NOT NULL")
    alerts = c.fetchone()[0]

    print("\n==== FINAL AUDIT REPORT ====")
    print(f"Total file events monitored : {total}")
    print(f"Security alerts triggered   : {alerts}")
    print("============================\n")

    conn.close()
