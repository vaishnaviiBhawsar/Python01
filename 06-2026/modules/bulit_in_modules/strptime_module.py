#Used for convert string into datetime 
#strptime() → String ➝ Datetime Object


'''from datetime import datetime
# str = "2006-05-30"
# dt = datetime.strptime (str,"%Y-%m-%d")
# print(dt)
# print(type(dt))'''


'''
from datetime import datetime
str= input("enter date(dd-mm-yyyy)")
dt = datetime.strptime(str,"%d-%m-%Y")
print(dt)
print(dt.year)
print(dt.month)
print(dt.date())
'''


#calculating age 
'''
from datetime import datetime
dob = input("Enter DOB (dd-mm-yyyy)")
now = datetime.now()
dt = datetime.strptime(dob,"%d-%m-%Y")
age= now.year-dt.year
print("age: ", age)'''

