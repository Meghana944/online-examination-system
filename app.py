import json

import random
from datetime import datetime, timedelta
from functools import wraps
from flask import (
    Flask, render_template, request,
    redirect, url_for, session, flash
)
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3

from database import init_db, get_db_connection

app = Flask(__name__)

# Used for session security. Change this before deployment.
app.config["SECRET_KEY"] = "online-exam-development-secret-key"

# Create database tables if they do not exist.
init_db()


# HOME PAGE
@app.route("/")
def home():
    if "student_id" in session:
        return redirect(url_for("dashboard"))

    return redirect(url_for("login"))


# STUDENT REGISTRATION
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not name or not email or not password or not confirm_password:
            flash("Please fill in all fields.")
            return redirect(url_for("register"))

        if len(password) < 6:
            flash("Password must contain at least 6 characters.")
            return redirect(url_for("register"))

        if password != confirm_password:
            flash("Passwords do not match.")
            return redirect(url_for("register"))

        password_hash = generate_password_hash(password)

        connection = get_db_connection()

        try:
            connection.execute(
                """
                INSERT INTO students (name, email, password_hash)
                VALUES (?, ?, ?)
                """,
                (name, email, password_hash)
            )

            connection.commit()
            flash("Registration successful! Please log in.")
            return redirect(url_for("login"))

        except sqlite3.IntegrityError:
            flash("This email is already registered.")

        finally:
            connection.close()

    return render_template("register.html")


# STUDENT LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        connection = get_db_connection()

        student = connection.execute(
            "SELECT * FROM students WHERE email = ?",
            (email,)
        ).fetchone()

        connection.close()

        if student and check_password_hash(
            student["password_hash"], password
        ):
            session.clear()
            session["student_id"] = student["id"]
            session["student_name"] = student["name"]

            flash("Login successful!")
            return redirect(url_for("dashboard"))

        flash("Invalid email or password.")

    return render_template("login.html")

def login_required(route_function):
    @wraps(route_function)
    def wrapper(*args, **kwargs):

        if "student_id" not in session:
            flash("Please log in first.", "warning")
            return redirect(url_for("login"))

        return route_function(*args, **kwargs)

    return wrapper

@app.route("/dashboard")
@login_required
def dashboard():

    subjects = [
        "Python",
        "HTML",
        "CSS",
        "JavaScript",
        "Java",
        "Logical & Reasoning",
        "Aptitude"
    ]

    connection = get_db_connection()

    subject_counts = {}

    for subject in subjects:
        result = connection.execute(
            "SELECT COUNT(*) AS total FROM questions WHERE subject = ?",
            (subject,)
        ).fetchone()

        subject_counts[subject] = result["total"]

    connection.close()

    return render_template(
        "dashboard.html",
        student_name=session["student_name"],
        subjects=subjects,
        subject_counts=subject_counts
    )


# START EXAM
@app.route("/start_exam/<subject>")
@login_required
def start_exam(subject):

    allowed_subjects = [
        "Python",
        "HTML",
        "CSS",
        "JavaScript",
        "Java",
        "Logical & Reasoning",
        "Aptitude"
    ]

    if subject not in allowed_subjects:
        flash("Invalid subject selected.")
        return redirect(url_for("dashboard"))

    connection = get_db_connection()

    questions = connection.execute(
        """
        SELECT id
        FROM questions
        WHERE subject = ?
        ORDER BY RANDOM()
        LIMIT 20
        """,
        (subject,)
    ).fetchall()

    if len(questions) < 20:
        connection.close()
        flash("Not enough questions available.")
        return redirect(url_for("dashboard"))

    started_at = datetime.now()

    cursor = connection.execute(
        """
        INSERT INTO exam_attempts
        (student_id, subject, score, percentage, started_at)
        VALUES (?, ?, 0, 0, ?)
        """,
        (
            session["student_id"],
            subject,
            started_at.isoformat()
        )
    )

    attempt_id = cursor.lastrowid

    connection.commit()
    connection.close()

    session["attempt_id"] = attempt_id
    session["exam_subject"] = subject
    session["exam_question_ids"] = [
        question["id"] for question in questions
    ]

    return redirect(url_for("exam"))


# EXAM PAGE
@app.route("/exam")
@login_required
def exam():

    if "attempt_id" not in session:
        return redirect(url_for("dashboard"))

    connection = get_db_connection()

    attempt = connection.execute(
        """
        SELECT * FROM exam_attempts
        WHERE id = ? AND student_id = ?
        """,
        (session["attempt_id"], session["student_id"])
    ).fetchone()

    if not attempt or attempt["submitted_at"]:
        connection.close()
        session.pop("attempt_id", None)
        return redirect(url_for("dashboard"))

    question_ids = session.get("exam_question_ids", [])

    if len(question_ids) != 20:
        connection.close()
        session.pop("attempt_id", None)
        return redirect(url_for("dashboard"))

    placeholders = ",".join("?" for _ in question_ids)

    rows = connection.execute(
        f"""
        SELECT id, question, options
        FROM questions
        WHERE id IN ({placeholders})
        """,
        question_ids
    ).fetchall()

    connection.close()

    question_map = {row["id"]: row for row in rows}

    if len(question_map) != 20:
        session.pop("attempt_id", None)
        return redirect(url_for("dashboard"))

    exam_questions = []

    for question_id in question_ids:
        row = question_map[question_id]

        exam_questions.append({
            "id": row["id"],
            "question": row["question"],
            "options": json.loads(row["options"])
        })

    end_time = datetime.fromisoformat(
        attempt["started_at"]
    ) + timedelta(minutes=20)

    remaining_seconds = max(
        0,
        int((end_time - datetime.now()).total_seconds())
    )

    return render_template(
        "exam.html",
        subject=session["exam_subject"],
        questions=exam_questions,
        remaining_seconds=remaining_seconds
    )

