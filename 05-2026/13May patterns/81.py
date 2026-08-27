'''81.
    1
   212
  32123
 4321234
543212345
'''
n=5
for i in range(1,n+1):
     print()
     for space in range(n-i):
        print(" ",end="")
     for j in range(i,0,-1):
        print(j,end="")
     for j in range(2,i+1):
        print(j,end="")