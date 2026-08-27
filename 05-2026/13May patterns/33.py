'''
33.
EEEEE
DDDD
CCC
BB
A
'''
n=int(input("enter N="))
for i in range(n,0,-1):
    print()
    for j in  range(i):
        print(chr(i+64),end="")