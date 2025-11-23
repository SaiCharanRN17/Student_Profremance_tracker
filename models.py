from dataclasses import dataclass, field
from typing import List, Optional, Dict
from db import get_connection

@dataclass
class Student:
    id: Optional[int]
    name: str
    roll_number: str
    grades: Dict[str, float] = field(default_factory=dict)

    def average(self) -> Optional[float]:
        if not self.grades:
            return None
        return sum(self.grades.values()) / len(self.grades)

class StudentTracker:
    def __init__(self):
        self.conn = get_connection()

    def add_student(self, name: str, roll_number: str) -> int:
        cur = self.conn.cursor()
        try:
            cur.execute("INSERT INTO students (name, roll_number) VALUES (?, ?)", (name.strip(), roll_number.strip()))
            self.conn.commit()
            return cur.lastrowid
        except Exception as e:
            self.conn.rollback()
            raise

    def get_student(self, student_id: Optional[int] = None, roll_number: Optional[str] = None) -> Optional[Student]:
        cur = self.conn.cursor()
        if student_id:
            cur.execute("SELECT * FROM students WHERE id = ?", (student_id,))
        elif roll_number:
            cur.execute("SELECT * FROM students WHERE roll_number = ?", (roll_number,))
        else:
            return None
        row = cur.fetchone()
        if not row:
            return None
        student = Student(id=row["id"], name=row["name"], roll_number=row["roll_number"])
        cur.execute("SELECT subject, grade FROM grades WHERE student_id = ?", (student.id,))
        student.grades = {r["subject"]: r["grade"] for r in cur.fetchall()}
        return student

    def add_grade(self, student_id: int, subject: str, grade: float):
        if grade < 0 or grade > 100:
            raise ValueError("Grade must be between 0 and 100")
        cur = self.conn.cursor()
        cur.execute("INSERT INTO grades (student_id, subject, grade) VALUES (?, ?, ?)", (student_id, subject.strip(), grade))
        self.conn.commit()

    def list_students(self) -> List[Student]:
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM students ORDER BY name")
        rows = cur.fetchall()
        students = []
        for r in rows:
            s = Student(id=r["id"], name=r["name"], roll_number=r["roll_number"])
            cur.execute("SELECT subject, grade FROM grades WHERE student_id = ?", (s.id,))
            s.grades = {g["subject"]: g["grade"] for g in cur.fetchall()}
            students.append(s)
        return students

    def class_average_all(self) -> Optional[float]:
        cur = self.conn.cursor()
        cur.execute("SELECT grade FROM grades")
        rows = cur.fetchall()
        if not rows:
            return None
        grades = [r["grade"] for r in rows]
        return sum(grades) / len(grades)

    def class_average_subject(self, subject: str) -> Optional[float]:
        cur = self.conn.cursor()
        cur.execute("SELECT grade FROM grades WHERE subject = ?", (subject,))
        rows = cur.fetchall()
        if not rows:
            return None
        grades = [r["grade"] for r in rows]
        return sum(grades) / len(grades)

    def delete_student(self, student_id: int):
        cur = self.conn.cursor()
        cur.execute("DELETE FROM students WHERE id = ?", (student_id,))
        self.conn.commit()
