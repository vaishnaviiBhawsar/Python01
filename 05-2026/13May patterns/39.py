''' 39.
*
**
****
*******
***********
'''


n = int(input("Enter N = "))

stars = 1
inc = 1

for i in range(n):
    print("*" * stars)
    stars = stars + inc
    inc += 1