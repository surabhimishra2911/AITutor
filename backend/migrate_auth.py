import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "AITutor.Api", "aitutor.db")

def migrate():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    print("Backing up old tables...")
    cursor.execute("ALTER TABLE Profiles RENAME TO Profiles_old")
    cursor.execute("ALTER TABLE Progress RENAME TO Progress_old")

    print("Creating new tables...")
    cursor.execute("""
        CREATE TABLE Profiles (
            Id INTEGER PRIMARY KEY AUTOINCREMENT,
            DeviceId TEXT,
            Email TEXT UNIQUE,
            Pin TEXT,
            Board TEXT DEFAULT '',
            ClassLevel INTEGER DEFAULT 0,
            Subject TEXT DEFAULT '',
            Chapter TEXT DEFAULT '',
            UpdatedAt DATETIME
        )
    """)
    cursor.execute("CREATE INDEX idx_profiles_device ON Profiles(DeviceId)")

    cursor.execute("""
        CREATE TABLE Progress (
            Id INTEGER PRIMARY KEY AUTOINCREMENT,
            DeviceId TEXT,
            StudentId INTEGER,
            QuestionsAsked INTEGER DEFAULT 0,
            ChaptersVisitedJson TEXT DEFAULT '[]',
            LastActivityLabel TEXT DEFAULT '',
            UpdatedAt DATETIME,
            FOREIGN KEY(StudentId) REFERENCES Profiles(Id)
        )
    """)
    cursor.execute("CREATE INDEX idx_progress_device ON Progress(DeviceId)")

    print("Migrating guest profiles...")
    cursor.execute("""
        INSERT INTO Profiles (DeviceId, Board, ClassLevel, Subject, Chapter, UpdatedAt)
        SELECT DeviceId, Board, ClassLevel, Subject, Chapter, UpdatedAt FROM Profiles_old
    """)

    print("Migrating progress records...")
    cursor.execute("""
        INSERT INTO Progress (DeviceId, QuestionsAsked, ChaptersVisitedJson, LastActivityLabel, UpdatedAt)
        SELECT DeviceId, QuestionsAsked, ChaptersVisitedJson, LastActivityLabel, UpdatedAt FROM Progress_old
    """)

    # Link progress to profiles based on DeviceId (for existing guests)
    cursor.execute("""
        UPDATE Progress 
        SET StudentId = (SELECT Id FROM Profiles WHERE Profiles.DeviceId = Progress.DeviceId LIMIT 1)
    """)

    print("Removing old tables...")
    cursor.execute("DROP TABLE Profiles_old")
    cursor.execute("DROP TABLE Progress_old")

    conn.commit()
    conn.close()
    print("Migration complete!")

if __name__ == "__main__":
    migrate()
