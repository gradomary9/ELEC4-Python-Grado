# Mary Grado
# IV-BASIT C
# P5 - Student Information File System
# December 4, 2026

import csv
from pathlib import Path
from tempfile import TemporaryDirectory

STUDENTS_FILE = Path(__file__).with_name("students.txt")


def load_students():
    try:
        with open(STUDENTS_FILE, "r", encoding="utf-8", newline="") as file:
            students = []
            for line_number, row in enumerate(csv.reader(file, strict=True), start=1):
                if len(row) != 4:
                    raise ValueError(f"Invalid student record on line {line_number}.")
                students.append(row)
            return students
    except FileNotFoundError:
        return []


def ask_text(label, current=""):
    prompt = f"{label} [{current}]: " if current else f"{label}: "
    while True:
        value = input(prompt).strip()
        if value or current:
            return value or current
        print(f"{label} is required.")


def ask_average(current=""):
    while True:
        value = ask_text("General average", current)
        try:
            average = float(value)
        except ValueError:
            print("Enter a number from 0 to 100.")
            continue

        if 0 <= average <= 100:
            return str(average)
        print("Enter a number from 0 to 100.")


def find_student(students, student_id):
    for index, student in enumerate(students):
        if student[0].casefold() == student_id.casefold():
            return index
    return None


def print_student(student):
    student_id, full_name, course_section, average = student
    print(f"{student_id} | {full_name} | {course_section} | Average: {average}")


def add_student(students):
    student_id = ask_text("Student ID")
    if find_student(students, student_id) is not None:
        print(f"Student ID already exists: {student_id}")
        return

    student = [
        student_id,
        ask_text("Full name"),
        ask_text("Course/section"),
        ask_average(),
    ]
    # Append one CSV record per line. Quoting keeps commas in names intact.
    with open(STUDENTS_FILE, "a", encoding="utf-8", newline="") as file:
        csv.writer(file, lineterminator="\n").writerow(student)
    students.append(student)
    print(f"Saved: {student_id} to {STUDENTS_FILE.name}")


def display_students(students):
    if not students:
        print("No student records yet.")
        return

    print("Student records")
    for student in students:
        print_student(student)
    print(f"Total students: {len(students)}")


def search_student(students):
    student_id = ask_text("Student ID to search")
    index = find_student(students, student_id)
    if index is None:
        print(f"Student ID not found: {student_id}")
        return

    print("Student found")
    print_student(students[index])


def save_students(students):
    # Replace the old file only after the complete update has been written.
    with TemporaryDirectory(dir=STUDENTS_FILE.parent) as temporary_directory:
        temporary_file = Path(temporary_directory) / STUDENTS_FILE.name
        with open(temporary_file, "w", encoding="utf-8", newline="") as file:
            csv.writer(file, lineterminator="\n").writerows(students)
        temporary_file.replace(STUDENTS_FILE)


def update_student(students):
    student_id = ask_text("Student ID to update")
    index = find_student(students, student_id)
    if index is None:
        print(f"Student ID not found: {student_id}")
        return

    student_id, full_name, course_section, average = students[index]
    print("Press Enter to keep a current value.")
    updated_student = [
        student_id,
        ask_text("Full name", full_name),
        ask_text("Course/section", course_section),
        ask_average(average),
    ]
    updated_students = students.copy()
    updated_students[index] = updated_student
    save_students(updated_students)
    students[index] = updated_student
    print(f"Updated and saved: {student_id}")
    print_student(updated_student)


def main():
    try:
        students = load_students()
    except (OSError, ValueError, csv.Error) as error:
        print(f"Could not load {STUDENTS_FILE.name}: {error}")
        return

    print(f"Loaded {len(students)} student record(s) from {STUDENTS_FILE.name}.")
    while True:
        print("\nStudent Information File System | Mary Grado | IV-BASIT C")
        print("1. Add | 2. Display all | 3. Search by ID | 4. Update | 5. Exit")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                add_student(students)
            elif choice == "2":
                display_students(students)
            elif choice == "3":
                search_student(students)
            elif choice == "4":
                update_student(students)
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("Choose a number from 1 to 5.")
        except OSError as error:
            print(f"Could not save {STUDENTS_FILE.name}: {error}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
