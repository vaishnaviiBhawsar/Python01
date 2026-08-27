#7 Convert a string to lowercase. S = "HELLO" "hello"

s=input("enter string")
result=''
lower=''
for i in s:
   if 'A'<=i<='Z':
       lower=ord(i)+32
       result+=chr(lower)
print(result)
