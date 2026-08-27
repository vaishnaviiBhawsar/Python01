'''a) add_patient()

Take patient details from user:

- Patient ID
- Patient Name
- Age
- Gender
- Disease
- Mobile Number


Store patient information using list and dictionary.


b) display_patients()

Display all registered patients.


c) search_patient()

Search patient details using Patient ID.


--------------------------------------------------'''
patient = []

def add_patient():
    patient_id = int(input("Enter patient id: "))
    patient_name = input("Enter patient name: ")
    age = int(input("Enter patient age: "))
    gender = input("Enter gender(male/female): ")
    disease = input("Enter disease of patient: ")
    mobile = int(input("Enter mobile number: "))

    patient.append([patient_id, patient_name, age, gender, disease, mobile])
    
    print("Patient details added successfully.")
    return patient


def display_patient():
    if not patient :
        print("No patient records found.")
        return

    for p in patient:
            print("Patient ID:",p[0])
            print("Patient Name:",p[1]) 
            print("Age:",p[2])
            print("Gender:",p[3])
            print("Disease:", p[4])
            print("Mobile Number:",p[5])
            print("--------------------------")

def search_patient():

    if not patient:
         print("No patient records found")
         return
    
    search_id = int(input("Enter patient ID to search: "))

    for p in patient:
        if p[0] == search_id:
            print("Patient Found")
            print("Patient ID:", p[0])
            print("Patient Name:", p[1])
            print("Age:", p[2])
            print("Gender:", p[3])
            print("Disease:", p[4])
            print("Mobile:", p[5])
            return
        
    print("Patient not found") 
    