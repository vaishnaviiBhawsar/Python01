'''67.
*********
 ******* 
  *****
   ***
    * 
'''
n=5
for i in range(n,0,-1):
    print()
    for space  in range(n-i):
         print(" ",end="")
    for j in range(2*i,i,-1):
        print("*",end="")
   
    for j in range(2*i,i+1,-1):
           print("*",end="")