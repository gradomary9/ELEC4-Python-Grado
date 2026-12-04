# ELEC 4 - Python Programming

**Name** Mary Grado  
**Section** IV-BASIT C

## Set 1

| Activity | Description |
| --- | --- |
| [P1 - Student Grade Calculator](set1/p1/) | Validates grades and reports the average, highest and lowest scores, and pass/fail status. |
| [P2 - Custom Module: student_utils](set1/p2/) | Imports reusable grade functions and adds the report date and time. |
| [P3 - Student Record Manager](set1/p3/) | Adds, removes, searches, and displays student names with case-insensitive duplicate checks. |
| [P4 - Safe Menu Program](set1/p4/) | Handles invalid numbers, division by zero, missing files, and invalid menu choices. |

### P1 - Student Grade Calculator

From the repository root, run:

```powershell
python set1/p1/p1_grade_calculator.py
```

![Mary Grado's P1 run showing the average, highest grade, lowest grade, and pass result](set1/p1/screenshots/p1-results.png)

### P2 - Custom Module: student_utils

From the repository root, run:

```powershell
python set1/p2/p2_main.py
```

Enter comma-separated grades such as `80, 90, 100`.

![Mary Grado's P2 report showing the date, time, and grade results](set1/p2/screenshots/p2-results.png)

### P3 - Student Record Manager

From the repository root, run:

```powershell
python set1/p3/p3_record_manager.py
```

![P3 adding students and blocking a duplicate](set1/p3/screenshots/p3-add-duplicate.png)

![P3 displaying an alphabetical list and removing a student](set1/p3/screenshots/p3-display-remove.png)

![P3 finding a student with a partial-name search](set1/p3/screenshots/p3-search.png)

### P4 - Safe Menu Program

From the repository root, run:

```powershell
python set1/p4/p4_exceptions.py
```

![P4 handling invalid numbers and division by zero](set1/p4/screenshots/p4-invalid-number-division-by-zero.png)

![P4 handling a missing file and invalid menu choice](set1/p4/screenshots/p4-missing-file-invalid-menu.png)

## Set 2

| Activity | Description |
| --- | --- |
| [P5 - Student Information File System](set2/p5/) | Adds, lists, searches, and updates records stored in a text file. |
| [P6 - Recursion Toolkit](set2/p6/) | Demonstrates recursive factorial, Fibonacci, summation, and list search. |
| [P7 - Student Management System with Classes](set2/p7/) | Models students, a subject, and a section with validated private grades. |
| [P8 - Inheritance and Polymorphism](set2/p8/) | Uses a shared parent and calls overridden introduction methods on a mixed list. |

### P5 - Student Information File System

From the repository root, run:

```powershell
python set2/p5/p5_file_system.py
```

The program stores one sample record per line in [students.txt](set2/p5/students.txt).

![P5 saving student records to students.txt](set2/p5/screenshots/p5-records-saved.png)

![P5 loading the five records after restarting the program](set2/p5/screenshots/p5-reopened-records.png)

![P5 finding a student by ID and saving an updated average](set2/p5/screenshots/p5-search-update.png)

### P6 - Recursion Toolkit

From the repository root, run:

```powershell
python set2/p6/p6_recursion.py
```

Fibonacci indexing starts at F(0). The program displays F(n) and the first n terms beginning at F(0).

![P6 terminal run showing factorial, Fibonacci, sum, and search](set2/p6/screenshots/p6-recursion-results.png)

### P7 - Student Management System with Classes

From the repository root, run:

```powershell
python set2/p7/p7_classes.py
```

The demo lists three students, updates one student, and shows how the grade setter rejects an invalid value.

![P7 displaying the students before and after the update and rejecting an invalid grade](set2/p7/screenshots/p7-student-management.png)

### P8 - Inheritance and Polymorphism

From the repository root, run:

```powershell
python set2/p8/p8_inheritance.py
```

Student and Teacher inherit from Person. A single loop calls the appropriate introduce() method for each object.

![P8 terminal output showing the person, student, and teacher introductions](set2/p8/screenshots/p8-inheritance-results.png)
