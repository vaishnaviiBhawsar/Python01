'''
36.
*****
####
***
##
*
'''
n= int(input("Enter number: "))
num=1
for i in range(n,0,-1):
    print()
   
    for j in range(i+1 ):
       if i%2==0:
            print("#",end="")
       else:
            print("*",end="")
      
       