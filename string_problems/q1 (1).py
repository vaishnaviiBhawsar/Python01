n1=int(input("enter the size "))
arr1=[]

for i in range(n1):
   x=int(input("enter the element"))
   arr1.append(x)


print(arr1)

n2=int(input("enter the size "))
arr2=[]

for i in range(n2):
   x=int(input("enter the element"))
   arr2.append(x)

print(arr2)

arr3=[]
for i in arr2:
    if i in arr1:
        if i%2==0 and i>10:
           arr3.append(i)
  
print(arr3)
