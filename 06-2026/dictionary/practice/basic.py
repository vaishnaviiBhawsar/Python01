d = {"name": "vaishnavi","age": 20,"address":"indore"}
# print(d)

# d["name"]="vaish"
# print(d)

# # print(d["name"])
# # print(d["age"])

# # d["hobby"]="music"
# # print(d)
# print(d.pop("hobby"))
# print(d)
# print(d.popitem())
# print(d)
#d2=d.copy()
#print(d2)

# n = int (input ("enter no of prson :"))
# d={}
# i=1
# while i<=n :
#     roll= int(input("enter roll no :"))
#     name = input("enter name :")
#     d[roll]=name

#     i = i+1

# print(d)


# n = int(input("enter number of students"))
# d = {}
# for i in range(1,n+1):
#     roll = int(input("enter roll no"))
#     name = input("enter name")
#     d[roll]=name
# print(d)

# words = ["anshu" , "vedant", "gyan" ,"vais"]
# g = {}

# for w in words:
#     l = len(w)
#     if l not in g:
#         g[l]=[]
#     g[l].append(w)
# print(g)

n =int(input("enter number of students"))
d = {}
for i in range(1,n+1):
    name = input("enter name")
    roll = int(input("enter roll no"))
    d[roll]=name

print("Student Dictionary:")
print(d)

g = {}
for name in d.values():
    l = len(name)
    if l not in g:
        g[l]=[]
    g[l].append(name)
    
print("Grouped by name length:")
print(g)