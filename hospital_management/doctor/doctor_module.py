'''2. Doctor Management Package

Create a package named "doctor".

Create module:
doctor_module.py


Implement the following functions:


a) add_doctor()

Take doctor details:

- Doctor ID
- Doctor Name
- Specialization
- Experience
- Consultation Fees


Store doctor information using list and dictionary.


b) display_doctors()

Display all doctor details.


-------------------------------------------------'''

doctors = []
def add_doctor():
    doctor_id = int(input("Enter doctor id: "))
    doctor_name = input("Enter Doctor name: ")
    specialization = input("Enter specialization: ")
    exp = input("Enter experience: ")
    fees = int(input("Enter Consultation Fees: "))

    doctors.append([doctor_id, doctor_name,specialization,exp,fees])

    print("Doctors details added succesfully")

def display_doctors():

    if not doctors:
       print("No Doctors records found.")  
       return
    
    for d in doctors:
           print("Doctor ID:",d[0])
           print("DOCTOR Name:",d[1]) 
           print("Doctor specialization:",d[2])
           print("Experience:",d[3])
           print("Consultation Fees:",d[4])
           print("--------------------------")

