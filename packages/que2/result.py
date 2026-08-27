def display_result(name, rollno, marks): 
    total = total(marks)
    per = per(marks)
    grd = grd(per)
    high = high(marks)
    low = low(marks)

    print("\n----------- RESULT CARD -----------")
    print("Name        :", name)
    print("Roll Number :", rollno)

    print("\nMarks")
    for i, m in enumerate(marks, 1):
        print(f"Subject {i} : {m}")

    print("\nTotal Marks :", total)
    print("Percentage  :", per)
    print("Grade       :", grd)
    print("Highest Mark:", high)
    print("Lowest Mark :", low)