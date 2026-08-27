from mypackage2 import vowel

ages = list(map(int, input("Enter employee ages: ").split()))
names = input("Enter employee names: ")

while True:
    print("\n========== EMPLOYEE DATA PROCESSING SYSTEM ==========")
    print("1. Find Second Highest Employee Age")
    print("2. Count Senior Employees")
    print("3. Remove Duplicate Ages")
    print("4. Count Names Starting with a Vowel")
    print("5. Find Longest Employee Name")
    print("6. Exit")
    print("====================================================")

    choice = int(input("Enter your choice: "))

    match choice:

        case 1:
            print("Second highest age:", second_highest(ages))

        case 2:
            print("Senior Employees: ",senior_employees(ages))

        case 3:
            print("duplicate ages: ",remove_duplicate_ages(ages))

        case 4:
            print("Names Starting with a Vowel: ",count_names_starting_with_vowel(names))

        case 5:
            print("Longest name:  ",longest_name(names))

        case  6:
            print("Exit")
     
        case _:
            print("Invalid choice")