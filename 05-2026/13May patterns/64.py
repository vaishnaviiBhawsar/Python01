'''
64.
    1
   1*1
  1***1
 1*****1
111111111
'''
n=5
for i in range(1,n+1):
    print()
    for space in range(n-i):
        print(" ",end="")
    for j in range(2*i-1):
       if j==2*i-2 or j==0 or i==n:
           print("1",end="")
       else:
           print("*",end="")