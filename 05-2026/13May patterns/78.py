'''78.
    *
   *_*
  *_*_*
 *_*_*_*
  *_*_*
   *_*
    *   
'''
n=5
for i in range(1,n+1): 
    print()
    for space in range(n-i):
        print(" ",end="")
    for j in range(1,2*i-2):
        if j%2!=0:
          print("*",end="")
        else:
          print("_",end="")

for i in range(n-1,0,-1): 
    print()
    for space in range(n-i):
        print(" ",end="")
    for j in range(1,2*i-2):
        if j%2!=0:
          print("*",end="")
        else:
          print("_",end="")

    