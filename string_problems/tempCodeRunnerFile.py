'''#6.Convert a string to uppercase. S = "hello" "HELLO"
s=input("enter string")
result=''
upper=''
for i in s:
   if 'a'<=i<='z':
       upper=ord(i)-32
       result+=chr(upper)
print(result)'''
'''
s = input("enter string")
f = 0