from que3 import factor,factorial,perfect,prime,rev

while True:

    print("\n----- NUMBER ANALYSIS SYSTEM -----")
    print("1. Check Perfect Number")
    print("2. Check Prime Number")
    print("3. Find Reverse of a Number")
    print("4. Calculate Factorial")
    print("5. Display Factors of a Number")
    print("6. Exit")

    choice = int(input("Enter your choice: "))
     
    match choice:

        case 1:
            num = int(input("Enter Number: "))
            if perfect.is_perfect(num):
                print(num,"is a perfect Number")
            else:
                print(num, "is Not a Perfect Number")    

        case 2:
            num = int(input("Enter Number: "))
            print(prime.is_prime(num))

        case 3:
            num = int(input("Enter Number: "))
            print("Reverse Number: ",rev.rev_num(num))

        case 4:   
            num = int(input("Enter Number: "))
            print("Factorial :", factorial.factorial(num))

        case 5:
            num = int(input("Enter Number: "))
            print("Factors :",*factor.factors(num))

        case 6:
            print("Exiting program")
            break

        case _:
            print("Invalid choice") 