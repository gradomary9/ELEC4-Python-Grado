# Mary Grado
# IV-BASIT C
# P7 - Student Management System with Classes
# December 4, 2026


class Student:
    def __init__(self, student_id, full_name, grade):
        self.student_id = student_id
        self.full_name = full_name
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, grade):
        # Keep the grade private and validate every change through this method.
        if isinstance(grade, bool) or not isinstance(grade, (int, float)) or not 0 <= grade <= 100:
            raise ValueError("Grade must be a number from 0 to 100.")
        self.__grade = grade

    def update_info(self, full_name, grade):
        full_name = full_name.strip()
        if not full_name:
            raise ValueError("Full name is required.")

        self.set_grade(grade)
        self.full_name = full_name

    def display_info(self):
        print(f"{self.student_id} | {self.full_name} | Grade: {self.get_grade():.2f}")


class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title

    def display_info(self):
        print(f"Subject: {self.code} - {self.title}")


class Section:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print(f"Section: {self.name}")
        self.subject.display_info()
        # Each item in the section is a Student object with its own display method.
        for student in self.students:
            student.display_info()


def main():
    print("Student Management System | Mary Grado | IV-BASIT C")
    python_subject = Subject("ELEC 4", "Python Programming")
    section = Section("IV-BASIT C", python_subject)

    ana = Student("P7001", "Ana Sample", 90)
    ben = Student("P7002", "Ben Sample", 88)
    cara = Student("P7003", "Cara Sample", 91)

    for student in (ana, ben, cara):
        section.add_student(student)

    print("\nBefore update")
    section.display_students()

    ben.update_info("Benjamin Sample", 94)
    try:
        ben.set_grade(110)
    except ValueError as error:
        print(f"\nInvalid grade rejected: {error}")

    print("\nAfter update")
    section.display_students()


if __name__ == "__main__":
    main()
