'''60
    1
   123
  12345
 1234567
123456789

'''
n = 5
for i in range(1, n + 1):
    print() 
    for space in range(n - i):
        print(" ", end="")
    
    for j in range(1, (2 * i)):
        print(j, end="")
        
