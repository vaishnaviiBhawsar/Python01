'''import mymath
print(mymath.add(10,20))
print(mymath.substract(20,10))'''

#importing specific function
from mymath import add 
print(add(10,20))
#print(substract(10,20))   error because substract fun is not imported


#using Alias for giving shorter name for the modules
'''import hello as h
print(h.marks)
print(h.pi)
'''
import emp 
print(emp.companyname)
print(emp.calculatesalary(50000))


