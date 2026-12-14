from student import Student


class Classroom:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def __len__(self):
        return len(self.students)

    def __iter__(self):
        return iter(self.students)


classroom = Classroom()

classroom.add_student(Student("Alice", 101))
classroom.add_student(Student("Bob", 102))

print(len(classroom))
for s in classroom:
    print(s)
