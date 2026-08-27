'''84.
**********
****  ****
***    ***
**      **
*        *
*        *
**      **
***    ***
****  ****
**********
'''
n=5
for i in range(n,0,-1):
     print()
     for j in range(i):
         print("*",end="")
     for space in range(2*n-2*i):
          print(" ",end="")
     for j in range(i):
         print("*",end="")

for i in range(1,n+1):
    print()
    for j in range(i):
        print("*",end="")
    for space in range(2*n-2*i):
        print(" ",end="")
    for j in range(i):
        print("*",end="")
   