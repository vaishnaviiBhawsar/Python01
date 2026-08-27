def add_student():
    name = input("Enter Student Name : ")
    rollno = int(input("Enter Roll Number : "))

    marks = []

    for i in range(1, 6):
        while True:
            m = int(input(f"Enter Mark {i} : "))
            if m >= 0 and m <= 100:
                marks.append(m)
                break
            else:
                print("Invalid Marks! Marks should be between 0 and 100.")

    print("Student details added successfully.")
    return name, rollno, marks