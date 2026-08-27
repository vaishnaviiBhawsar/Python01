from datetime import datetime
# print(datetime.now())
# print(datetime.date())

now = datetime.now()
print(now)
# print(now.year)
# print(now.month)
# print(now.day)
# print(now.hour)

f = now.strftime("%I") # local hour
print(f)

f1 = now.strftime("%H")  #railway hour
print(f1 )

