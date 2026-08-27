#1. time.time()
#Returns the current time in seconds since January 1, 1970 (Unix Epoch).

import time
t  = time.time()
print(t)


#2. time.ctime()
#Converts the current time into a readable format.
import time
t = time.ctime()
print(t)

#3. time.sleep(seconds)
#Pauses the program for the specified number of seconds.
import time
print("Start")
print("wait for 4 seconds")
time.sleep(4)
print("End")

#4. time.localtime()
#Returns the current local time as a structured object.

import time
t = time.localtime()
print(t)
print(t.tm_year)
print(t.tm_mon)
print(t.tm_mday)
print(t.tm_hour)
print(t.tm_sec)

#5. time.strftime()
#Formats the current time as a string.

import time
print("Today's Date:",time.strftime("%d-%m-%Y"))
print("Current Time:",time.strftime("%H:%M-%S"))

