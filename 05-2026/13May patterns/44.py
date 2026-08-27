'''44.
    5
   44
  333
 2222
11111
'''

n=5
for i in range(n,0,-1):
    print()
    for space in range(1,i+1):
        print(" ",end="")
    for j in range(i,n+1):
        print(i,end="")
        