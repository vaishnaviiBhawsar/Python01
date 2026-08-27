'''86.
     1               
    101            
   10101         
  1010101           
 101010101   
10101010101
'''
n=5
for i in range(1,n+1):
    print()
    for space in range(n-i):
        print(" ",end="")
    for j in range(2*i-1):
        if j%2!=0:
           print(0,end="")
        else:
           print(1,end="")
              