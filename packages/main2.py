from que2 import add_student,grade,highest,lowest,percentage,result,total

name = ""
rollno = 0
marks = []

while True:

    print("\n*** STUDENT RESULT MANAGEMENT ***")
    print("1. Add Student Details")
    print("2. Calculate Total Marks")
    print("3. Calculate Percentage")
    print("4. Find Grade")
    print("5. Display Complete Result")
    print("6. Find Highest Subject Mark")
    print("7. Find Lowest Subject Mark")
    print("8. Exit")

    choice = int(input("\nEnter Choice : "))

    match choice:
                  
        case 1:
            name, rollno, marks = add_student.add_student()
           
            
        case 2:
            if marks:
                print("Total Marks =",total.total_marks(marks))
            else:
                print("Please add student details first.")

        case 3:
            if marks:
                print("Percentage =",percentage.percentage(marks))
            else:
                print("Please add student details first.")

        case 4:
            if marks:
                per = percentage.percentage(marks)
                print("Grade =", grade.grade(per))
            else:
                print("Please add student details first.")

        case 5:
            if marks:
                result.display_result(name, rollno, marks)
            else:
                print("Please add student details first.")

        case 6:
            if marks:
                print("Highest Mark =", highest.highest_mark(marks))
            else:
                print("Please add student details first.")

        case 7:
            if marks:
                print("Lowest Mark =",lowest. lowest_mark(marks))
            else:
                print("Please add student details first.")

        case 8:
            print("Thank You. Program Terminated.")
            break

        case _:
            print("Invalid Choice! Please try again.")