'''49.
 12345
  1234
   123
    12
     1
'''

n=5
for i in range(n,0,-1):
    print()
    for space in range(n-i):
        print(" ",end="")
    for j in range(1,i+1):
        print(j,end="")
         
          