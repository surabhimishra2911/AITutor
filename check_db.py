
import sqlite3
import os

db_path = "AITutor.Api/aitutor.db"
if not os.path.exists(db_path):
    print(f"Database file not found at {db_path}")
    exit(1)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

try:
    print("Checking for ICSE subjects in SyllabusEntry...")
    cursor.execute("SELECT Subject, Grade FROM SyllabusEntry WHERE BoardId='ICSE'")
    rows = cursor.fetchall()
    if not rows:
        print("No ICSE entries found.")
    else:
        print(f"Found {len(rows)} entries.")
        for r in rows[:5]:
            print(r)
except Exception as e:
    print(f"Error querying database: {e}")
finally:
    conn.close()
