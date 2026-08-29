from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


# ==================== DATABASE ====================

def init_db():
    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            name TEXT NOT NULL,
            class_name TEXT NOT NULL,
            age INTEGER NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS teachers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            teacher_id TEXT NOT NULL,
            name TEXT NOT NULL,
            subject TEXT NOT NULL,
            class_name TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            date TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            subject TEXT NOT NULL,
            marks INTEGER NOT NULL,
            total_marks INTEGER NOT NULL,
            grade TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# ==================== DASHBOARD ====================

@app.route("/")
def home():
    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM teachers")
    total_teachers = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM attendance WHERE status = 'Present'"
    )
    present_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM attendance")
    total_attendance = cursor.fetchone()[0]

    if total_attendance > 0:
        attendance_percentage = round(
            (present_count / total_attendance) * 100
        )
    else:
        attendance_percentage = 0

    cursor.execute(
        "SELECT SUM(marks), SUM(total_marks) FROM results"
    )
    result_data = cursor.fetchone()

    if result_data[1] and result_data[1] > 0:
        results_percentage = round(
            (result_data[0] / result_data[1]) * 100
        )
    else:
        results_percentage = 0

    conn.close()

    return render_template(
        "index.html",
        total_students=total_students,
        total_teachers=total_teachers,
        attendance_percentage=attendance_percentage,
        results_percentage=results_percentage
    )


# ==================== STUDENTS ====================

@app.route("/students")
def students():
    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()

    return render_template("students.html", students=students)


@app.route("/add_student", methods=["POST"])
def add_student():
    student_id = request.form["student_id"]
    name = request.form["name"]
    class_name = request.form["class_name"]
    age = request.form["age"]

    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO students
        (student_id, name, class_name, age)
        VALUES (?, ?, ?, ?)
        """,
        (student_id, name, class_name, age)
    )

    conn.commit()
    conn.close()

    return redirect("/students")


@app.route("/delete_student/<int:id>")
def delete_student(id):
    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/students")


@app.route("/edit_student/<int:id>")
def edit_student(id):
    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (id,)
    )
    student = cursor.fetchone()

    conn.close()

    return render_template(
        "edit_student.html",
        student=student
    )


@app.route("/update_student/<int:id>", methods=["POST"])
def update_student(id):
    student_id = request.form["student_id"]
    name = request.form["name"]
    class_name = request.form["class_name"]
    age = request.form["age"]

    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE students
        SET student_id = ?,
            name = ?,
            class_name = ?,
            age = ?
        WHERE id = ?
        """,
        (student_id, name, class_name, age, id)
    )

    conn.commit()
    conn.close()

    return redirect("/students")


# ==================== TEACHERS ====================

@app.route("/teachers")
def teachers():
    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM teachers")
    teachers = cursor.fetchall()

    conn.close()

    return render_template(
        "teachers.html",
        teachers=teachers
    )


@app.route("/add_teacher", methods=["POST"])
def add_teacher():
    teacher_id = request.form["teacher_id"]
    name = request.form["name"]
    subject = request.form["subject"]
    class_name = request.form["class_name"]

    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO teachers
        (teacher_id, name, subject, class_name)
        VALUES (?, ?, ?, ?)
        """,
        (teacher_id, name, subject, class_name)
    )

    conn.commit()
    conn.close()

    return redirect("/teachers")


@app.route("/delete_teacher/<int:id>")
@app.route("/edit_teacher/<int:id>")
def edit_teacher(id):
    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM teachers WHERE id = ?",
        (id,)
    )
    teacher = cursor.fetchone()

    conn.close()

    return render_template(
        "edit_teacher.html",
        teacher=teacher
    )


@app.route("/update_teacher/<int:id>", methods=["POST"])
def update_teacher(id):
    teacher_id = request.form["teacher_id"]
    name = request.form["name"]
    subject = request.form["subject"]
    class_name = request.form["class_name"]

    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE teachers
        SET teacher_id = ?,
            name = ?,
            subject = ?,
            class_name = ?
        WHERE id = ?
        """,
        (teacher_id, name, subject, class_name, id)
    )

    conn.commit()
    conn.close()

    return redirect("/teachers")
