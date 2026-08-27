"""3. Appointment Management Package

Create a package named "appointment".

Create module:
appointment_module.py


Implement:


a) book_appointment()

Take appointment details:

- Appointment ID
- Patient ID
- Doctor ID
- Appointment Date
- Appointment Time


Store appointment information.


b) show_appointments()

Display all booked appointments.


--------------------------------------------------

"""
appointments = []
def book_appointment():
    ap_id = int(input("Enter appointment ID: "))
    patient_id = int(input("Enter patient ID: "))
    doctor_id = int(input("Enter doctor ID: "))
    date = input("Enter appointment date (DD/MM/YYYY): ")
    time = int(input("enter appointment time (HH:MM): "))   

    appointments.append([ ap_id, patient_id ,doctor_id ,date,time])

    print("Appointment done")

def show_appointments():
     if not appointments:
        print("No appointments booked.")
        return

     for a in appointments:
        print("Appointment ID:", a[0])
        print("Patient ID:", a[1])
        print("Doctor ID:", a[2])
        print("Appointment Date:", a[3])
        print("Appointment Time:", a[4])