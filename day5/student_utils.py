"""Provide simple person, teacher, and student classes."""


class person:
    def __init__(self, name: str) -> None:
        """Initialize a person.

        Args:
            name: The person's name.
        """
        self.name = name

    def greet(self) -> str:
        """Return a greeting for the person.

        Returns:
            A greeting containing the person's name.
        """
        return f"Hello, my name is {self.name}."


class teacher(person):
    def __init__(self, name: str, subject: str) -> None:
        """Initialize a teacher.

        Args:
            name: The teacher's name.
            subject: The subject the teacher teaches.
        """
        super().__init__(name)
        self.subject = subject

    def greet(self) -> str:
        """Return a greeting describing the teacher's subject.

        Returns:
            A greeting containing the teacher's name and subject.
        """
        return f"Hello, I am {self.name}, and I teach {self.subject}."


class student(person):
    def __init__(self, name: str, rollno: int) -> None:
        """Initialize a student.

        Args:
            name: The student's name.
            rollno: The student's roll number.
        """
        super().__init__(name)
        self.rollno = rollno
        self.marks: list[int] = []

    def greet(self) -> str:
        """Return a greeting containing the student's roll number.

        Returns:
            A greeting containing the student's name and roll number.
        """
        return f"Hello, I am {self.name}, and my roll number is {self.rollno}."

    def __str__(self) -> str:
        """Return a readable description of the student.

        Returns:
            The student's name and roll number.
        """
        return f"Student Name: {self.name}, Roll Number: {self.rollno}"

    def __repr__(self) -> str:
        """Return a developer-oriented representation of the student.

        Returns:
            A representation containing the student's name and roll number.
        """
        return f"student({self.name}, {self.rollno})"

    def __eq__(self, other: object) -> bool:
        """Compare students by roll number.

        Args:
            other: The object to compare with this student.

        Returns:
            Whether the other object is a student with the same roll number.
        """
        if isinstance(other, student):
            return self.rollno == other.rollno
        return False

    def add_marks(self, mark: int) -> None:
        """Add a mark to the student's records.

        Args:
            mark: The mark to add.
        """
        self.marks.append(mark)

    @property
    def average(self) -> float:
        """Return the average of the student's marks.

        Returns:
            The average mark, or zero when no marks have been added.
        """
        if len(self.marks) == 0:
            return 0
        return sum(self.marks) / len(self.marks)

    def lowest(self) -> int | None:
        """Return the student's lowest mark.

        Returns:
            The lowest mark, or None when no marks have been added.
        """
        if len(self.marks) == 0:
            return None
        return min(self.marks)

    def highest(self) -> int | None:
        """Return the student's highest mark.

        Returns:
            The highest mark, or None when no marks have been added.
        """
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

    for student_record in students:
        print(student_record)
        print(repr(student_record))
        print(f"Average: {student_record.average}")
        print(f"Lowest: {student_record.lowest()}")
        print(f"Highest: {student_record.highest()}\n")

    teacher1 = teacher("Mr. Smith", "Mathematics")
    person1 = person("John Doe")

    print(teacher1.greet())
    print(person1.greet())
    print(student1.greet())
