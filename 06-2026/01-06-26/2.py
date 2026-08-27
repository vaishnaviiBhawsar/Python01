'''
2.
Student Pass List Generator (Using List Comprehension)

A school stores student marks in a list. Generate a new list containing only the marks of students who have passed (marks ≥ 40).

Requirements
Read N and marks from user
Use List Comprehension
Create Pass List
Display Pass Count
Test Case

Input:

[25, 40, 55, 78, 30, 90]

Output:

Pass List = [40, 55, 78, 90]
Pass Count = 4

'''
n = int(input("Enter number of elements"))
arr = []

print("Enter marks one by one")
for i in range(n):
    arr.append(int(input()))
print(arr) 


pass_list = [i for i in arr if i>=40]

print("Pass List = ",pass_list)
print("Pass Count = ",len(pass_list))   

