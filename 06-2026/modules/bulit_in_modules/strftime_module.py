#strptime() → String ➝ Datetime Object
#strftime() → Datetime Object ➝ String

from datetime import datetime
now = datetime.now()

f = now.strftime("%I") 
# local hour
print(f)

f1 = now.strftime("%H")  
#railway hour
print(f1 )

f2 = now.strftime("%y-%m-%d") 
 #%y-2digit year
print(f2)

f3 = now.strftime("%d-%m-%Y")    
#%Y-4digit year
print(f3)

f4 = now.strftime("%B")     
#full month name and %b short
print((f4))


f5 = now.strftime("%a")    
#short week name %A-full week name
print((f5)) 

f6 = now.strftime("%p")     
#short week name %A-full week name
print((f6)) 

