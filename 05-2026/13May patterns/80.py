'''80.
     *
    *_* 
   *___* 
  *_____*
   *___* 
    *_*
     *
'''
n=4
for i in range(1,n+1):
    print()
    for space in range(n-i):
        print(" ",end="")
    for j in range(2*i-1):
        if j==0 or j==2*i-2:
           print("*",end="")
        else:
          print("_",end="")

for i in range(n-1,0,-1):
    print()
    for space in range(n-i):
        print(" ",end="")
    for j in range(2*i-1):
        if j==0 or j==2*i-2:
           print("*",end="")
        else:
          print("_",end="")