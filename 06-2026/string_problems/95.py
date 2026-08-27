#95 Find the second most frequent character. S = "aabbccdde" c' or 'd'

s=input("enter string")
visited=''
max1=0
max2=0
char1=''
char2=''
for i in range(len(s)):
   
     if s[i] not in visited:
       count=0

       for j in range(len(s)):
          if s[i]==s[j]:
              count+=1
       visited+=s[i]

       if count>max1:
              max2=max1
              char2=char1 
              
              max1=count
              char1=s[i]  
       elif count>=max2 and s[i]!=max1:
            max2=count
            char2=s[i]

print("Second most frequent character:",char2)
              
