'''

6.

Product Code Verification System

An e-commerce company wants to verify whether two product codes are rearranged versions of each other.

Conditions:
- Ignore spaces
- Ignore case sensitivity

Input:
Enter first product code: Dormitory
Enter second product code: Dirty Room

Output:
Both Product Codes are Matching '''

first = input("Enter first product code:").lower()
second = input("Enter second product code:").lower()

f=1

for ch in first:
    print(ch)

    if ch ==" ":
        continue

    if first.count(ch)!=second.count(ch):
        f=0
        break


if f==1:
    print("Both Product Codes are Matching")
else:
   print("Both Product Codes are not Matching") 

