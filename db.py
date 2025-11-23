import sqlite3
from contextlib import closing

DB_PATH = "students.db"

SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    roll_number TEXT UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS grades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    subject TEXT NOT NULL,
    grade REAL NOT NULL CHECK (grade >= 0 AND grade <= 100),
    FOREIGN KEY(student_id) REFERENCES students(id) ON DELETE CASCADE
);
"""

def get_connection():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    with closing(conn):
        conn.executescript(SCHEMA)
        conn.commit()

if __name__ == "__main__":
    init_db()
    print("Database initialized.")
