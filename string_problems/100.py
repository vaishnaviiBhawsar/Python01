#100 Return true if string contains 'abc' not followed by '.'. S1 = "abcx", S2 = "abc." S1: True, S2: False
s1=input("enter the string1")
s2=input("enter the string2")

if 'abc' in s1:
       
     if s1[-1]==".":
        print("s1:False")
     else:
        print("s1:True")
if 'abc' in s2:
     if s2[-1]==".":
        print("s2:False")
     else:
        print("s2:True")