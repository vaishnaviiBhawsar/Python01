'''73.
123456789
 1+++++7
  1+++5
   1+3
    1
'''
n=5
for i in range(n,0,-1):
    print()
    for space in range(n-i):
        print(" ",end="")
    for j in range(1,2*i):

        if j==2*i-1 or j==1 or i==n :
            print(j,end="")
        
        else:
            print("+",end="")