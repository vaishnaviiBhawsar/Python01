'''ASSIGNMENT 1: Hospital Management System (Single Inheritance)
Scenario
A software company has been hired to develop a Hospital Management System. Every person associated with the hospital has some common details, but each category has its own unique information.
Create a base class Person containing:
Person ID
Name
Age
Mobile Number
Create the following derived classes:
Doctor
Specialization
Experience (Years)
Consultation Fee
Nurse
Department
Shift (Day/Night)
Salary
Patient
Disease
Ward Number
Bill Amount
Functional Requirements
Create a menu-driven application.
========== Hospital Management ==========
1. Add Doctor
2. Add Nurse
3. Add Patient
4. Display Doctor Details
5. Display Nurse Details
6. Display Patient Details
7. Exit

Sample Input
Enter Choice : 1

Enter Doctor ID : 101
Enter Name : Rahul Sharma
Enter Age : 45
Enter Mobile : 9876543210
Enter Specialization : Cardiologist
Enter Experience : 18
Enter Consultation Fee : 1500
Sample Output
Doctor Added Successfully

----------- Doctor Details -----------

Doctor ID          : 101
Name               : Rahul Sharma
Age                : 45
Mobile             : 9876543210
Specialization     : Cardiologist
Experience         : 18 Years
Consultation Fee   : ₹1500'''

doctors = []
nurses = []
patients = []

class Person:
    def __init__(self,id,name,age,mobile):
        self.id =  id
        self.name = name
        self.age = age
        self.mobile = mobile

class Doctor(Person):
    def __init__(self,id,name,age,mobile,exp,specialization,fee):
        super().__init__(id,name,age,mobile)
        self.exp = exp
        self.specialization = specialization
        self.fee = fee
        print("Doctor Details added successfully")

class Nurse(Person):
     def __init__(self,id,name,age,mobile,department,shift,salary):
         super().__init__(id,name,age,mobile)
         self.department = department
         self.shift = shift
         self.salary = salary
         print("Nurse Details added successfully")

class Patient(Person):
     def __init__(self,id,name,age,mobile,disease,ward_no,bill):
         super().__init__(id,name,age,mobile)
         self.disease = disease
         self.ward_no = ward_no
         self.bill = bill
         print("Patient Details added successfully")


def person():
    id = input("Enter id: ")
    name= input("Enter name: ")
    age = int(input("Enter age: "))
    mobile = int(input("Enter mobile number: "))

    return id,name,age,mobile


def doctor():     
    id,name,age,mobile = person()

    specialization = input("Enter Specialization")
    exp = int(input("Enter experince in years: "))
    fee = int(input("Enter consultation fee"))

    d = Doctor(id,name,age,mobile,exp,specialization,fee)

    doctors.append(d)

def display_doctor():

    if len(doctors) == 0:
        print("No Doctor Record Found")
        return
    for d in doctors:
        print("\n----------- Doctor Details -----------")
        print("Doctor ID         :", d.id)
        print("Name              :", d.name)
        print("Age               :", d.age)
        print("Mobile            :", d.mobile)
        print("Specialization    :", d.specialization)
        print("Experience        :", d.exp, "Years")
        print("Consultation Fee  : ₹", d.fee)


def nurse():
    
    id,name,age,mobile = person()

    department = input("Enter department")
    shift = input("Enter shift time (day/night): ")
    salary = int(input("enter salary"))

    n = Nurse(id,name,age,mobile, department,shift,salary)  
    nurses.append(n)

def display_nurses():

    if len(nurses) == 0:
        print("No Nurse record found")
        return
    for n in nurses:
         print("\n----------- Nurse Details -----------")
         print("Nurse ID         :", n.id)
         print("Name              :", n.name)
         print("Age               :", n.age)
         print("Mobile            :", n.mobile)
         print("Department        :", n.department)
         print("Shift             :", n.shift)
         print("Salary            :", n.salary)


def patient():

    id,name,age,mobile = person()

    disease = input("Enter patient disease: ")
    ward_no = int(input("Enter ward number: "))
    bill = int(input("Enter bill: "))

    p = Patient(id,name,age,mobile,disease,ward_no,bill)
    patients.append(p)

def dispaly_patients():
    if len(patients) == 0:
        print("No Patient record found")
        return 
    
    for p in patients:
         print("\n----------- Patient Details -----------")
         print("Patient ID         :", p.id)
         print("Name              :", p.name)
         print("Age               :", p.age)
         print("Mobile            :", p.mobile)
         print("Disease          :", p.disease)
         print("Ward Number      :", p.ward_no)
         print("Bill Amount      : ₹", p.bill)

def main():
    while True:
        
       print("========== Hospital Management ==========")
       print("1. Add Doctor") 
       print("2. Add Nurse")
       print("3. Add Patient")
       print("4. Display Doctor Details")
       print("5. Display Nurse Details")
       print("6. Display Patient Details")
       print("7. Exit")

       choice = int(input("Enter your choice: "))

       if choice == 1:
           doctor()
        
       elif choice == 2:
           nurse()

       elif choice == 3:
           patient()
             
       elif choice == 4:
           display_doctor()

       elif choice == 5:
           display_nurses()

       elif choice == 6:
           dispaly_patients()
        
       elif choice == 7:
           print("Exit")
           break

       else:
           print("Invalid choice")
           
main()


