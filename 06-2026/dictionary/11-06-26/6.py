'''6.

=========================================
MOBILE APP DOWNLOAD COUNTER
===========================

Downloads received from different cities:

cities = ["Indore","Bhopal","Indore","Pune","Delhi","Pune","Indore"]

Write a program to:

* Count downloads city-wise.
* Display city with maximum downloads.

Sample Output:
{'Indore':3,'Bhopal':1,'Pune':2,'Delhi':1}
Most Downloads : Indore

---'''

cities = eval(input("Enter city names in list"))
c = {}


for city in cities:
    c[city] = c.get(city,0)+1
print(c)

max_count = 0
max_city = ""

for city in c:
    if c[city] > max_count:
        max_count = c[city]
        max_city = city
    
print("Most Downloads :",max_city)