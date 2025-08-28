class Student:
    def __init__(self, student_id, name, department):
        self.student_id = student_id
        self.name = name
        self.department = department
        self.scores = {}
        self.count = 1 

    def add_score(self, subject, marks):
        self.scores[subject] = marks

    def get_average_score(self):
        if not self.scores:
            return 0
        return sum(self.scores.values()) / len(self.scores)

    def __str__(self):
        return f"{self.name} ({self.student_id}) - Dept: {self.department}, Avg Score: {self.get_average_score()}"


class GraduateStudent(Student):
    def __init__(self, student_id, name, department, thesis_title):
        super().__init__(student_id, name, department)
        self.thesis_title = thesis_title

    def __str__(self):
        return super().__str__() + f", Thesis: {self.thesis_title}"
