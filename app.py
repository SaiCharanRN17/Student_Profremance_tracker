from Flask import Flask, render_template, request, redirect, url_for, flash
from db import init_db
from models import StudentTracker

app = Flask(__name__)
app.secret_key = "dev-secret"
init_db()
tracker = StudentTracker()

@app.route("/")
def index():
    students = tracker.list_students()
    return render_template("index.html", students=students)

@app.route("/student/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form.get("name", "")
        roll = request.form.get("roll_number", "")
        try:
            tracker.add_student(name, roll)
            flash("Student added.")
            return redirect(url_for("index"))
        except Exception as e:
            flash(str(e))
    return render_template("add_student.html")

@app.route("/student/<int:id>")
def view_student(id):
    s = tracker.get_student(student_id=id)
    if not s:
        flash("Student not found.")
        return redirect(url_for("index"))
    return render_template("view_student.html", student=s)

@app.route("/student/<int:id>/add_grade", methods=["GET", "POST"])
def add_grade(id):
    s = tracker.get_student(student_id=id)
    if not s:
        flash("Student not found.")
        return redirect(url_for("index"))
    if request.method == "POST":
        subj = request.form.get("subject", "")
        grade = float(request.form.get("grade", 0))
        try:
            tracker.add_grade(s.id, subj, grade)
            flash("Grade added.")
            return redirect(url_for("view_student", id=s.id))
        except Exception as e:
            flash(str(e))
    return render_template("add_grade.html", student=s)

@app.route("/averages")
def averages():
    students = tracker.list_students()
    overall = tracker.class_average_all()
    subjects = {}
    for s in students:
        for subj, g in s.grades.items():
            subjects.setdefault(subj, []).append(g)
    subject_avgs = {k: sum(v)/len(v) for k, v in subjects.items()}
    return render_template("averages.html", overall=overall, subject_avgs=subject_avgs)

if __name__ == "__main__":
    app.run(debug=True)
