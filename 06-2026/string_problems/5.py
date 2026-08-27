#5 Compare two strings ignoring case. S1 = "Test", S2 = "test" Equal (or 0)
s1=input("enter the first string").lower()
s2=input("enter the  second string").lower()
if s1==s2:
    print("equal")
else:
    print("not equal")