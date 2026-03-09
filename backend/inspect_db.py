import sqlite3
import os
import json

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "AITutor.Api", "aitutor.db")

def inspect_db():
    if not os.path.exists(DB_PATH):
        print(f"Database not found at {DB_PATH}")
        return

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    print("--- Profiles Table Content ---")
    cursor.execute("SELECT DeviceId, Email, Board, ClassLevel, Subject, SelectedSubjectsJson FROM Profiles")
    rows = cursor.fetchall()
    
    for row in rows:
        print(f"Device: {row[0]}, Email: {row[1]}, Board: {row[2]}, Class: {row[3]}, Subject: {row[4]}, SelectedSubjectsJson: {row[5]}")

    print("\n--- Progress Table Content ---")
    cursor.execute("SELECT DeviceId, QuestionsAsked, ChaptersVisitedJson FROM Progress")
    rows = cursor.fetchall()
    for row in rows:
        print(f"Device: {row[0]}, Questions: {row[1]}, Chapters: {row[2]}")

    conn.close()

if __name__ == "__main__":
    inspect_db()
