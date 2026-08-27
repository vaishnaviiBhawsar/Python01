'''
34.
*****
*  *
* *
**
*
'''
n=int(input("Enter N="))

for i in range(n,0,-1):
     print()
     for j in range(1,n+1):
          if j==1 or i==n or i==j:
              print("*",end="")
          else:
              print(" ",end="")