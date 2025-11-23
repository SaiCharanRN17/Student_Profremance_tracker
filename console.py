import sys
from db import init_db
from models import StudentTracker

def prompt(msg):
    return input(msg).strip()

def main():
    init_db()
    tracker = StudentTracker()
    print("Student Performance Tracker (Console)")
    while True:
        print("\n1. Add Student\n2. Add Grade\n3. View Student\n4. List Students\n5. Class Averages\n6. Delete Student\n0. Exit")
        choice = prompt("Choose: ")

        if choice == "1":
            name = prompt("Name: ")
            roll = prompt("Roll Number: ")
            try:
                tracker.add_student(name, roll)
                print("Student added.")
            except Exception as e:
                print("Error:", e)

        elif choice == "2":
            roll = prompt("Roll Number: ")
            s = tracker.get_student(roll_number=roll)
            if not s:
                print("Not found.")
                continue
            subject = prompt("Subject: ")
            grade = float(prompt("Grade (0–100): "))
            tracker.add_grade(s.id, subject, grade)
            print("Grade added.")

        elif choice == "3":
            roll = prompt("Roll Number: ")
            s = tracker.get_student(roll_number=roll)
            if not s:
                print("Not found.")
                continue
            print(f"\nName: {s.name} ({s.roll_number})")
            for subj, g in s.grades.items():
                print(f"{subj}: {g}")
            if s.average():
                print(f"Average: {s.average():.2f}")

        elif choice == "4":
            for s in tracker.list_students():
                avg = s.average()
                print(f"{s.name} ({s.roll_number}) - Avg: {avg:.2f}" if avg else f"{s.name} ({s.roll_number})")

        elif choice == "5":
            overall = tracker.class_average_all()
            print(f"Overall Average: {overall:.2f}" if overall else "No data.")

        elif choice == "6":
            roll = prompt("Roll Number: ")
            s = tracker.get_student(roll_number=roll)
            if not s:
                print("Not found.")
                continue
            tracker.delete_student(s.id)
            print("Deleted.")

        elif choice == "0":
            print("Goodbye,Have a Nice Day....!")
            sys.exit(0)
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
