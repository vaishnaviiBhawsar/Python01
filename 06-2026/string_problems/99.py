#99 Check if a 'z' is happy (surrounded by same chars). S = "azzb" FALSE

s=input("enter the string")

f=False
for i in range(len(s)):

  if s[i]=='z' and s[i-1]=='z' and s[i+1]=='z' :
       f=True
  
if f:
  print("True")
else:
  print("False")
