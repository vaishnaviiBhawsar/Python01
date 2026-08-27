'''48.
    1
   10
  101
 1010
10101
'''

n=5
for i in range(1,n+1):
    print()
    for space in range(1,(n-i)+1):
        print(" ",end="")
    for j in range(1,i+1):
        if i%2!=0 :
           if j%2!=0:
              print("1",end="")
           else:
              print("0",end="")
        else:
           if j%2!=0:
              print("1",end="")
           else:
              print("0",end="")