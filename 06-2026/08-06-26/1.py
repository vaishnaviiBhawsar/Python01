''' 1.
=========================================
STUDENT CLUB MEMBERSHIP SYSTEM
=========================================

A college has two clubs:
1. Coding Club
2. Robotics Club

Store student IDs of both clubs using sets.

Menu:
1. Add Student to Coding Club
2. Add Student to Robotics Club
3. Display Students in Coding Club
4. Display Students in Robotics Club
5. Find Students in Both Clubs
6. Find Students Only in Coding Club
7. Find Students Only in Robotics Club
8. Display All Unique Club Members
9. Display Total Unique Club Members
10. Exit

Requirements:
- Use two sets.
- Apply intersection, difference, and union operations.
'''

coding = set()
robotics = set()

while True:
    print("\n=========================================")
    print("STUDENT CLUB MEMBERSHIP SYSTEM")
    print("=========================================")
    print("1. Add Student to Coding Club")
    print("2. Add Student to Robotics Club")
    print("3. Display Students in Coding Club")
    print("4. Display Students in Robotics Club")
    print("5. Find Students in Both Clubs")
    print("6. Find Students Only in Coding Club")
    print("7. Find Students Only in Robotics Club")
    print("8. Display All Unique Club Members")
    print("9. Display Total Unique Club Members")
    print("10. Exit")


    
    choice = int(input("Enter your choice"))
    match choice:

      case 1:
        sid = int(input("Enter student id"))
        coding.add(sid)
        print("Student added to coding club")

      case 2:
        sid = int(input("Enter student id "))
        robotics.add(sid)
        print("Student added to robotics club")

      case 3:
        print("Students in coding club =", coding)

      case 4:
        print("Students in Robotics club = ",robotics)

      case 5:
        print("Students in both clubs are = ",coding & robotics)

      case 6:
       print("Students only in coding club ", (coding.difference(robotics)))

      case 7:
        print("Students only in robotics club",(robotics.difference(coding)))

      case 8:
        print("All Unique club members ",(coding.union(robotics)))

      case 9:
        all_members = coding.union(robotics)
        print("Total Unique Club Members:", len(all_members))

      case 10:
        print("Exiting program")
        break

      case _:
        print("Invalid choice")