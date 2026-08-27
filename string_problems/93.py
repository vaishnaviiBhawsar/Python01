
#93 Match strings with wildcard characters ($\*$, ?). Pattern = "a?c", Text = "axcde" TRUE
p=input("enter pattern")
t=input("enter text")
i=0
j=0
f=True
while i<len(p) and j<len(t):
     if p[i]==t[j] or p[i]=='?':
         i+=1
         j+=1
     elif p[i]=='*':
         if p[i]==len(p)-1:
            j=len(t)
     else:
       f=False    
       break
if i==len(p) and j==len(t) and f:
    print(True)
else:
   print(False)