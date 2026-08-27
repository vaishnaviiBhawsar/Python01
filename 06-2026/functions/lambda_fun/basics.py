#LAMBDA FUNCTION
'''
 l1 = [1,2,3,4,5]
 r = map(lambda a:a*a,l1)
 print(list(r))

fun = lambda n:n*n
print(fun(5))
'''
'''
add=lambda a,b:a+b
print(add(5,10))

max = lambda a,b:a if a>b else b
# print(max(10,20))'''

'''def sq(x):
     return x*x
l1 = [10,20,30,40,50]
print(list(map(sq,l1)))'''

'''n = [2,4,5,6,8]
r = map(lambda x:x*x,n)
print(list(r))
print(r)
'''

# l = ["yogita","vaishnavi","thapaji"]
# r = map(lambda a:a.capitalize(),l)
# print(list(r))

# r = map(lambda a:a.upper(),l)
# print(list(r))

# r = map(lambda a:len(a),l)
# print(list(r))

# l1 = [10,20,30]
# l2 = [40,50,60]
# def add (a,b):
#     return a+b
# r = map(add,l1,l2)
# print(list(r))

# l1 = [40,50,60,10,25]
# r = map(lambda a:'A+' if a>90 else 'a' if a>80 else 'C' if a>40 else 'fail',l1)
# print(list(r))

#FILTER FUNCTION
#syntax: filter(function,iterable)

# l1 = [3,4,5,2,6,7,8]

# def fun(x):
#     return x % 2 == 0
# r = filter (fun,l1)
# print(list(r))


# l1 = [3,4,5,2,6,7,8]

# def fun(x):
#     return x % 2 == 0
# r =  (fun,l1)
# print(list(r))

#USING LAMBDA
'''l1 = [3,4,5,2,6,7,8]
r = filter(lambda x: x%2 == 0,l1)
print(list(r))
'''

'''l1 = ["deepika","mahi","vaish","meera"]
r = filter(lambda x:x.startswith('m'),l1)
print(list(r))'''

'''l1 = ["deepika","mahi","vaish","meera"]
r = filter(lambda x:len(x)>5,l1)
print(list(r))'''

'''l1 = ["10","20","30"]
r = filter(lambda x:int(x),l1)
print(list(r))'''


'''l1 = ["meera","", "123",""]
r = filter(lambda x:len(x)>0,l1)
print(list(r))
'''
'''l1 = ["meera","", "123",""]
r = filter(lambda x:x,l1)
print(list(r))'''

'''l = [1,2,3,4,5,6]
r=filter(lambda x:x%2 ==0,(map(lambda a:a*a,l)))
print(list(r))
'''
'''l = ["heyguys"]
r = map(lambda x:x[::-1],l)
print(list(r))'''

