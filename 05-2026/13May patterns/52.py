'''52.py
ABCDE
 A__D
  A_C
   AB
    A
'''
n=5
for i in range(n,0,-1):
    print()
    for space in range(n-i):
        print(" ",end="")
    for j in range(65,i+65):
       if j==65 or i==n or j==i+64:
          print(chr(j),end="")
       else:
          print("_",end="")