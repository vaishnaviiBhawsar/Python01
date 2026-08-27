'''50.py
12345
 1__4
  1_3
   12
    1
'''
n=5
for i in range(n,0,-1):
    print()
    for space in range(n-i):
        print(" ",end="")
    for j in range(1,i+1):
        if i==n or j==1 or j==i:
           print(j,end="")
        else:
           print("_",end="")