class person:
    def __init__ (self, name):
        self.name = name

    def greet(self):
        return f"Hello, my name is {self.name}."

class teacher(person):
    def __init__ (self, name, subject):
        super().__init__(name)
        self.subject = subject

    def greet(self):
        return f"Hello, I am {self.name}, and I teach {self.subject}."

class student(person):
    def __init__ (self, name, rollno):
        super().__init__(name)
        self.rollno = rollno
        self.marks = []

    def greet(self):
        return f"Hello, I am {self.name}, and my roll number is {self.rollno}."

    def __str__(self):
        return f"Student Name: {self.name}, Roll Number: {self.rollno}"

    def __repr__(self):
        return f"student({self.name}, {self.rollno})"

    def __eq__(self, other):
        if isinstance(other, student):
            return self.rollno == other.rollno
        return False

    def add_marks(self, mark):
        self.marks.append(mark)

    @property
    def average(self) -> float:
        if len(self.marks) == 0:
            return 0
        return sum(self.marks) / len(self.marks)

    def lowest(self):
        if len(self.marks) == 0:
            return None
        return min(self.marks)

    def highest(self):
        if len(self.marks) == 0:
            return None
        return max(self.marks)


Student = student


if __name__ == "__main__":
    student1 = student("Alice", 101)
    student2 = student("Bob", 101)
    student3 = student("Charlie", 103)

    student1.add_marks(85)
    student1.add_marks(92)
    student1.add_marks(78)

    student2.add_marks(90)
    student2.add_marks(88)
    student2.add_marks(95)

    student3.add_marks(80)
    student3.add_marks(70)
    student3.add_marks(75)

    students = [student1, student2, student3]

    for student in students:
        print(student)
        print(repr(student))
        print(f"Average: {student.average}")
        print(f"Lowest: {student.lowest()}")
        print(f"Highest: {student.highest()}\n")

    teacher1 = teacher("Mr. Smith", "Mathematics")
    person1 = person("John Doe")

    print(teacher1.greet())
    print(person1.greet())
    print(student1.greet())
