'''ASSIGNMENT 4: Banking Loan Management System (Multilevel Inheritance)
Scenario
A bank wants software for loan management.
Class Hierarchy
Person
     ↓
Customer
     ↓
LoanAccount

Person
Name
Age
Mobile Number

Customer
Customer ID
Account Number

LoanAccount
Loan Amount
Interest Rate
Loan Tenure

Functional Requirements
Add Customer Loan Details
Display Loan Details
Exit

Sample Input
Customer Name : Ajay Singh
Age : 36
Mobile : 9999999999

Customer ID : C101
Account Number : 100245785

Loan Amount : 500000
Interest Rate : 8.5
Loan Tenure : 5
Sample Output
----------- Loan Details -----------

Customer Name : Ajay Singh
Customer ID : C101
Account Number : 100245785

Loan Amount : ₹500000
Interest Rate : 8.5%
Loan Tenure : 5 Years
'''

class Person:
    def __init__(self,name,age,number):
        self.name = name
        self.age = age
        self.number = number


class Customer(Person):
    def __init__(self,name,age,number,
                customer_id,account_number):
        super().__init__(name,age,number)
        self.customer_id = customer_id
        self.account_number = account_number


class LoanAccount(Customer):
    def __init__(self,name,age,number,
                customer_id,account_number,
                amount,rate,tenure):
        super().__init__(name,age,number,
                        customer_id,account_number)
        self.amount = amount
        self.rate = rate
        self.tenure = tenure

loan = []

def person ():
    name = input("Enter name")
    age = int(input("Enter age: "))
    number = int(input("Enter number: "))

    return name,age,number

def customer():
    name,age,number = person()

    customer_id =input("Enter customer id: ")
    account_number = input("Enter account number: ")

    return name,age,number,customer_id,account_number

def add_loan():

    name,age,number,customer_id ,account_number = customer()

    amount = int(input("Enter amount: "))
    rate = float(input("Enter interst rate: "))
    tenure = int(input("Enter loan tenure: "))

    l = LoanAccount(
        name,
        age,
        number,
        customer_id,
        account_number,
        amount,
        rate,
        tenure
    )

    loan.append(l)
    print("Loan added successfully")

def display():
    if len(loan) == 0:
        print("No loan details found")
        return

    for l in loan:

        print("\n----------- Loan Details -----------")

        print("Customer Name :",l.name)
        print("Customer ID : ", l.customer_id)
        print("Account Number : ", l.account_number)

        print("\nLoan Amount : ₹",l.amount)
        print("Interest Rate : ",l.rate)
        print("Loan Tenure : ", l.tenure)

def main():
    while True:
        print("\n1. Add Customer Loan Details")
        print("2.Display Loan Details")
        print("3.Exit")

        choice = int(input("Enter choice: "))

        if choice == 1:
            add_loan()

        elif choice == 2:
            display()

        elif choice == 3:
            print("Exit")
            break

        else:
            print("invalid choice")

main()




