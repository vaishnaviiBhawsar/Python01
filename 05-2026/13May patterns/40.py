'''40.
A
BCD
EFGHI
JKLMNOP
'''
k=65
n=int(input("enter N="))
for i in range(1,n+1):  
    print()
    for j in range(1,2*i):
        print(chr(k),end="")
        k=k+1
        