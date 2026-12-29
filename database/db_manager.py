
import sqlite3
import json
from datetime import datetime

DATABASE_NAME = "meetwise.db"

def create_database():
    """Create the meeting database and table."""

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS meetings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            transcript TEXT,
            summary TEXT,
            action_items TEXT,
            decisions TEXT,
            deadlines TEXT,
            created_at TEXT
        )
    """)

    connection.commit()
    connection.close()

def save_meeting(title, transcript, summary,
                 action_items, decisions, deadlines):
    """Save meeting details into the database."""

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO meetings
        (title, transcript, summary, action_items,
         decisions, deadlines, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        title,
        transcript,
        summary,
        json.dumps(action_items),
        json.dumps(decisions),
        json.dumps(deadlines),
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()

def get_all_meetings():
    """Retrieve all saved meetings."""

    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM meetings ORDER BY id DESC")

    meetings = [dict(row) for row in cursor.fetchall()]

    connection.close()

    for meeting in meetings:
        meeting["action_items"] = json.loads(meeting["action_items"])
        meeting["decisions"] = json.loads(meeting["decisions"])
        meeting["deadlines"] = json.loads(meeting["deadlines"])

    return meetings