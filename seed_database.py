
# seed_database.py

import json
from database import get_db_connection
from question_bank import QUESTION_BANK


def seed_questions():
    connection = get_db_connection()
    cursor = connection.cursor()

    inserted = 0

    for subject, questions in QUESTION_BANK.items():
        for item in questions:

            cursor.execute("""
                SELECT id FROM questions
                WHERE subject = ? AND question = ?
            """, (subject, item["question"]))

            if cursor.fetchone():
                continue

            cursor.execute("""
                INSERT INTO questions
                (subject, question, options, correct_answer, difficulty)
                VALUES (?, ?, ?, ?, ?)
            """, (
                subject,
                item["question"],
                json.dumps(item["options"]),
                item["answer"],
                item["difficulty"]
            ))

            inserted += 1

    connection.commit()
    connection.close()

    print(f"Successfully inserted {inserted} questions!")


if __name__ == "__main__":
    seed_questions()
