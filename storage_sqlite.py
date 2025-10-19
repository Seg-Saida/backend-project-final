import sqlite3

DB_NAME = "students.db"

# список предметов (фиксированный)
SUBJECTS = ["Mathematics", "Physics", "Programming", "English", "Database Systems"]

# подключение к базе
def get_conn():
    connection = sqlite3.connect(DB_NAME)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON;")
    return connection

# добавить студента
def add_student(sid, name, marks):
    conn = get_conn()
    try:
        # добавляем самого студента
        conn.execute("INSERT INTO students (id, Full_Name) VALUES (?, ?)", (sid, name))
        # добавляем его оценки по всем предметам
        for subj in SUBJECTS:
            conn.execute(
                "INSERT INTO marks (student_id, subject, mark) VALUES (?, ?, ?)",
                (sid, subj, marks[subj])
            )
        conn.commit()
        print(" Студент добавлен")
    except Exception as e:
        print(" Ошибка при добавлении:", e)
    finally:
        conn.close()

# получить всех студентов
def list_students():
    conn = get_conn()
    students = []
    rows = conn.execute("SELECT * FROM students ORDER BY Full_Name").fetchall()
    for row in rows:
        sid = row["id"]
        # достаём оценки для этого студента
        marks_rows = conn.execute(
            "SELECT subject, mark FROM marks WHERE student_id = ?", (sid,)
        ).fetchall()
        marks = {m["subject"]: m["mark"] for m in marks_rows}
        students.append({"id": sid, "Full_Name": row["Full_Name"], "marks": marks})
    conn.close()
    return students

# найти по ID
def get_student_by_id(sid):
    conn = get_conn()
    st = conn.execute("SELECT * FROM students WHERE id = ?", (sid,)).fetchone()
    if not st:
        print("Студент не найден")
        return None
    marks_rows = conn.execute(
        "SELECT subject, mark FROM marks WHERE student_id = ?", (sid,)
    ).fetchall()
    marks = {m["subject"]: m["mark"] for m in marks_rows}
    conn.close()
    return {"id": st["id"], "Full_Name": st["Full_Name"], "marks": marks}

# найти по имени
def get_student_by_name(part_name):
    conn = get_conn()
    students = []
    rows = conn.execute(
        "SELECT * FROM students WHERE LOWER(Full_Name) LIKE LOWER(?)",
        (f"%{part_name}%",)
    ).fetchall()
    for st in rows:
        marks_rows = conn.execute(
            "SELECT subject, mark FROM marks WHERE student_id = ?", (st["id"],)
        ).fetchall()
        marks = {m["subject"]: m["mark"] for m in marks_rows}
        students.append({"id": st["id"], "Full_Name": st["Full_Name"], "marks": marks})
    conn.close()
    return students
