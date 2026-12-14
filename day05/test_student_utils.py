from student_utils import Student, person, student, teacher


def test_person_greeting():
    person_instance = person("John Doe")

    assert person_instance.name == "John Doe"
    assert person_instance.greet() == "Hello, my name is John Doe."


def test_teacher_greeting():
    teacher_instance = teacher("Mr. Smith", "Mathematics")

    assert teacher_instance.name == "Mr. Smith"
    assert teacher_instance.subject == "Mathematics"
    assert teacher_instance.greet() == (
        "Hello, I am Mr. Smith, and I teach Mathematics."
    )


def test_student_greeting_and_alias():
    student_instance = Student("Alice", 101)

    assert Student is student
    assert student_instance.name == "Alice"
    assert student_instance.rollno == 101
    assert student_instance.greet() == ("Hello, I am Alice, and my roll number is 101.")


def test_student_string_representations():
    student_instance = student("Alice", 101)

    assert str(student_instance) == "Student Name: Alice, Roll Number: 101"
    assert repr(student_instance) == "student(Alice, 101)"


def test_student_equality_uses_roll_number():
    first = student("Alice", 101)
    same_roll_number = student("A different name", 101)
    different_roll_number = student("Bob", 102)

    assert first == same_roll_number
    assert first != different_roll_number
    assert first != object()


def test_empty_student_marks_have_empty_summary():
    student_instance = student("Alice", 101)

    assert student_instance.marks == []
    assert student_instance.average == 0
    assert student_instance.lowest() is None
    assert student_instance.highest() is None


def test_single_mark_is_lowest_highest_and_average():
    student_instance = student("Alice", 101)
    student_instance.add_marks(88)

    assert student_instance.marks == [88]
    assert student_instance.average == 88
    assert student_instance.lowest() == 88
    assert student_instance.highest() == 88


def test_multiple_marks_produce_correct_summary():
    student_instance = student("Alice", 101)
    for mark in (85, 92, 78):
        student_instance.add_marks(mark)

    assert student_instance.marks == [85, 92, 78]
    assert student_instance.average == 85
    assert student_instance.lowest() == 78
    assert student_instance.highest() == 92
