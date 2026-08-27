'''2.
A graphics rendering engine displays signal strength in a diamond-shaped visualization.

Write a Python program to print a star diamond pattern.

Input
Enter number of rows: 5

      

   *
  ***
 *****
 *****
 *****
  ***
   *
    '''

n=int(input("Enter number of rows"))
for i in range(1,n+1):
    print()
    for space in range(n-i,-1,-1):
        print(" ",end="")
    for j in range(1,(2*i)):
        print("*",end="")

for i in range(n-1,-1,-1):
        print()
        for space in range(n-i,-1,-1):
            print(" ",end="")
        for j in range (1,(2*i)):
            print("*",end="")

