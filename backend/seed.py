import os
import sqlite3
from curriculum_data import FULL_CURRICULUM

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "AITutor.Api", "aitutor.db")

def seed_subjects():
    print(f"Connecting to database at: {DB_PATH}")
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Clear existing data for a fresh, structured seed
    print("Clearing existing syllabus and topics data...")
    cursor.execute("DELETE FROM Topics")
    cursor.execute("DELETE FROM Syllabus")
    cursor.execute("DELETE FROM sqlite_sequence WHERE name IN ('Syllabus', 'Topics')")
    
    total_seeded = 0

    for board, grades in FULL_CURRICULUM.items():
        print(f"Seeding {board}...")
        for grade, subjects in grades.items():
            for subject, chapters in subjects.items():
                unit_map = {} # Map unit_name to unit_number
                unit_counter = 1
                
                for i, (unit_name, chapter_name, topics_list) in enumerate(chapters):
                    # Assign unit number
                    if unit_name not in unit_map:
                        unit_map[unit_name] = unit_counter
                        unit_counter += 1
                    
                    unit_num = unit_map[unit_name]
                    chapter_num = i + 1
                    
                    # Check if exists
                    cursor.execute("SELECT id FROM Syllabus WHERE BoardId = ? AND Grade = ? AND Subject = ? AND ChapterName = ?", 
                                 (board, grade, subject, chapter_name))
                    
                    if not cursor.fetchone():
                        # Determine textbook name dynamically
                        textbook = f"{board} Official {subject}"
                        if board == "CBSE": textbook = f"NCERT {subject}"
                        elif board == "Maharashtra": textbook = f"Balbharati {subject}"
                        
                        cursor.execute("""
                            INSERT INTO Syllabus (BoardId, Grade, Subject, UnitNumber, UnitName, ChapterNumber, ChapterName, TextbookName, Weightage)
                            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """, (board, grade, subject, unit_num, unit_name, chapter_num, chapter_name, textbook, "Medium"))
                        
                        syllabus_id = cursor.lastrowid
                        total_seeded += 1
                        
                        # Add topics from the list
                        for j, topic_name in enumerate(topics_list):
                            cursor.execute("""
                                INSERT INTO Topics (SyllabusEntryId, Name, [Order], EstimatedHours, Difficulty, PrerequisitesJson)
                                VALUES (?, ?, ?, ?, ?, ?)
                            """, (syllabus_id, topic_name, j+1, 1, "medium", "[]"))
    
    conn.commit()
    conn.close()
    print(f"Seeding complete! Added {total_seeded} new chapters.")

if __name__ == "__main__":
    seed_subjects()
