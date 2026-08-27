'''77.
1
1 2
1  3
1   4
1  3
1 2
1
'''
n=4
for i in range(1,n+1):
    print()
    for j in range(1,i+1):
        if j==1 or j==i :
           print(j,end="")
        else:
           print(" ",end="")  

for i in range(n-1,0,-1):
    print()
    for j in range(1,i+1):
        if j==1 or j==i :
           print(j,end="")
        else:
           print(" ",end="")
