'''
47.
    A
   AB
  A_C
 A__D
ABCDE

'''
n=5
for i in range(1,n+1):
    print()
    for space in range(1,(n-i)+1):
        print(" ",end="")
    for j in range(65,i+65):
        if i==n or j==65 or j==i+64:
          print(chr(j),end="")
        else:
          print("_",end="")