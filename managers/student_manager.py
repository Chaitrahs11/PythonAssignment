from models.student import Student, GraduateStudent

class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        for s in self.students:
            if s.student_id == student.student_id and s.name.lower() == student.name.lower():
                s.count += 1
                print(f"Student already exists. Count = {s.count}")
                return
        self.students.append(student)
        print("Student added successfully!")

    def remove_student(self, student_id):
        self.students = [s for s in self.students if s.student_id != student_id]

    def find_student_by_name(self, name):
        return [s for s in self.students if s.name.lower() == name.lower()]

    def list_students(self):
        return self.students

    def get_top_scorer(self, subject):
        top_student = None
        top_score = -1
        for s in self.students:
            if subject in s.scores and s.scores[subject] > top_score:
                top_student = s
                top_score = s.scores[subject]
        return top_student

    def get_department_average(self, department):
        dept_students = [s for s in self.students if s.department.lower() == department.lower()]
        if not dept_students:
            return 0
        return sum(s.get_average_score() for s in dept_students) / len(dept_students)
