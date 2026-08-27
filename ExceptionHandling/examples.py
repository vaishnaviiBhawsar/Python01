'''print("Welcome")
a = 10
b = 0
c = a/b
print(c)
print("Rest of the code")'''

'''print("Welcome")
try:
  a = 10
  b = 0
  c = a/b
  print(c)
except:
    print("do not give zero")
print("Rest of the code")'''

'''
print("Welcome")
try:
    print(10/0)        # ZeroDivisionError
    
except ZeroDivisionError:
    print("Do not provide zero")'''

'''print("Welcome")
try:
    print("hello"+5)   # TypeError
except TypeError:
    print("Wrong Operation")

print("Rest of code")'''


'''print("Welcome")
try:
    d = {"a":1}        # KeyError
    print(d["b"])
    
except KeyError:
    print("Please check key existence")
print("Rest of code")'''

'''print("Welcome")
try:
    x = int(input("Enter value"))  
    print(10/x)
    print("Try end")

except Exception:
    print("some issue is there")
except ValueError:
    print("Plaease give integer value")
print("Rest of code")'''

'''

print("Welcome")
try:
    x = int(input("Enter value"))  
    print(10/x)
    print("try end")

except ValueError as v:
    print("some value or type error",v)
except Exception as e:
    print("Some issue is there",e)
print("Rest of code")
'''
'''print("Welcome")
try:
    x = int(input("Enter value"))  
    print(10/x)
    
except ValueError:
    print("Plaease give integer value")
except Exception:
    print("some issue is there")
print("Rest of code")'''

'''
print("Welcome")
try:
    x = int(input("Enter value"))  
    print(10/x)
    print("hi"+5)

except (ValueError,TypeError):
    print("some value or type error")
print("Rest of code")'''

'''print("Welcome")
try:
    x = int(input("Enter value"))  
    print(10/x)
    print("try end")

except ValueError as v:
    print("some value error",v)
else:
    print("Try block executed")
print("Rest of code")'''

'''
print("welcome")
try:
    print("try")
finally:
    print("always execute")

print("rest of code")'''
'''
print("Welcome")
try:
    x = int
    (input("Enter value"))  
    print(10/x)
    print("try end")

except ValueError as v:
    print("some value error",v)
else:
    print("Try block executed")
finally:
    print("always execute")
print("Rest of code")
'''


def test():
    try:
       return "from try"
    finally:
       print("finally executed")
print(test())


def test():
    try:
       return "from try"
    finally:
       return "finally executed"
print(test())
