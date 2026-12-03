import csv
from pathlib import Path

from student_app.student import Student
from student_app.marks import calculate_total, calculate_percentage
from student_app.grade import assign_grade

# Improved student search functionality
class StudentManager:

    def __init__(self):
        self.data_dir = Path(__file__).resolve().parent.parent / "data"
        self.data_dir.mkdir(exist_ok=True)

        self.file_path = self.data_dir / "students.csv"
        self.students = []

        self.load_students()

    def load_students(self):

        if not self.file_path.exists():
            return

        with open(self.file_path, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                marks = [
                    int(row[f"subject{i}"])
                    for i in range(1, 6)
                ]

                self.students.append(
                    Student(row["roll_no"], row["name"], marks)
                )

    def save_students(self):

        with open(self.file_path, "w", newline="") as file:

            fields = [
                "roll_no", "name",
                "subject1", "subject2", "subject3",
                "subject4", "subject5"
            ]

            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()

            for student in self.students:

                row = {
                    "roll_no": student.roll_no,
                    "name": student.name
                }

                for i, mark in enumerate(student.marks, start=1):
                    row[f"subject{i}"] = mark

                writer.writerow(row)

    def add_student(self, roll_no, name, marks):

        if any(s.roll_no == roll_no for s in self.students):
            print("Roll number already exists.")
            return

        if len(marks) != 5 or any(m < 0 or m > 100 for m in marks):
            print("Enter five valid marks between 0 and 100.")
            return

        student = Student(roll_no, name, marks)

        self.students.append(student)
        self.save_students()

        print("Student added successfully.")

    def display_students(self):

        if not self.students:
            print("No student records found.")
            return

        for student in self.students:
            student.display()
            print("Total:", calculate_total(student.marks))
            print("Percentage:", calculate_percentage(student.marks))
            print("Grade:", assign_grade(
                calculate_percentage(student.marks)
            ))
            print("-" * 35)

    def search_student(self, roll_no):

        for student in self.students:

            if student.roll_no == roll_no:
                student.display()
                return student

        print("Student not found.")
        return None