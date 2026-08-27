#123 Convert a decimal number to binary string. N = 5 "101"

n = int(input("Enter decimal number: "))

binary = ""

while n > 0:
    rem = n % 2
    binary = str(rem) + binary
    n = n // 2

print(binary)

'''
5 % 2 == 1
binary = 1
5 // 2 = 2

2 % 2 == 0
binary = 0 + 1 = 1 
2 // 2 = 1


1% 2 = 1
binary = 1 + 0 = 1
1// 2 = 1'''


