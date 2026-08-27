'''
4.
Find common elements in three sorted arrays.
Given three arrays sorted in increasing order. Find the elements that are common in all three arrays.
Note: can you take care of the duplicates without using any additional Data Structure?
Example 1:
Input:
n1 = 6; A = {1, 5, 10, 20, 40, 80}
n2 = 5; B = {6, 7, 20, 80, 100}
n3 = 8; C = {3, 4, 15, 20, 30, 70, 80, 120}
Output: 20 80
Explanation: 20 and 80 are the only
common elements in A, B and C.
'''

n1 = int(input("Enter size of first array: "))
A = []

print("Enter elements of first array:")
for i in range(n1):
    A.append(int(input()))

n2 = int(input("Enter size of second array: "))
B = []

print("Enter elements of second array:")
for i in range(n2):
    B.append(int(input()))

n3 = int(input("Enter size of third array: "))
C = []

print("Enter elements of third array:")
for i in range(n3):
    C.append(int(input()))

i = j = k = 0
last = None

print("Common elements are:")

while i < n1 and j < n2 and k < n3:

    if A[i] == B[j] == C[k]:

        if A[i] != last:      # Avoid duplicates
            print(A[i], end=" ")
            last = A[i]

        i += 1
        j += 1
        k += 1

    elif A[i] < B[j]:
        i += 1

    elif B[j] < C[k]:
        j += 1

    else:
        k += 1