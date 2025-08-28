from managers.student_manager import StudentManager
from models.student import Student, GraduateStudent
from utils.validations import validate_marks

def main():
    manager = StudentManager()
    student_counter = 1

    while True:
        print("\nWelcome to Student Performance Tracker")
        print("1. Add Student")
        print("2. Remove Student")
        print("3. Add Scores")
        print("4. List All Students")
        print("5. Top Scorer in Subject")
        print("6. Department Average")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            sid = input("Enter student ID: ")
            name = input("Enter name: ")
            dept = input("Enter department: ")
            student = Student(sid, name, dept)
            manager.add_student(student)

        elif choice == "2":
            sid = input("Enter Student ID to remove: ")
            manager.remove_student(sid)
            print("Student removed .")

        elif choice == "3":
            sid = input("Enter Student ID: ")
            subject = input("Enter subject: ")
            marks_str = input("Enter marks: ")
            marks = validate_marks(marks_str)
            if marks is not None:
                for s in manager.students:
                    if s.student_id == sid:
                        s.add_score(subject, marks)
                        print("Score added!")
                        break
                else:
                    print("Student not found.")

        elif choice == "4":
            students = manager.list_students()
            if not students:
                print("No students available.")
            else:
                for s in students:
                    print(s)

        elif choice == "5":
            subject = input("Enter subject: ")
            top = manager.get_top_scorer(subject)
            if top:
                print("Top scorer:", top)
            else:
                print("No scores available for this subject.")

        elif choice == "6":
            dept = input("Enter department: ")
            avg = manager.get_department_average(dept)
            print(f"Department average: {avg:.2f}")

        elif choice == "7":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
