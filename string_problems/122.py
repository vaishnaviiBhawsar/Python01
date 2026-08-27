#122 Convert a binary string to decimal. S = "101" 5

s = input("Enter binary string: ")

decimal = 0
power = 0

for i in range(len(s) - 1, -1, -1):
    decimal += int(s[i]) * (2 ** power)
    power += 1

print("Decimal =", decimal)

