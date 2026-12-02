import sqlite3

# Connect to Database
def connect_db():
    conn = sqlite3.connect("students.db")
    return conn


# Create Student Table
def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            roll_number TEXT UNIQUE NOT NULL,
            study_hours REAL,
            attendance REAL,
            assignment_score REAL,
            cgpa REAL,
            prediction TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


# Initialize Database
create_table()

print("Student Database Created Successfully!")

# Save Student Record
def save_student(name, roll, hours, attendance, assignment, cgpa, prediction):

    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO students
            (student_name, roll_number, study_hours,
             attendance, assignment_score, cgpa, prediction)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (name, roll, hours, attendance, assignment, cgpa, prediction))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()

  # Get All Student Records
def get_all_students():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students ORDER BY id DESC")

    students = cursor.fetchall()

    conn.close()

    return students   

 # Search Student by Roll Number
def search_student(roll_number):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE roll_number = ?",
        (roll_number,)
    )

    student = cursor.fetchone()

    conn.close()

    return student 