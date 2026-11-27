from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "student_management_secret"

DATABASE = "students.db"


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_database():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            course TEXT NOT NULL,
            phone TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def index():
    conn = get_db_connection()
    students = conn.execute(
        "SELECT * FROM students ORDER BY id DESC"
    ).fetchall()
    conn.close()

    return render_template("index.html", students=students)


@app.route("/add", methods=["POST"])
def add_student():
    name = request.form["name"].strip()
    email = request.form["email"].strip()
    course = request.form["course"].strip()
    phone = request.form["phone"].strip()

    if not all([name, email, course, phone]):
        flash("Please fill in all fields.")
        return redirect(url_for("index"))

    conn = get_db_connection()
    conn.execute(
        "INSERT INTO students (name, email, course, phone) VALUES (?, ?, ?, ?)",
        (name, email, course, phone)
    )
    conn.commit()
    conn.close()

    flash("Student added successfully!")
    return redirect(url_for("index"))


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    conn = get_db_connection()
    conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()

    flash("Student deleted successfully!")
    return redirect(url_for("index"))


@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    conn = get_db_connection()

    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip()
        course = request.form["course"].strip()
        phone = request.form["phone"].strip()

        if not all([name, email, course, phone]):
            conn.close()
            flash("Please fill in all fields.")
            return redirect(url_for("edit_student", student_id=student_id))

        conn.execute("""
            UPDATE students
            SET name = ?, email = ?, course = ?, phone = ?
            WHERE id = ?
        """, (name, email, course, phone, student_id))

        conn.commit()
        conn.close()

        flash("Student updated successfully!")
        return redirect(url_for("index"))

    student = conn.execute(
        "SELECT * FROM students WHERE id = ?", (student_id,)
    ).fetchone()
    conn.close()

    if student is None:
        flash("Student not found.")
        return redirect(url_for("index"))

    return render_template("edit.html", student=student)


if __name__ == "__main__":
    create_database()
    app.run(debug=True)