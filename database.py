
import sqlite3
import os

DATABASE = os.path.join("instance", "exam.db")


def get_db_connection():
    os.makedirs("instance", exist_ok=True)

    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    return connection


def init_db():

    connection = get_db_connection()

    connection.executescript("""

        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT NOT NULL,
            question TEXT NOT NULL,
            options TEXT NOT NULL,
            correct_answer TEXT NOT NULL,
            difficulty TEXT DEFAULT 'Easy'
        );

        CREATE TABLE IF NOT EXISTS exam_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            subject TEXT NOT NULL,
            score INTEGER DEFAULT 0,
            percentage REAL DEFAULT 0,
            started_at TEXT NOT NULL,
            submitted_at TEXT,
            FOREIGN KEY(student_id) REFERENCES students(id)
        );

        CREATE TABLE IF NOT EXISTS attempt_answers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            attempt_id INTEGER NOT NULL,
            question_id INTEGER NOT NULL,
            selected_answer TEXT,
            FOREIGN KEY(attempt_id) REFERENCES exam_attempts(id),
            FOREIGN KEY(question_id) REFERENCES questions(id),
            UNIQUE(attempt_id, question_id)
        );

    """)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    init_db()
    print("Database created successfully!")
