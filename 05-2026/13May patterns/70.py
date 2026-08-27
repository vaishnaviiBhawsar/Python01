'''70.
A B C D E
 A B C D
  A B C
   A B
    A
'''
n=5
for i in range(n,0,-1):
    print()
    for space in range(n-i):
        print(" ",end="")
    for j in range(65,i+65):
        print(chr(j),end=" ")