# SUBMIT EXAMINATION
@app.route("/submit_exam", methods=["POST"])
@login_required
def submit_exam():

    attempt_id = session.get("attempt_id")
    question_ids = session.get("exam_question_ids", [])

    if not attempt_id or len(question_ids) != 20:
        flash("No active examination found.")
        return redirect(url_for("dashboard"))

    connection = get_db_connection()

    attempt = connection.execute(
        """
        SELECT * FROM exam_attempts
        WHERE id = ? AND student_id = ?
        """,
        (attempt_id, session["student_id"])
    ).fetchone()

    if not attempt:
        connection.close()
        return redirect(url_for("dashboard"))

    if attempt["submitted_at"]:
        connection.close()
        session["last_attempt_id"] = attempt_id
        return redirect(url_for("result"))

    placeholders = ",".join("?" for _ in question_ids)

    questions = connection.execute(
        f"""
        SELECT id, options, correct_answer
        FROM questions
        WHERE id IN ({placeholders})
        """,
        question_ids
    ).fetchall()

    if len(questions) != 20:
        connection.close()
        flash("Unable to verify examination questions.")
        return redirect(url_for("dashboard"))

    score = 0

    for question in questions:

        question_id = question["id"]
        selected_answer = request.form.get(
            f"answer_{question_id}"
        )

        options = json.loads(question["options"])

        # Accept only an option belonging to this question.
        if selected_answer not in options:
            selected_answer = None

        correct_answer = question["correct_answer"]

        if selected_answer is not None and selected_answer == correct_answer:
            score += 1

        connection.execute(
            """
            INSERT OR REPLACE INTO attempt_answers
            (attempt_id, question_id, selected_answer)
            VALUES (?, ?, ?)
            """,
            (attempt_id, question_id, selected_answer)
        )

    percentage = (score / 20) * 100

    connection.execute(
        """
        UPDATE exam_attempts
        SET score = ?, percentage = ?, submitted_at = ?
        WHERE id = ? AND student_id = ?
        """,
        (
            score,
            percentage,
            datetime.now().isoformat(),
            attempt_id,
            session["student_id"]
        )
    )

    connection.commit()
    connection.close()

    session["last_attempt_id"] = attempt_id

    session.pop("attempt_id", None)
    session.pop("exam_subject", None)
    session.pop("exam_question_ids", None)

    return redirect(url_for("result"))


# RESULT PAGE

# RESULT PAGE
@app.route("/result")
@login_required
def result():

    attempt_id = session.get("last_attempt_id")

    if not attempt_id:
        return redirect(url_for("dashboard"))

    connection = get_db_connection()

    attempt = connection.execute(
        """
        SELECT * FROM exam_attempts
        WHERE id = ? AND student_id = ?
        """,
        (attempt_id, session["student_id"])
    ).fetchone()

    if not attempt or not attempt["submitted_at"]:
        connection.close()
        return redirect(url_for("dashboard"))

    # Retrieve incorrect and unanswered questions
    review_answers = connection.execute(
        """
        SELECT
            q.question,
            aa.selected_answer,
            q.correct_answer
        FROM attempt_answers AS aa
        JOIN questions AS q
            ON aa.question_id = q.id
        WHERE aa.attempt_id = ?
          AND (
              aa.selected_answer IS NULL
              OR aa.selected_answer != q.correct_answer
          )
        ORDER BY q.id
        """,
        (attempt_id,)
    ).fetchall()

    connection.close()

    return render_template(
        "result.html",
        attempt=attempt,
        review_answers=review_answers
    )
# STUDENT EXAM HISTORY
@app.route("/history")
@login_required
def history():

    connection = get_db_connection()

    attempts = connection.execute(
        """
        SELECT
            id,
            subject,
            score,
            percentage,
            started_at,
            submitted_at
        FROM exam_attempts
        WHERE student_id = ?
          AND submitted_at IS NOT NULL
        ORDER BY submitted_at DESC
        """,
        (session["student_id"],)
    ).fetchall()

    connection.close()

    return render_template(
        "history.html",
        attempts=attempts
    )
# STUDENT LOGOUT
# STUDENT LOGOUT
@app.route("/logout", methods=["POST"])
@login_required
def logout():

    session.clear()
    flash("You have logged out successfully.")

    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
