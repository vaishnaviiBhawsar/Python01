'''
3.
Word Counter in Complaint Message

A customer care system wants to count how many words are present in a complaint message.

Input:
Enter complaint: Delivery was delayed again today

Output:
Total words: 5 '''


str=input("Enter complaint:")
count=1

for ch in str:
    
    if ch==" ":
        count=count+1

print("Total words:",count)


'''
USING SPLIT() METHOD


print(str.split())
l1=str.split()
print("Total digits:" ,(len(l1)))

'''

       
