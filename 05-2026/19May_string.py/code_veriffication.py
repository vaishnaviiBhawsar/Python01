'''
6.
 Advanced Student Registration Data Processing System

A national university is developing an intelligent registration portal.
Students enter registration codes using uppercase letters, lowercase
letters, digits, and special symbols. Due to inconsistent data entry,
the administration wants the system to standardize and process the
information before storing it.

Conditions: - Ignore all special characters (@ # $ % & * - _) - Separate
alphabets and digits - Convert all alphabets to lowercase - Remove
duplicate alphabets - Arrange alphabets in ascending order - Arrange
digits in descending order - Display alphabets first and digits later -
If no digits are found, display “No Digits Found”

Test Case 1 Input: Enter registration code: zBc@638

Output: Result: bcz863
s
Test Case 2 Input: Enter registration code: 5Br$dE654b

Output: Result: bder6554

Test Case 3 Input: Enter registration code: A9@C3d#6B1a

Output: Result: abcd9631

Test Case 4 Input: Enter registration code: X#X@M2A4x7

Output: Result: amx742

Test Case 5 Input: Enter registration code: r@T#y

Output: Result: rty No Digits Found '''

s = input("Enter registration code:")
alpha  = ""
digit = ""
result = ""

for ch in s:

    if ch.isalpha():
       
       if ord(ch) >= 65 and ord(ch) <=90:
           ch = chr(ord(ch)+32)

       if ch not in alpha: 
           alpha = alpha +ch

    elif ch.isdigit():
         digit = digit + ch

alpha_sorted = ""
for x in sorted (alpha):
    alpha_sorted = alpha_sorted + x

digit_sorted = ""
for x in sorted (digit,reverse=True):
     digit_sorted = digit_sorted + x

result = alpha_sorted + digit_sorted

print("Result:" ,result)

if digit =="":
    print("No Digits Found ")
       