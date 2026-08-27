'''57.

A
A B
A B C
A B C D
A B C D E  

'''
n=5
for i in range(1,n+1):
    print()
    for space in range(n-i):
        print(" ",end="")
    for j in range(65,i+65):
        print(chr(j),end=" ")