'''
32.
ABCDE
ABCD
ABC
AB
A
'''
n=int(input("enter N="))
for i in range(n,0,-1):
    print()
    for j in  range(65,i+65):
        print(chr(j),end="")