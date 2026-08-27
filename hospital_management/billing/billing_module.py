"""4. Billing Package

Create a package named "billing".

Create module:
billing_module.py


Implement:


generate_bill()


Take:

- Patient ID
- Consultation Charges
- Medicine Cost
- Test Charges


Calculate total amount:

Total Bill = Consultation Charges + Medicine Cost + Test Charges


Display complete bill.



-------------------------------------------------- """

def generate_bill():
    patient_id = int(input("Enter patient ID: "))
    fees = int(input("Enter consultation fees: "))
    medicine = int(input("Enter medicine cost: "))
    test_charges = int(input("Enter test charges: "))
    
    total = fees + medicine + test_charges


    print("\n========== BILL ==========")
    print("Patient id:", patient_id)
    print("Consultation Charges:", fees)
    print("Medicine Cost:", medicine)
    print("Test Charges:", test_charges)
    print("--------------------------")
    print("Total Bill:", total)

    return total 

