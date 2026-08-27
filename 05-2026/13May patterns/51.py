'''51.py
55555
 4__4
  3_3
   22
    1
'''
n=5
for i in range(n,0,-1):
    print()
    for space in range(n-i):
        print(" ",end="")
    for j in range(i ,0,-1):
        if  i==j or j==1 or i==n:
            print(i,end="")
        else:
            print("_",end="")