#149 Check if two strings are scrambled versions of each other. S1 = "great", S2 = "rgeat" TRUE
'''s1=input("enter the string1")
s2=input("enter the string2")

if len(s1)==len(s2):
  f=True
  for i in s1:
    if i not in s2:
       f=False
       break 

  if f:
     print("True")
  else:
     print("false")
else:
   print("False")'''


s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

if len(s1) != len(s2):
    print("False")

else:
    if sorted(s1) == sorted(s2):
        print("True")
    else:
        print("False")


