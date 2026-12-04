# Mary Grado
# IV-BASIT C
# P8 - Inheritance and Polymorphism
# December 4, 2026


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"Person: Hi, I'm {self.name} and I'm {self.age} years old."


class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def introduce(self):
        return f"Student: Hi, I'm {self.name}, I'm {self.age}, and I study {self.course}."


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        return f"Teacher: Hi, I'm {self.name}, I'm {self.age}, and I teach {self.subject}."


def main():
    print("Inheritance and Polymorphism | Mary Grado | IV-BASIT C")
    people = [
        Person("Alex Sample", 26),
        Student("Ana Sample", 21, "Information Technology"),
        Teacher("Rene Sample", 35, "Python Programming"),
    ]

    for person in people:
        print(person.introduce())


if __name__ == "__main__":
    main()


# Person defines the name and age shared by the three types of objects.
# Student and Teacher inherit from Person and use super() to initialize those shared fields.
# Each child also adds its own field and overrides introduce() with a role-specific message.
# The same introduce() call in the loop produces different messages based on the object's class.
