import csv
from pathlib import Path

from student_app.marks import calculate_total, calculate_percentage
from student_app.grade import assign_grade


def generate_report(students):

    report_dir = Path(__file__).resolve().parent.parent / "reports"
    report_dir.mkdir(exist_ok=True)

    report_file = report_dir / "performance_report.csv"

    fields = [
        "Roll Number", "Name", "Total",
        "Percentage", "Grade"
    ]

    with open(report_file, "w", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for student in students:

            total = calculate_total(student.marks)
            percentage = calculate_percentage(student.marks)

            writer.writerow({
                "Roll Number": student.roll_no,
                "Name": student.name,
                "Total": total,
                "Percentage": percentage,
                "Grade": assign_grade(percentage)
            })

    print("Report generated:", report_file)