# def display (name,**details):
#     print(name,details)

# display("vaishnavi",age=30,address="indore")


#**kwargs
# def profile(**info):
#     if "name" in info:
#         print("welcome",info["name"])
#     if "email" in info:
#         print("email",info["email"])
#     if "address" in info:
#         print("address",info["address"])

# profile(name="vaishnavi",email="vaishnavibhawsar30@gmail.com",address="indore")

#positional only parameter(/)

# def display(name,age,/):
#     print(name,age)
# display ("vaish",20)
# display(name="vaish",age=20) #error

#keyword only parameter(*)

# def add(a,*,b,c):
#     print(a+b+c)
# #add(10,20,30)
# add(a=10,b=20,c=30)
# add(10,b=20,c=30)

# def show(id,name,/,salary,*,address):
#     print(id)
#     print(name)
#     print(salary)
#     print(address)
# show(101,"vaish",3000,address="indore")
# show(id=101,"vaish",3000,address="indore") #error

# l1 = [" ","vaish","muskan"]
# r = filter(lambda x: len(x)>0,l1)
# print(list(r))

# l = ["hello"]
# r = map(lambda x:x[::-1],l)
# print(list(r))

