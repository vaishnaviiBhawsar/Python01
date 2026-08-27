'''
65.
    A
   B B
  C   C
 D     D
EEEEEEEEE
'''
n=5
for i in range(65,n+65):
    print()
    for space in range((n+65)-i):
       print(" ",end="")
    for j in range((2*i-130)+1):
        if j==0 or i==n+64 or j==(2*i)-130:
           print(chr(i),end="")
        else:
           print(" ",end="")