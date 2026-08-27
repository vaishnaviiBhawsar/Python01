
#134 Convert an integer to Roman numeral string. N = 14 "XIV"


n = 14

roman = ""

while n >= 1000:
    roman += "M"
    n -= 1000

if n >= 900:
    roman += "CM"
    n -= 900

if n >= 500:
    roman += "D"
    n -= 500

if n >= 400:
    roman += "CD"
    n -= 400

while n >= 100:
    roman += "C"
    n -= 100

if n >= 90:
    roman += "XC"
    n -= 90

if n >= 50:
    roman += "L"
    n -= 50

if n >= 40:
    roman += "XL"
    n -= 40

while n >= 10:
    roman += "X"
    n -= 10

if n >= 9:
    roman += "IX"
    n -= 9

if n >= 5:
    roman += "V"
    n -= 5

if n >= 4:
    roman += "IV"
    n -= 4

while n >= 1:
    roman += "I"
    n -= 1

print(roman)