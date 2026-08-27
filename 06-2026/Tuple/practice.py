'''t = (1,2,3)
print(t)
print(type(t))

t1 = 1,2,3
print(t1)
print(type(t1))

t2 = ()
print(t2)
'''
'''t3 = (1)
print(t3)
print(type(t3)) '''#int (use(,) to declare tuple)


'''
t = tuple([1,2,3])
print(t)
print(type(t))'''

'''t = (10,20,30)
print(t[0])
print(t[-1])
print(t[1:3])

t = (10,20,30)
t[0] = 99
print(t)
'''

'''t = ([1,2,3],5)
print(id(t))
t[0].append(4)
print(t)
print(id(t))'''

'''t = 10,20,30
print(t)  # packing of tuple

a,b,c =(10,20,30)  # Unpacking of tuple
print(a)
print(b)
print(c) 
'''

'''a,* b = (10,20,30)
print(a)
print(b)

a,* b ,c = (10,20,30,40,50)
print(a)
print(b)
print(c)'''


#methods
'''t = (10,20,30,10)
print(t.count(10))
print(t.index(30))
print(max(t))
print(min(t))
print(sum(t))'''

#iterating tuple
'''t = (10,20,30,10)
for i in t:
    print(i)
'''

#concatenation
'''t1 = (1,2,3)
t2 = (4,5,6)
print(t1+t2)'''

t = (10,20)
print(t*3)