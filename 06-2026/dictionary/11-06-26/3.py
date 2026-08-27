'''
3.

=========================================
WEBSITE PAGE VISIT TRACKER
==========================

A website records page visits.

pages = ["Home","About","Home","Contact","Home","About"]

Write a program to:

* Count visits of each page using a dictionary.
* Display page name and visit count.

Sample Output:
Home visited 3 times
About visited 2 times
Contact visited 1 time  '''


pages = ["Home","About","Home","Contact","Home","About"]
c = {}

for visit in pages:
    c[visit]=c.get(visit,0)+1
print(c)
