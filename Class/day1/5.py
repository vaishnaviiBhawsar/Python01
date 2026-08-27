'''Question 5: Hotel Room Booking System
Scenario

A hotel wants to generate the final bill of guests based on the duration of their stay.

Requirements

Create a class named Guest with:

guest_id
guest_name
number_of_days
room_charge_per_day

Initialize the values using a constructor.

Calculations
Room Bill = Number of Days × Room Charge Per Day
GST = 12% of Room Bill
Final Bill = Room Bill + GST
Sample Input
Enter Guest ID : G101
Enter Guest Name : Rohan Mehta
Enter Number of Days : 4
Enter Room Charge Per Day : 2500
Sample Output
------ Hotel Bill ------
Guest ID              : G101
Guest Name            : Rohan Mehta
Number of Days        : 4
Room Charge Per Day   : ₹2500.0
Room Bill             : ₹10000.0
GST (12%)             : ₹1200.0
Final Bill            : ₹11200.0'''


class Guest:
     def __init__(self,guest_id,guest_name,number_of_days,room_charge_per_day):
        self.guest_id = guest_id
        self.guest_name = guest_name
        self.number_of_days = number_of_days
        self.room_charge_per_day = room_charge_per_day

     def hotel_bill(self):
            self.room_bill = number_of_days * room_charge_per_day
            self.gst = self.room_bill * 0.12
            self.final_bill = self.room_bill + self.gst
            return self.hotel_bill
        
     def display(self):
            print("------ Hotel Bill ------")
            print("Guest ID              :",self.guest_id)
            print("Guest Name            : ",self.guest_name)
            print("Number of Days        :",self.number_of_days)
            print("Room Charge Per Day   :",self.room_charge_per_day)
            print("Room Bill             :",self.room_bill)
            print("GST (12%)             :",self.gst)
            print("Final Bill            : ",self.final_bill)

guest_id = input("Enter guest ID: ")
guest_name = input("Enter Guest Name: ")
number_of_days = int(input("Enter number of days"))
room_charge_per_day = float(input("Enter room charge per day"))

c1 = Guest(guest_id,guest_name,number_of_days,room_charge_per_day)
c1.hotel_bill()
c1.display()