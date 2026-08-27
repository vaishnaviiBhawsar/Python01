'''74.
x
xx
xxx
xxxx
xxx
xx
x

'''
n=5
for i in range(1,n+1):
    print()
    for j in range(1,i):
        print("x",end="")
for i in range(n-1,0,-1):
    print()
    for j in range(1,i):
        print("x",end="")