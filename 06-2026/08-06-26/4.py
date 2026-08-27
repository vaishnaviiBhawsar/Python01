'''
4.
=========================================
FROZEN SET SUBJECT MANAGEMENT
=========================================

An institute offers fixed subjects:

Python
Java
MySQL
React
Spring Boot

These subjects cannot be modified after creation.

Menu:
1. Display Subjects
2. Search Subject
3. Count Subjects
4. Attempt to Add Subject
5. Exit

Requirements:
- Use Frozen Set.
- Show that modification is not allowed.

'''
subject = frozenset(["Python", "Java", "MySQL", "React", "Spring Boot"])

while True:

    print("\n=========================================")
    print("FROZEN SET SUBJECT MANAGEMENT")
    print("=========================================")

    print("1. Display Subjects")
    print("2. Search Subject")
    print("3. Count Subjects")
    print("4. Attempt to Add Subject")
    print("5. Exit")

    choice = input("Enter your choice: ")

    match choice:

        case '1':
            print("Subjects:")
            for sub in subject:
                print(sub)

        case '2':
            search = input("Enter subject to search: ")

            if search in subject:
                print("Subject found")
            else:
                print("Subject not found")

        case '3':
            print("Count of subjects:", len(subject))

        case '4':
            try:
                subject.add("Django")   # frozenset has no add() method
            except AttributeError:
                print("Modification is not allowed in a Frozen Set!")

        case '5':
            print("Exiting program")
            break

        case _:
            print("Invalid choice")