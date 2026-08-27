'''41.
54321
5432
543
54
5
'''
n=5

for i in range(n,0,-1):
    print()
    for j in range(n,n-i,-1):
        print(j,end="")
      