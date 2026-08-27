'''
2.
=========================================
ONLINE COURSE ENROLLMENT SYSTEM
=========================================

An institute offers:
1. Python Course
2. Java Course

Store enrolled student email IDs using sets.

Menu:
1. Enroll Student in Python
2. Enroll Student in Java
3. Display Python Students
4. Display Java Students
5. Find Students Enrolled in Both Courses
6. Find Students Enrolled Only in Python
7. Find Students Enrolled Only in Java
8. Check Enrollment in Python Course
9. Display Total Unique Students
10. Exit

Requirements:
- Use two sets.
- Use membership operator (in).
- Use union, intersection and difference operations.
'''

python_students = set()
java_students = set()

while True:

    print("\n=========================================")
    print("ONLINE COURSE ENROLLMENT SYSTEM")
    print("=========================================")
    print("1. Enroll Student in Python")
    print("2. Enroll Student in Java")
    print("3. Display Python Students")
    print("4. Display Java Students")
    print("5. Find Students Enrolled in Both Courses")
    print("6. Find Students Enrolled Only in Python")
    print("7. Find Students Enrolled Only in Java")
    print("8. Check Enrollment in Python Course")
    print("9. Display Total Unique Students")
    print("10. Exit")

    choice = int(input("Enter your choice: "))

    match choice:

        case 1:
            email = input("Enter your email: ")
            python_students.add(email)
            print("Student enrolled in Python course")

        case 2:
            email = input("Enter your email: ")
            java_students.add(email)
            print("Student enrolled in Java course")

        case 3:
            print("Python Students =", python_students)

        case 4:
            print("Java Students =", java_students)

        case 5:
            print("Students enrolled in both courses =",
                  python_students.intersection(java_students))

        case 6:
            print("Students enrolled only in Python =",
                  python_students.difference(java_students))

        case 7:
            print("Students enrolled only in Java =",
                  java_students.difference(python_students))

        case 8:
            email = input("Enter email to check: ")

            if email in python_students:
                print("Student is enrolled in Python Course")
            else:
                print("Student is not enrolled in Python Course")

        case 9:
            total_unique = python_students.union(java_students)
            print("Total Unique Students =", len(total_unique))

        case 10:
            print("Exiting Program")
            break

        case _:
            print("Invalid choice")