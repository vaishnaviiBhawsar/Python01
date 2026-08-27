'''59.
    *
   ***
  *****
 *******
*********
'''
n=5
k=1
for i in range(1,n+1):
    print()
    for space in range(n-i):
        print(" ",end="")

    for j in range(k):
        print("*",end="")
    k=k+2