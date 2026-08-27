'''1.
 Second Largest Unique Number
Scenario

A sports academy stores athlete scores in a list.

Find the second largest unique score.

Requirements
Read N and list elements from user
Find second largest unique number
If not available, display a message
Test Case

Input:

[10, 20, 30, 40, 40]

Output:

Second Largest = 30
'''

n = int(input("Enter number of element"))
arr = []

print("Enter elements one by one")
for i in range (n):
    arr.append(int(input()))

print(arr)

unique = []

for num in arr :
    if num not in unique:
        unique.append(num)

unique.sort()    

if len(unique)< 2:
    print("second largest unique number not available")        
else:
    print("Second Largest = " , unique[-2])


