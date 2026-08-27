'''79.
    *
   ***
  ***** 
 ******* 
  ***** 
   *** 
    *
'''
n=4
for i in range(1,n+1):
    print()
    for spacing in range(n-i):
        print(" ",end="")
    for j in range(2*i-1):
        print("*",end="")

for i in range(n-1,0,-1):
    print()
    for spacing in range(n-i):
        print(" ",end="")
    for j in range(2*i-1):
        print("*",end="")
