def delete_teacher(id):
    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM teachers WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/teachers")


# ==================== ATTENDANCE ====================

@app.route("/attendance")
def attendance():
    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM attendance")
    attendance = cursor.fetchall()

    conn.close()

    return render_template(
        "attendance.html",
        attendance=attendance
    )


@app.route("/add_attendance", methods=["POST"])
@app.route("/delete_attendance/<int:id>")
@app.route("/edit_attendance/<int:id>")
def edit_attendance(id):
    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM attendance WHERE id = ?",
        (id,)
    )

    record = cursor.fetchone()

    conn.close()

    return render_template(
        "edit_attendance.html",
        record=record
    )


@app.route("/update_attendance/<int:id>", methods=["POST"])
def update_attendance(id):
    student_id = request.form["student_id"]
    date = request.form["date"]
    status = request.form["status"]

    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE attendance
        SET student_id = ?,
            date = ?,
            status = ?
        WHERE id = ?
        """,
        (student_id, date, status, id)
    )

    conn.commit()
    conn.close()

    return redirect("/attendance")
def delete_attendance(id):
    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM attendance WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/attendance")
def add_attendance():
    student_id = request.form["student_id"]
    date = request.form["date"]
    status = request.form["status"]

    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO attendance
        (student_id, date, status)
        VALUES (?, ?, ?)
        """,
        (student_id, date, status)
    )

    conn.commit()
    conn.close()

    return redirect("/attendance")


# ==================== RESULTS ====================

@app.route("/results")
def results():
    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM results")
    results = cursor.fetchall()

    conn.close()

    return render_template(
        "results.html",
        results=results
    )


@app.route("/add_result", methods=["POST"])
def add_result():
    student_id = request.form["student_id"]
    subject = request.form["subject"]
    marks = request.form["marks"]
    total_marks = request.form["total_marks"]
    grade = request.form["grade"]

    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO results
        (student_id, subject, marks, total_marks, grade)
        VALUES (?, ?, ?, ?, ?)
        """,
        (student_id, subject, marks, total_marks, grade)
    )

    conn.commit()
    conn.close()

    return redirect("/results")


@app.route("/delete_result/<int:id>")
def delete_result(id):
    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM results WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/results")


@app.route("/edit_result/<int:id>")
def edit_result(id):
    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM results WHERE id = ?",
        (id,)
    )

    result = cursor.fetchone()

    conn.close()

    return render_template(
        "edit_result.html",
        result=result
    )
    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM results WHERE id = ?",
        (id,)
    )

    result = cursor.fetchone()

    conn.close()

    return render_template(
        "edit_result.html",
        result=result
    )


@app.route("/update_result/<int:id>", methods=["POST"])
def update_result(id):
    student_id = request.form["student_id"]
    subject = request.form["subject"]
    marks = request.form["marks"]
    total_marks = request.form["total_marks"]
    grade = request.form["grade"]

    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE results
        SET student_id = ?,
            subject = ?,
            marks = ?,
            total_marks = ?,
            grade = ?
        WHERE id = ?
        """,
        (student_id, subject, marks, total_marks, grade, id)
    )

    conn.commit()
    conn.close()

    return redirect("/results")
    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM results WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/results")
    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM results WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/results")
    student_id = request.form["student_id"]
    subject = request.form["subject"]
    marks = request.form["marks"]
    total_marks = request.form["total_marks"]
    grade = request.form["grade"]

    conn = sqlite3.connect("database/school.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO results
        (student_id, subject, marks, total_marks, grade)
        VALUES (?, ?, ?, ?, ?)
        """,
        (student_id, subject, marks, total_marks, grade)
    )

    conn.commit()
    conn.close()

    return redirect("/results")


# ==================== RUN APPLICATION ====================

if __name__ == "__main__":
    init_db()
    app.run(debug=True)