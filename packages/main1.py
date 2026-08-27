from que1 import longest,remove_dupi,second_highest,seniors,vowel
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

    if choice == 1:
        print("Second highest age:",second_highest.find_second_highest_age(ages))

    elif choice == 2:
        print("Senior Employees: ",seniors.count_senior_employees(ages))

    elif choice == 3:
        print("duplicate ages: ",remove_dupi.remove_duplicate_ages(ages))

    elif choice == 4:
        print("Names Starting with a Vowel: ",vowel.count_names_starting_with_vowel(names))

    elif choice == 5:
        print("Longest name:  ",longest.longest_name(names))

    elif choice == 6:
        print("Exit")
    
    else:
        print("Invalid choice")


