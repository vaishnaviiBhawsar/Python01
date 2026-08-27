#add,substract time and calculate diff b/w dates and building sheduling system

'''
from datetime import datetime, timedelta
today = datetime.now()
print(today)
exp = today + timedelta(days = 7)
print(exp) 
renew = today - timedelta(days = 7)
print(renew)
'''

'''from datetime import datetime ,timedelta
current_dob = datetime(2026,2,20)
past_dob = datetime(2026,2,10)
d = current_dob - past_dob
print(d)
print(type(d))'''


#taking string input from user and then convert into datetime object
from datetime import datetime

current_date = input("Enter current date (dd-mm-yyyy): ")
original_dob = input("Enter original DOB (dd-mm-yyyy): ")

current = datetime.strptime(current_date, "%d-%m-%Y")
dob = datetime.strptime(original_dob, "%d-%m-%Y")

d = current - dob

print(d)
print(type(d))

