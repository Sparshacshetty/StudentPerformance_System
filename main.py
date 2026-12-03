from student_app.manager import StudentManager
from student_app.report import generate_report

manager = StudentManager()


def main():

    while True:

        print("\nSTUDENT PERFORMANCE MANAGEMENT SYSTEM")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Calculate Performance")
        print("4. Search Student")
        print("5. Generate Report")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            roll = input("Enter Roll Number: ")
            name = input("Enter Student Name: ")

            marks = []

            for i in range(1, 6):
                mark = int(input(f"Enter Subject {i} marks: "))
                marks.append(mark)

            manager.add_student(roll, name, marks)

        elif choice == "2":

            manager.display_students()

        elif choice == "3":

            manager.display_students()

        elif choice == "4":

            roll = input("Enter Roll Number to search: ")
            manager.search_student(roll)

        elif choice == "5":

            generate_report(manager.students)

        elif choice == "6":

            print("Application closed.")
            break

        else:

            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()