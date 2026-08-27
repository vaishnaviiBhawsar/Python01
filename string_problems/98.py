#98 Check if the first 'z' is immediately followed by another 'z'. S1 = "zzyy", S2 = "zyzz" S1: True, S2: False

s1=input("enter the string")
s2=input("enter the string")

f1=False
if s1[0]=='z' and s1[0+1]=='z':
        f1=True

if f1==True:
   print("True")
else:
   print("False")



f2=False
if s2[0]=='z' and s2[0+1]=='z':
        f2=True

if f2==True:
   print("True")
else:
   print("False")
