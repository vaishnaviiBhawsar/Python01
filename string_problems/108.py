#108 Check if a string is an isogram (no repeating letters). S = "ambidextrous" TRUE
s=input("enter the string")
prev=''
f=False
for i in s:
    if i not in prev:
        f=True

if f:
  print("True")
else:
  print("False")