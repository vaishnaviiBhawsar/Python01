'''#114 Check if one string is a subsequence of another. S1 = "ace", S2 = "abcde" TRUE

s1 = input("Enter S1: ")
s2 = input("Enter S2: ")

i = 0
j = 0

while i < len(s1) and j < len(s2):
    if s1[i] == s2[j]:
        i += 1
    j += 1

if i == len(s1):
    print("TRUE")
else:
    print("FALSE")'''

'''

s=input("enter string")
prev=''
lower=9
for i in range(len(s)):
    count=0
    for j in range(len(s)):
         if s[j]==s[i]:
            count+=1
    if count<lower:
       lower=count

print("lowest frequency characters:")
prev=''
for i in range(len(s)):
    count=0
    for j in range(len(s)):
        if s[j]==s[i]:
            count+=1
    if count==lower and s[i] not in prev:
       prev+=s[i]
       print(s[i],end=" ")'''

