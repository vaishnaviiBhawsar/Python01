'''#6.Convert a string to uppercase. S = "hello" "HELLO"
s=input("enter string")
result=''
upper=''
for i in s:
   if 'a'<=i<='z':
       upper=ord(i)-32
       result+=chr(upper)
print(result)'''


s = input("enter string: ")
pre = input("enter prefix")
suff = input("enter suffix")

samepre = True

for  i in range(len(pre)):
    if s[i] != pre[i]:
        samepre = False

start = len(s)-len(suff)

sameend = True
for j in range(len(suff)):
    if s[start+j] != suff[j]:
        sameend = False
        break

if samepre:
    print("True")
else:
    print("false")
if sameend:
    print("True")
else:
    print("false")